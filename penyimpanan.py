import json
from pathlib import Path

FILE = Path(__file__).parent / 'data' / 'barang.json'


def baca():
    with FILE.open(encoding='utf-8') as f:
        return json.load(f)


def simpan(daftar):
    sementara = FILE.with_suffix('.tmp')
    sementara.write_text(json.dumps(daftar, indent=4, ensure_ascii=False), encoding='utf-8')
    sementara.replace(FILE)


def cari(daftar, id):
    for item in daftar:
        if item['id'] == id:
            return item
    return None
