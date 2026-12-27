"""python3 ujian/uji.py [jenis khat ...]   Ujian ringkas; tidak menilai kecantikan khat, itu kerja mata."""
import json
import os
import re
import subprocess
import sys
import tempfile
import unicodedata
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

os.environ.setdefault('OMP_NUM_THREADS', '1')       # satu benang setiap proses: lebih laju bila banyak proses serentak
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
import numpy as np
from PIL import Image

AKAR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(AKAR))
from khat.eksport import eksport
from khat.semak import ukur
from khat.gaya import DAFTAR, ambil, nama_gaya
from khat.tajuk import Tajuk, buka
from khat.teks import BARIS, HURUF, Khat


def kotak(svg):
    """kotak setiap huruf dan tanda dalam satu SVG"""
    r = []
    for d in re.findall(r'<path d="([^"]*)"', Path(svg).read_text()):
        n = np.array(re.findall(r'(-?[\d.]+) (-?[\d.]+)', d), float)
        r.append([*n.min(0), *n.max(0)])
    return np.array(r)


TITIK = {'titik1', 'titik2', 'titik3', 'titik3b'}


def semua_bentuk(a):
    """satu huruf dalam setiap bentuk dan beberapa jiran: bersambung, tiada tanda tercicir, titik dekat hurufnya"""
    gaya, c = a
    r, masalah = ambil(gaya).RANGKA[HURUF[c][0]], []
    teks = [c, 'د' + c]
    if r[3]:
        teks += ['ب' + c, 'ل' + c, 'ع' + c]
    if r[1] and c != 'ة':
        teks += [c + 'ب', 'ب' + c + 'ب', 'س' + c + 'ج', 'م' + c + 'ا', c + 'م', c + 'ر']
    if gaya == 'diwani-jali':       # huruf Diwani yang sama, hanya ruangnya diisi
        teks = teks[:1] + teks[2:3]
    for t in teks:
        k = Khat({'teks': t, 'gaya': gaya})
        if any('TIADA RUANG' in a for a in k.amaran):
            masalah.append((gaya, t, k.amaran))
        for n, g in k.huruf:
            keping = [p for p in getattr(g, 'geoms', [g]) if p.area > 30]
            if len(keping) > 1 + sum(n.endswith(x) for x in 'كڬڭ'):       # kaf kecil memang berasingan
                masalah.append((gaya, t, f'{n} terputus kepada {len(keping)}'))
        if sum(j in TITIK or j == 'hamzah' for _, j, _ in k.tanda) != sum(x is not None for kt in k.kata for s in kt for h in s for x in [h.titik()] if not x or x[0] not in ('maddah', 'wasla')):
            masalah.append((gaya, t, 'bilangan titik salah'))
    return masalah


def dibaca(k):
    """susun semula teks daripada huruf dan baris yang dilukis"""
    satu = lambda s: s[1] if isinstance(s, tuple) else ''.join(h2(h) + ''.join(h.tanda) for h in s)
    h2 = lambda h: h.c[0] + ''.join(h.tanda_lam) + h.c[1] if len(h.c) == 2 else h.c
    return ' '.join(''.join(satu(s) for s in w) for w in k.kata)


AYAT = json.loads((AKAR / 'tajuk/al-ikhlas.json').read_text(encoding='utf-8'))['teks']
TEKS = ['سلامت هاري راي عيد الفطري', 'ڤجابت اݢام اسلام نݢري سبه', 'چينتا بهاس جيوا بڠسا', 'لا إله إلا الله محمد رسول الله',
        'رئيس مؤسسة آل الشيخ', 'ضرب ظلال غزال خوخ ذئب', 'مڽاڽي ۏيتامين کلوارݢ', '(١٤٤٨) صحة؟ نعم، شكرا!']


def satu_teks(a):
    n, t = a
    k = Khat({'teks': t, 'gaya': n})
    return n, t, dibaca(k), k.amaran


def satu_tajuk(f):
    return f, ukur(buka(f))[1]


def jalan(*a):
    return subprocess.run([sys.executable, '-m', 'khat', *map(str, a)], cwd=AKAR, capture_output=True, text=True)


