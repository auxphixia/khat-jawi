"""python3 -m khat tulis | semak | bina | carta | banding | keliru | senarai | baharu   (tambah -h untuk pilihan)"""
import argparse
import sys
from pathlib import Path

from . import susun, tanda
from .gaya import DAFTAR, nama_gaya


def periksa(t, out):
    from .semak import gambar, ukur
    R, X = ukur(t)
    print('\n'.join(R))
    if hasattr(t, 'suku'):
        print('Suku: ' + '  '.join(f'{i}={n}' for i, n in enumerate(t.suku)))
    print('\n'.join('! ' + x for x in X) or 'Tiada masalah yang boleh diukur')
    print(gambar(t, f'{out}/{t.nama}-semak.png'))


def main():
    p = argparse.ArgumentParser(prog='khat', description='Khat untuk teks Jawi dan Arab dalam beberapa jenis, dilukis goresan demi goresan')
    s = p.add_subparsers(dest='arahan', required=True)
    a = s.add_parser('tulis', help='teks Jawi atau Arab -> fail tajuk automatik dan gambar semakan')
    a.add_argument('teks', help='teks dalam petikan, atau @nama-fail.txt')
    a.add_argument('-o', '--fail', required=True, help='fail JSON yang akan ditulis')
    a.add_argument('-g', '--gaya', default='thuluth', type=nama_gaya, help='jenis khat: ' + ', '.join(DAFTAR) + ' (asal thuluth)')
    a.add_argument('--baris', type=int, default=1, help='bilangan baris (asal 1)')
    a.add_argument('--hias', type=int, default=0, help='bilangan pengisi kecil (asal 0)')
    a.add_argument('--hasil', default='hasil', help='folder gambar semakan')
    a = s.add_parser('carta', help='gambar semua huruf dalam semua bentuk')
    a.add_argument('-o', '--out', default='hasil/carta-huruf.png')
    a.add_argument('-g', '--gaya', default='thuluth', type=nama_gaya, help='jenis khat: ' + ', '.join(DAFTAR))
    a = s.add_parser('banding', help='teks yang sama dalam semua jenis khat, satu gambar')
    a.add_argument('teks', nargs='+', help='satu atau lebih teks')
    a.add_argument('-o', '--out', default='hasil/banding.png')
    a.add_argument('-g', '--gaya', nargs='+', type=nama_gaya, default=list(DAFTAR), help='jenis yang dibandingkan (asal semua)')
    a = s.add_parser('keliru', help='pasangan huruf yang mudah disalah baca, untuk dinilai dengan mata')
    a.add_argument('-o', '--out', default='hasil/keliru.png')
    a.add_argument('-g', '--gaya', default='thuluth', type=nama_gaya, help='jenis khat: ' + ', '.join(DAFTAR))
    a = s.add_parser('senarai', help='kumpulan huruf dan tanda untuk tajuk susunan tangan')
    a.add_argument('--gambar', help='tulis juga helaian contoh PNG ke fail ini')
    a = s.add_parser('baharu', help='rangka tajuk susunan tangan daripada kumpulan huruf yang ada')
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
    if o.arahan == 'carta':
        from .carta import carta
        print(carta(o.out, gaya=o.gaya))
        return
    if o.arahan == 'banding':
        from .carta import banding
        print(banding(o.teks, o.out, o.gaya))
        return
    if o.arahan == 'keliru':
        from .carta import keliru
        print(keliru(o.out, o.gaya))
        return
    from .tajuk import buka, rangka, tulis
    if o.arahan == 'tulis':
        if Path(o.fail).exists():
            sys.exit(f'{o.fail} sudah ada; pilih nama lain supaya kerja lama tidak hilang')
        teks = Path(o.teks[1:]).read_text(encoding='utf-8') if o.teks.startswith('@') else o.teks
        d = {'nama': Path(o.fail).stem, 'teks': ' '.join(teks.split()), 'gaya': o.gaya, 'status': 'draf, belum disemak khattat', 'baris': o.baris, 'hias': o.hias, 'laras': []}
        from .teks import Khat
        t = Khat(d)             # huruf yang tiada bentuk ditolak di sini, sebelum fail ditulis
        Path(o.fail).parent.mkdir(parents=True, exist_ok=True)
        tulis(d, o.fail)
        print(f'{o.fail}: {o.gaya}, {len(t.kata)} kata, {len(t.suku)} suku')
        periksa(t, o.hasil)
        return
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
    t = buka(o.tajuk)
    if o.arahan == 'semak':
        periksa(t, o.out)
    else:
        from .eksport import eksport
        for x in t.amaran:
            print('!', x)
        print('\n'.join(eksport(t, o.out, o.versi, o.lebar)))


main()
