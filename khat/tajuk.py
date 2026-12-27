"""Baca, bina dan rangka fail tajuk (tajuk/*.json)."""
import json
from pathlib import Path

from . import susun, tanda
from .pena import mv, shape
from .teks import Khat

AKAR = Path(__file__).resolve().parent.parent
ASAS = AKAR / 'tajuk' / 'majlis-tilawah-lahad-datu.json'


class Tajuk:
    def __init__(self, fail):
        fail = Path(fail)
        self.data = d = json.loads(fail.read_text(encoding='utf-8'))
        self.nama = d.get('nama') or fail.stem
        self.item = d['huruf']
        self.huruf = susun.baris(self.item, d.get('gap', 8))
        self.tanda, self.amaran = tanda.letak(self.huruf, d.get('tanda', []))

    @property
    def bentuk(self):
        return [g for _, g in self.huruf] + [g for _, _, g in self.tanda]

    def tuan(self, i):
        """kumpulan huruf yang memiliki tanda ke-i"""
        return self.data['tanda'][i]['h']

    def tarikan(self):
        """semua goresan pada tempatnya, untuk warna dakwat"""
        r = []
        for item, (_, g) in zip(self.item, self.huruf):
            l = susun.goresan(item)
            g0 = shape(l, susun.PEN)
            r += mv(l, g.bounds[0] - g0.bounds[0], g.bounds[1] - g0.bounds[1])
        return r


def buka(fail):
    """fail yang ada 'huruf' = tajuk susunan tangan; yang ada 'teks' sahaja = susunan automatik"""
    d = json.loads(Path(fail).read_text(encoding='utf-8'))
    return Tajuk(fail) if 'huruf' in d else Khat({'nama': Path(fail).stem, **{k: v for k, v in d.items() if v != ''}})


def rangka(nama_kumpulan, nama):
    """rangka tajuk baharu: titik dan baris disalin dari tajuk asas mengikut kumpulan huruf"""
    asas = json.loads(ASAS.read_text(encoding='utf-8'))
    ah = asas['huruf']
    huruf, tnd, tiada = [], [], []
    for n, k in enumerate(nama_kumpulan):
        k, _, v = k.partition(':')
        if k not in susun.DAFTAR:
            susun.kumpulan(k)
        lalu = nama_kumpulan[n - 1].partition(':')[0] if n else None
        depan = nama_kumpulan[n + 1].partition(':')[0] if n + 1 < len(nama_kumpulan) else None
        calon = [i for i, h in enumerate(ah) if h['huruf'] == k]
        # pilih contoh yang jirannya sama; jarak dx hanya bermakna kalau huruf sebelumnya sama
        skor = lambda i: 2 * (i > 0 and ah[i - 1]['huruf'] == lalu) + (i + 1 < len(ah) and ah[i + 1]['huruf'] == depan)
        if calon:
            i = max(calon, key=lambda i: (skor(i), -i))
            it = dict(ah[i])
            if not (i > 0 and ah[i - 1]['huruf'] == lalu):
                it.pop('dx', None)
            for t in asas['tanda']:
                if t['h'] == i and tanda.KELAS_BAGI[t['jenis']] in ('titik', 'baris'):
                    tnd.append({**t, 'h': n})
        else:
            it = {'huruf': k}
            tiada.append(k)
        if v:
            it['v'] = float(v) if '.' in v else int(v)
        huruf.append(it)
    tnd.sort(key=lambda t: tanda.KELAS_BAGI[t['jenis']] != 'titik')   # titik dapat tempat dahulu
    return {'nama': nama, 'teks': '', 'status': 'draf, belum disemak khattat', 'huruf': huruf, 'tanda': tnd}, tiada


def tulis(d, fail):
    """JSON satu item sebaris supaya senang disunting"""
    b = lambda L: '[\n' + ',\n'.join('    ' + json.dumps(x, ensure_ascii=False) for x in L) + '\n  ]'
    isi = [f'  {json.dumps(k)}: ' + (b(v) if k in ('huruf', 'tanda', 'laras') and v else json.dumps(v, ensure_ascii=False)) for k, v in d.items()]
    Path(fail).write_text('{\n' + ',\n'.join(isi) + '\n}\n', encoding='utf-8')