def main():
    pilih = [nama_gaya(n) for n in sys.argv[1:]] or list(DAFTAR)
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        t = Tajuk(AKAR / 'tajuk/majlis-tilawah-lahad-datu.json')
        fail = eksport(t, tmp, lebar=900)
        assert len(fail) == 7 and all(Path(f).stat().st_size > 5000 for f in fail), fail
        a, b = kotak(tmp / 'majlis-tilawah-lahad-datu-hitam-lutsinar.svg'), kotak(AKAR / 'contoh/majlis-tilawah-lahad-datu-hitam-lutsinar.svg')
        assert a.shape == b.shape and abs(a - b).max() < 3, 'tajuk asas berubah daripada contoh'
        A = np.asarray(Image.open(tmp / 'majlis-tilawah-lahad-datu-hitam-lutsinar.png'))[..., 3]
        assert A[0].max() == 0 and A.max() == 255, 'latar patut lutsinar, huruf patut penuh'
        print('lulus: tajuk asas sepadan dengan contoh, 4 versi dieksport')

        with ProcessPoolExecutor() as p:
            tajuk = p.map(satu_tajuk, sorted((AKAR / 'tajuk').glob('*.json')))
            teks = p.map(satu_teks, [('thuluth', AYAT), *((n, t) for n in pilih for t in TEKS)])
            rosak = [m for r in p.map(semua_bentuk, [(n, c) for n in pilih for c in HURUF], chunksize=2) for m in r]
            assert not rosak, (len(rosak), rosak[:12])
            print(f'lulus: {len(HURUF)} huruf dalam semua bentuk dan {len(pilih)} jenis khat, bersambung dan titiknya cukup')
            for n, t, b, a in teks:
                asal = unicodedata.normalize('NFC', t)
                if t is not TEKS[-1] and 'الله' not in t:
                    assert b == asal, (n, asal, b)
                assert not any('TIADA RUANG' in x for x in a), (n, t, a)
            for f, masalah in tajuk:
                berat = [m for m in masalah if 'TIADA RUANG' in m or 'bersentuh' in m or m.startswith('alif')]
                assert not berat, (f.name, berat)
                print(f'lulus: {f.stem}, huruf tidak bersentuh dan semua tanda ada tempat')
            k = Khat({'teks': AYAT})
            assert len([1 for _, j, _ in k.tanda if not j.startswith('titik') and j not in ('hamzah', 'wasla')]) == sum(c in BARIS for c in unicodedata.normalize('NFC', AYAT))
            print(f'lulus: {len(TEKS)} teks Jawi dan Arab dalam {len(pilih)} jenis khat, huruf dan baris Al-Ikhlas sama dengan teks asal')
        a = Khat({'teks': 'دار ية'}).suku
        assert a == ['د', 'ا', 'ر', 'ية'], a
        a, b = Khat({'teks': 'بيت دار'}), Khat({'teks': 'بيت دار', 'laras': [{'suku': 1, 'dx': -100}, {'suku': 0, 'huruf': 0, 'regang': 60}, {'tanda': 0, 'dx': 0, 'dy': 30}]})
        lebar = lambda k: k.huruf[0][1].bounds[2] - k.huruf[-1][1].bounds[0]
        assert 120 < lebar(b) - lebar(a) < 200 and b.tanda[0][2].bounds[1] > a.tanda[0][2].bounds[1] + 15
        print('lulus: laras suku, sambungan dan tanda')

        r = jalan('baharu', 'dal', 'alif', 'yar', 'ha', '-o', tmp / 'daerah.json')
        d = json.loads((tmp / 'daerah.json').read_text(encoding='utf-8'))
        assert r.returncode == 0 and [h['huruf'] for h in d['huruf']] == ['dal', 'alif', 'yar', 'ha'], r.stderr
        r = jalan('semak', tmp / 'daerah.json', '-o', tmp)
        assert r.returncode == 0 and (tmp / 'daerah-semak.png').exists(), r.stderr
        assert jalan('baharu', 'dal', '-o', tmp / 'daerah.json').returncode, 'fail sedia ada tidak patut ditimpa'
        r = jalan('baharu', 'sad', '-o', tmp / 'x.json')
        assert r.returncode and 'belum dilukis' in r.stderr and not (tmp / 'x.json').exists()
        r = jalan('tulis', 'سلام 世', '-o', tmp / 'y.json')
        assert r.returncode and '世' in r.stderr and not (tmp / 'y.json').exists()
        r = jalan('tulis', 'سلام', '-o', tmp / 'salam.json', '--hasil', tmp)
        assert r.returncode == 0 and (tmp / 'salam-semak.png').exists(), r.stderr
        r = jalan('tulis', 'سلام', '-g', 'nastaliq', '-o', tmp / 'farisi.json', '--hasil', tmp)
        assert r.returncode == 0 and json.loads((tmp / 'farisi.json').read_text(encoding='utf-8'))['gaya'] == 'farisi', r.stderr
        r = jalan('tulis', 'سلام', '-g', 'entah', '-o', tmp / 'z.json')
        assert r.returncode and 'tiada' in r.stderr and not (tmp / 'z.json').exists()
        r = jalan('bina', tmp / 'salam.json', '-o', tmp, '--lebar', 700)
        assert r.returncode == 0 and (tmp / 'salam-kertas-lama.png').exists(), r.stderr
        print('lulus: rangka baharu, semakan, dan huruf yang belum ada ditolak dengan jelas')


main()
