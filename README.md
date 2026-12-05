# LAPDIAG - Sistem Pakar Diagnosis Kerusakan Laptop

## Deskripsi Proyek

LAPDIAG (Laptop Diagnosis) merupakan aplikasi berbasis web yang dikembangkan untuk membantu pengguna melakukan diagnosis awal terhadap kemungkinan kerusakan laptop berdasarkan gejala yang dialami.

Aplikasi ini menggunakan konsep Sistem Pakar dengan metode Forward Chaining. Pengguna memilih gejala kerusakan laptop, kemudian menjawab pertanyaan konfirmasi dengan pilihan Ya atau Tidak. Sistem akan memproses jawaban tersebut berdasarkan basis pengetahuan dan aturan yang telah dibuat untuk menghasilkan kemungkinan diagnosis, penyebab, serta solusi perbaikan.

## Tujuan Aplikasi

1. Membantu pengguna mengenali kemungkinan kerusakan laptop.
2. Menerapkan metode Forward Chaining dalam sistem pakar.
3. Memberikan informasi awal mengenai penyebab dan solusi kerusakan laptop.
4. Menerapkan konsep kecerdasan buatan ke dalam aplikasi berbasis web.

## Teknologi yang Digunakan

- Python
- Flask
- HTML
- CSS
- Metode Forward Chaining

## Fitur Aplikasi

- Halaman utama LAPDIAG.
- Pemilihan 10 gejala kerusakan laptop.
- Pertanyaan konfirmasi dengan jawaban Ya atau Tidak.
- Proses diagnosis menggunakan mesin inferensi.
- Tampilan hasil diagnosis.
- Informasi kemungkinan penyebab dan solusi perbaikan.
- Fitur konsultasi kembali.

## Struktur Folder

```text
LAPDIAG/
│
├── app.py
│
├── engine/
│   └── inference_engine.py
│
├── templates/
│   ├── index.html
│   ├── konsultasi.html
│   ├── konfirmasi.html
│   └── hasil.html
│
├── static/
│   └── style.css
│
├── requirements.txt
└── README.md
```

## Persyaratan Sistem

- Python 3
- Web browser (Google Chrome atau Microsoft Edge)
- Flask

## Cara Instalasi dan Menjalankan Aplikasi

1. Pastikan Python sudah terinstal pada komputer.
2. Buka terminal pada folder proyek LAPDIAG.
3. Instal Flask dengan perintah:

```bash
pip install flask
```

4. Jalankan aplikasi menggunakan perintah:

```bash
python app.py
```

5. Buka browser dan akses alamat lokal yang ditampilkan pada terminal, biasanya:

```text
http://127.0.0.1:5000
```

## Metode Kecerdasan Buatan

Aplikasi LAPDIAG menggunakan metode Forward Chaining, yaitu metode penalaran yang dimulai dari fakta atau gejala yang diberikan pengguna, kemudian dicocokkan dengan aturan yang tersedia untuk menghasilkan kesimpulan.

Proses diagnosis dilakukan melalui tahapan:
1. Pengguna memilih gejala kerusakan laptop.
2. Sistem menampilkan pertanyaan konfirmasi.
3. Pengguna menjawab pertanyaan dengan Ya atau Tidak.
4. Mesin inferensi mencocokkan jawaban dengan aturan diagnosis.
5. Sistem menampilkan hasil diagnosis jika aturan terpenuhi.

## Pengujian Sistem

Pengujian dilakukan menggunakan lima skenario dengan kombinasi gejala dan jawaban konfirmasi yang berbeda. Pengujian bertujuan untuk mengetahui kesesuaian hasil diagnosis yang dihasilkan oleh sistem dengan hasil yang diharapkan.

## Identitas Pengembang

Nama: Ganjar Nopandi  
NIM: 241011400488  
Kelas: 05TPLP012  
Mata Kuliah: Kecerdasan Buatan  
Dosen Pengampu: Muhammad Yasser  
Tahun: 2026

## Catatan

LAPDIAG merupakan sistem untuk diagnosis awal berdasarkan basis pengetahuan yang tersedia. Hasil diagnosis bukan pengganti pemeriksaan langsung oleh teknisi laptop.