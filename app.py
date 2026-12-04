import json
from flask import Flask, render_template, request, redirect, url_for, jsonify
from barang import ringkasan
from penyimpanan import baca, simpan, cari

app = Flask(__name__)


def validasi(form):
    nama = form.get('nama', '').strip()
    kategori = form.get('kategori', '')
    stok = int(form.get('stok', ''))
    harga = int(form.get('harga', ''))
    if not nama or len(nama) > 100 or kategori not in ('Elektronik', 'Non Elektronik') or not 0 <= stok <= 1000000 or not 0 <= harga <= 1000000000:
        raise ValueError('Data tidak valid. Periksa nama, kategori, stok dan harga.')
    return dict(nama=nama, kategori=kategori, stok=stok, harga=harga)


@app.get('/')
def index():
    daftar = baca()
    hasil, total = ringkasan(daftar)
    return render_template('index.html', daftar=daftar, hasil=hasil, total=total)


@app.route('/tambah', methods=['GET', 'POST'])
@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def form(id=None):
    daftar = baca()
    item = cari(daftar, id) if id is not None else {}
    if item is None:
        return 'Barang tidak ditemukan', 404
    if request.method == 'POST':
        try:
            data = validasi(request.form)
        except ValueError:
            return render_template('form.html', item=request.form, error='Isi data dengan benar (stok dan harga bilangan bulat tidak negatif).'), 400
        if id is None:
            data['id'] = max((b['id'] for b in daftar), default=0) + 1
            daftar.append(data)
        else:
            item.update(data)
        simpan(daftar)
        return redirect(url_for('index'))
    return render_template('form.html', item=item)


@app.post('/hapus/<int:id>')
def hapus(id):
    daftar = baca()
    item = cari(daftar, id)
    if item is None:
        return 'Barang tidak ditemukan', 404
    daftar.remove(item)
    simpan(daftar)
    return redirect(url_for('index'))


@app.get('/api/barang')
def api_barang():
    try:
        return jsonify(baca())
    except (OSError, ValueError):
        return jsonify(pesan='Gagal membaca data JSON'), 500


@app.get('/api/barang/<id>')
def api_detail(id):
    if not id.isascii() or not id.isdigit() or len(id) > 10 or int(id) < 1:
        return jsonify(pesan='ID tidak valid'), 400
    try:
        item = cari(baca(), int(id))
        if item is None:
            return jsonify(pesan='Barang tidak ditemukan'), 404
        return jsonify(item)
    except (OSError, ValueError):
        return jsonify(pesan='Gagal membaca data JSON'), 500

@app.errorhandler(OSError)
@app.errorhandler(json.JSONDecodeError)
def gagal(error):
    return 'File data tidak dapat dibaca atau disimpan.', 500


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000, threaded=False)
