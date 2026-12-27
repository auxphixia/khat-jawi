"""python3 -m khat senarai | baharu | semak | bina   (tambah -h untuk pilihan)"""
import argparse
import sys
from pathlib import Path

from . import susun, tanda


def main():
    p = argparse.ArgumentParser(prog='khat', description='Khat thuluth sebaris, dilukis goresan demi goresan')
    s = p.add_subparsers(dest='arahan', required=True)
    a = s.add_parser('senarai', help='kumpulan huruf dan tanda yang ada')
    a.add_argument('--gambar', help='tulis juga helaian contoh PNG ke fail ini')
    a = s.add_parser('baharu', help='rangka tajuk baharu daripada kumpulan huruf yang ada')
    a.add_argument('kumpulan', nargs='+', help='ikut turutan baca, cth. dal alif yar; dal:2 untuk pilih v')
    a.add_argument('-o', '--fail', required=True, help='fail JSON yang akan ditulis')
    a = s.add_parser('semak', help='ukur dan lukis gambar semakan')
    a.add_argument('tajuk')
    a.add_argument('-o', '--out', default='hasil')
    a = s.add_parser('bina', help='eksport SVG dan PNG')
    a.add_argument('tajuk')
    a.add_argument('-o', '--out', default='hasil')
    a.add_argument('--versi', nargs='+', choices=['hitam', 'emas', 'gelap', 'kertas'], default=['hitam', 'emas', 'gelap', 'kertas'])
    a.add_argument('--lebar', type=int, default=6000, help='lebar PNG dalam piksel')
    o = p.parse_args()

    if o.arahan == 'senarai':
        for n in susun.DAFTAR:
            print(f'{n:9} {susun.MAKNA[n]}')
        for k, js in tanda.KELAS.items():
            print(f'{k:9} {", ".join(js)}')
        if o.gambar:
            from .helaian import helaian
            print(helaian(o.gambar))
        return
    from .tajuk import Tajuk, rangka, tulis
    if o.arahan == 'baharu':
        if Path(o.fail).exists():
            sys.exit(f'{o.fail} sudah ada; pilih nama lain supaya kerja lama tidak hilang')
        Path(o.fail).parent.mkdir(parents=True, exist_ok=True)
        d, tiada = rangka(o.kumpulan, Path(o.fail).stem)
        tulis(d, o.fail)
        print(f"{o.fail}: {len(d['huruf'])} kumpulan, {len(d['tanda'])} tanda disalin dari tajuk asas")
        if tiada:
            print('Tiada titik atau baris untuk disalin, letak sendiri:', ', '.join(tiada))
        print('Baris (harakat) disalin mengikut perkataan asal. Betulkan ikut perkataan baharu, isi "teks", kemudian: semak')
        return
    t = Tajuk(o.tajuk)
    if o.arahan == 'semak':
        from .semak import gambar, ukur
        R, X = ukur(t)
        print('\n'.join(R))
        print('\n'.join('! ' + x for x in X) or 'Tiada masalah yang boleh diukur')
        print(gambar(t, f'{o.out}/{t.nama}-semak.png'))
    else:
        from .eksport import eksport
        for x in t.amaran:
            print('!', x)
        print('\n'.join(eksport(t, o.out, o.versi, o.lebar)))


main()
