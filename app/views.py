from app import app, render_template, request
import json

@app.route("/")
def index():
    # Merender halaman utama kasir
    return render_template('utama.html')

@app.route('/hitung', methods=['POST'])
def hitung():
    pemesan = request.form['pemesan']
    
    # Mengambil data keranjang yang dikirim sebagai string JSON dari frontend
    keranjang_json = request.form['keranjang_data']
    
    # Mengubah string JSON kembali menjadi List Python
    list_pesanan = json.loads(keranjang_json)
    
    total_bayar = 0
    
    # Hitung total server-side agar aman
    for item in list_pesanan:
        subtotal = int(item['harga']) * int(item['jumlah'])
        item['subtotal'] = subtotal
        total_bayar += subtotal

    # Render ke halaman BARU (struk.html) sesuai permintaan soal
    return render_template('struk.html', 
                           pemesan=pemesan, 
                           list_pesanan=list_pesanan, 
                           total_bayar=total_bayar)