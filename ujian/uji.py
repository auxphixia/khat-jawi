"""python3 ujian/uji.py   Ujian ringkas; tidak menilai kecantikan khat, itu kerja mata."""
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image

AKAR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(AKAR))
from khat.eksport import eksport
from khat.semak import ukur
from khat.tajuk import Tajuk


def kotak(svg):
    """kotak setiap huruf dan tanda dalam satu SVG"""
    r = []
    for d in re.findall(r'<path d="([^"]*)"', Path(svg).read_text()):
        n = np.array(re.findall(r'(-?[\d.]+) (-?[\d.]+)', d), float)
        r.append([*n.min(0), *n.max(0)])
    return np.array(r)


def jalan(*a):
    return subprocess.run([sys.executable, '-m', 'khat', *map(str, a)], cwd=AKAR, capture_output=True, text=True)


def main():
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

        for f in sorted((AKAR / 'tajuk').glob('*.json')):
            _, masalah = ukur(Tajuk(f))
            berat = [m for m in masalah if 'TIADA RUANG' in m or 'bersentuh' in m or m.startswith('alif')]
            assert not berat, (f.name, berat)
            print(f'lulus: {f.stem}, huruf tidak bersentuh dan semua tanda ada tempat')

        r = jalan('baharu', 'dal', 'alif', 'yar', 'ha', '-o', tmp / 'daerah.json')
        d = json.loads((tmp / 'daerah.json').read_text(encoding='utf-8'))
        assert r.returncode == 0 and [h['huruf'] for h in d['huruf']] == ['dal', 'alif', 'yar', 'ha'], r.stderr
        r = jalan('semak', tmp / 'daerah.json', '-o', tmp)
        assert r.returncode == 0 and (tmp / 'daerah-semak.png').exists(), r.stderr
        assert jalan('baharu', 'dal', '-o', tmp / 'daerah.json').returncode, 'fail sedia ada tidak patut ditimpa'
        r = jalan('baharu', 'sad', '-o', tmp / 'x.json')
        assert r.returncode and 'belum dilukis' in r.stderr and not (tmp / 'x.json').exists()
        print('lulus: rangka baharu, semakan, dan huruf yang belum ada ditolak dengan jelas')


main()
