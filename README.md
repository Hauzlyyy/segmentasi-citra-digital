<p align="center"><strong>Bahasa Indonesia</strong> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">简体中文</a></p>

<h1 align="center">
  <img src="assets/banners/segmentation-header.svg" width="1200" alt="DIGITAL IMAGE SEGMENTATION">
</h1>

<p align="center"><strong>Computer Vision • Digital Image Processing • Python</strong></p>

<p align="center">A collection of digital image segmentation implementations using classical computer vision and image processing techniques.</p>

<p align="center">
  <a href="https://www.python.org/"><img alt="Python" src="https://img.shields.io/badge/Python-3.11%2B-0284C7?logo=python&logoColor=white&amp;style=flat-square"></a>
  <a href="https://opencv.org/"><img alt="OpenCV" src="https://img.shields.io/badge/OpenCV-0284C7?logo=opencv&logoColor=white&amp;style=flat-square"></a>
  <a href="https://numpy.org/"><img alt="NumPy" src="https://img.shields.io/badge/NumPy-0284C7?logo=numpy&logoColor=white&amp;style=flat-square"></a>
  <a href="https://matplotlib.org/"><img alt="Matplotlib" src="https://img.shields.io/badge/Matplotlib-0284C7?style=flat-square"></a>
  <a href="https://scikit-image.org/"><img alt="scikit-image" src="https://img.shields.io/badge/scikit--image-0284C7?style=flat-square"></a>
</p>

<p align="center">
  <img alt="Proyek praktikum" src="https://img.shields.io/badge/project-Computer%20Vision%20Lab-0C4A6E?style=flat-square">
  <img alt="10 segmentation techniques" src="https://img.shields.io/badge/segmentation%20techniques-10-0284C7?style=flat-square">
  <a href="https://github.com/Hauzlyyy/segmentasi-citra-digital/actions/workflows/ci.yml"><img alt="Repository checks" src="https://github.com/Hauzlyyy/segmentasi-citra-digital/actions/workflows/ci.yml/badge.svg?branch=main"></a>
</p>

## Tentang proyek

Segmentasi membagi citra menjadi wilayah yang mewakili objek, latar, atau bagian yang memiliki sifat serupa. Proyek praktikum ini memperlihatkan bagaimana intensitas, warna, batas, dan kedekatan piksel dapat digunakan untuk mengisolasi objek. Masker dan panel antara membantu melihat pengaruh pencahayaan, derau, dan pemilihan parameter pada setiap latihan.

## Ringkasan proyek

| Metrik | Isi |
| --- | --- |
| Skrip proyek | 13 |
| Citra uji yang dibaca program | 3 |
| Citra referensi tambahan | 1 |
| Gambar keluaran asli | 29 |
| Teknik yang didokumentasikan | 10 |
| Bahasa | Python |
| Dependensi langsung | OpenCV, NumPy, Matplotlib, scikit-image |

Tiga citra uji terdiri dari satu citra sintetis, satu foto kembang sepatu, dan satu foto berisi dua anak kucing. [Segmentasi Citra.jpeg](Segmentasi%20Citra.jpeg) merupakan referensi visual tambahan yang tidak dibaca oleh skrip. Sebagian keluaran berupa masker, sebagian berupa panel langkah, dan sebagian berupa gambar akhir.

### Latihan tambahan · Inspeksi tutup kaleng

Buka [notebook inspeksi](inspeksi-tutup-kaleng/inspeksi_tutup_kaleng.ipynb) untuk mengukur lipatan bibir dan persentase noda pada tutup kaleng. Siapkan tepat tiga foto sendiri dalam format JPG, JPEG, PNG, atau WebP. Angka contoh di dalam teks berasal dari foto kalibrasi. Tabel dan grafik mengikuti foto yang kamu masukkan.

- **Colab** — pilih **Runtime → Run all** lalu unggah ketiga foto sekaligus.
- **Lokal** — setelah memasang dependensi proyek, jalankan `python -m pip install jupyterlab pandas`. Letakkan foto di samping notebook, buka `jupyter lab` dan jalankan semua sel.

## Metode segmentasi

Ambang batas merupakan keluarga teknik. Otsu global dan ambang Gaussian adaptif dihitung masing-masing. Deteksi tepi, deteksi kontur, dan pembuatan masker poligon merupakan tahap berbeda, tampak dalam satu rangkaian pada `Tugas_2.py`.

- **Otsu global.** Memilih satu ambang intensitas untuk memisahkan latar dan objek dengan memaksimalkan variasi antarkelas. Praktis saat kedua kelas terpisah jelas, tetapi bayangan atau gradien dapat membuat satu ambang kurang sesuai. Kode [`Tugas_1.py`](Tugas_1.py) · [Contoh](hasil/01_mask_otsu.png).
- **Ambang Gaussian adaptif.** Menghitung ambang tiap piksel dari jendela lokal berbobot Gaussian. Membantu saat pencahayaan berubah, dengan hasil yang peka terhadap ukuran blok dan nilai pengurang. Kode [`Tugas_1.py`](Tugas_1.py) · [Contoh](hasil/01_mask_adaptif.png).
- **Deteksi tepi Canny.** Mencari perubahan intensitas kuat setelah Gaussian blur. Berguna untuk menemukan batas yang tajam. Tepi dapat terputus pada objek berkontras rendah atau bila ambangnya terlalu tinggi. Kode [`Tugas_2.py`](Tugas_2.py) · [`soal2.py`](soal2.py) · [Contoh](hasil/02_tepi_dan_kontur.png).
- **Deteksi kontur.** Menelusuri batas pada citra biner. Kontur dipilih lewat posisi titik pada poligon atau luas terbesar pada foto bunga. Berguna untuk mengukur dan mengekstrak bentuk. Celah pada tepi dapat menghasilkan kontur yang keliru. Kode [`Tugas_2.py`](Tugas_2.py) · [`soal2.py`](soal2.py) · [Contoh](hasil/latihan2_02_kontur.png).
- **Masker poligon.** Mengisi interior kontur poligon terpilih untuk menghasilkan masker biner. Masker berguna untuk memilih wilayah objek. Bentuknya bergantung pada ketepatan kontur yang ditemukan. Kode [`Tugas_2.py`](Tugas_2.py) · [Contoh](hasil/02_mask_poligon.png).
- **Region growing.** Memperluas titik benih lewat delapan tetangga dengan intensitas yang cukup dekat dengan rata-rata wilayah. Menjaga konektivitas wilayah. Benih atau toleransi yang kurang tepat dapat membuat wilayah merembet atau terpotong. Kode [`Tugas_3.py`](Tugas_3.py) · [Contoh](hasil/03_region_growing.png).
- **K-Means.** Mengelompokkan piksel dalam empat klaster CIELAB untuk menguantisasi warna dan memilih warna target. Berguna untuk meringkas palet. Jumlah klaster dan perbedaan warna yang kecil memengaruhi hasil karena posisi piksel tidak menjadi fitur. Kode [`Tugas_4.py`](Tugas_4.py) · [`soal3.py`](soal3.py) · [Contoh](hasil/latihan2_03_kmeans.png).
- **Watershed.** Mengembangkan wilayah dari penanda berbasis transformasi jarak untuk memisahkan lingkaran atau anak kucing yang bersentuhan. Membantu menemukan batas antarbenda. Penanda yang buruk dapat menyebabkan pemisahan berlebih atau kurang. Kode [`Tugas_5.py`](Tugas_5.py) · [`soal5.py`](soal5.py) · [Contoh](hasil/latihan2_05_watershed.png).
- **Segmentasi warna HSV.** Memilih dua rentang hue merah, lalu menjalankan opening dan closing untuk membersihkan masker kelopak. Mudah diatur saat warnanya khas. Perubahan iluminasi dan objek lain yang juga merah dapat memengaruhi masker. Kode [`soal1.py`](soal1.py) · [Contoh](hasil/latihan2_01_kelopak.png).
- **GrabCut.** Memperkirakan latar dan objek secara iteratif dari kotak pembatas, lalu menutup celah kecil pada masker. Berguna saat ambang warna sederhana tidak cukup. Hasil bergantung pada kotak awal dan kemiripan warna antara latar dan objek. Kode [`soal4.py`](soal4.py) · [Contoh](hasil/latihan2_04_grabcut.png).

## Alur pengolahan citra

```mermaid
flowchart TD
    A["Citra masukan"] --> B["Prapemrosesan bila diperlukan"]
    B --> C["Metode segmentasi"]
    C --> D["Masker, kontur, atau label"]
    D --> E["Pascapemrosesan bila diperlukan"]
    E --> F["Masker, panel, atau hasil akhir"]
```

Prapemrosesan dapat berupa konversi warna atau Gaussian blur. Operasi morfologi, pengisian kontur, dan pewarnaan garis pembatas digunakan sesuai latihan. Pada beberapa latihan, morfologi dilakukan pada tepi atau masker antara sebelum pemisahan akhir.

## Galeri hasil segmentasi

### Citra sintetis · Watershed

Lingkaran bersentuhan dipisahkan dengan penanda berbasis jarak. Panel memperlihatkan potongan citra yang dipakai oleh algoritma.

**Citra asli · Masker segmentasi**

<p>
  <a href="citra_uji_segmentasi.png"><img src="citra_uji_segmentasi.png" width="376" alt="Citra asli — Citra uji sintetis"></a>
  <a href="hasil/05_garis_pemisah.png"><img src="hasil/05_garis_pemisah.png" width="376" alt="Masker segmentasi — Masker garis pemisah"></a>
</p>

**Citra olahan · Hasil akhir**

<p>
  <a href="hasil/05_watershed.png"><img src="hasil/05_watershed.png" width="376" alt="Citra olahan — Panel pengolahan Watershed"></a>
  <a href="hasil/05_hasil_watershed.png"><img src="hasil/05_hasil_watershed.png" width="376" alt="Hasil akhir — Garis pemisah merah pada lingkaran"></a>
</p>

Lihat juga [Otsu dan adaptif](hasil/01_ambang_batas.png) · [Tepi dan kontur](hasil/02_tepi_dan_kontur.png) · [Region growing](hasil/03_region_growing.png) · [K-Means](hasil/04_kmeans_warna.png).

### Kembang sepatu · HSV

Dua rentang merah dan morfologi menghasilkan masker kelopak. Panel membandingkan masker sebelum dan sesudah pembersihan.

**Citra asli · Masker segmentasi**

<p>
  <a href="Citra_Bunga.jpg"><img src="Citra_Bunga.jpg" width="376" alt="Citra asli — Foto asli kembang sepatu"></a>
  <a href="hasil/latihan2_01_mask_hsv.png"><img src="hasil/latihan2_01_mask_hsv.png" width="376" alt="Masker segmentasi — Masker biner kelopak"></a>
</p>

**Citra olahan · Hasil akhir**

<p>
  <a href="hasil/latihan2_01_hsv.png"><img src="hasil/latihan2_01_hsv.png" width="376" alt="Citra olahan — Tahapan HSV dan morfologi"></a>
  <a href="hasil/latihan2_01_kelopak.png"><img src="hasil/latihan2_01_kelopak.png" width="376" alt="Hasil akhir — Kelopak merah hasil isolasi"></a>
</p>

Lihat juga [Potongan bunga dan daun](hasil/latihan2_02_potongan_bunga_daun.png) · [Kuantisasi K-Means](hasil/latihan2_03_kuantisasi.png).

### Dua anak kucing · GrabCut dan Watershed

GrabCut mengisolasi kedua kucing. Watershed memakai masker itu untuk memisahkan wilayah kiri dan kanan.

**Citra asli · Masker segmentasi**

<p>
  <a href="Citra_Hewan.jpg"><img src="Citra_Hewan.jpg" width="376" alt="Citra asli — Foto asli kedua anak kucing"></a>
  <a href="hasil/latihan2_04_mask_kucing.png"><img src="hasil/latihan2_04_mask_kucing.png" width="376" alt="Masker segmentasi — Masker GrabCut kedua kucing"></a>
</p>

**Citra olahan · Hasil akhir**

<p>
  <a href="hasil/latihan2_05_watershed.png"><img src="hasil/latihan2_05_watershed.png" width="376" alt="Citra olahan — Panel jarak, penanda, dan label Watershed"></a>
  <a href="hasil/latihan2_05_garis_merah.png"><img src="hasil/latihan2_05_garis_merah.png" width="376" alt="Hasil akhir — Foto dengan garis pemisah merah"></a>
</p>

Lihat juga [Isolasi GrabCut](hasil/latihan2_04_siluet_kucing.png) · [Masker kucing kiri](hasil/latihan2_05_mask_kucing_kiri.png) · [Masker kucing kanan](hasil/latihan2_05_mask_kucing_kanan.png).

## Teknologi dan pustaka

| Pustaka | Peran |
| --- | --- |
| [OpenCV](https://opencv.org/) | Operasi citra, masker, kontur, klaster, dan jendela pratinjau. |
| [NumPy](https://numpy.org/) | Representasi piksel, operasi array, dan pembuatan citra sintetis. |
| [Matplotlib](https://matplotlib.org/) | Penyusunan dan penyimpanan panel perbandingan. |
| [scikit-image](https://scikit-image.org/) | Watershed pada percobaan lingkaran bersentuhan. |

Git dan GitHub digunakan untuk riwayat versi, publikasi, dan pemeriksaan otomatis.

## Struktur proyek

```text
segmentasi-citra-digital/
├── .github/workflows/ci.yml    Workflow pemeriksaan GitHub Actions
├── assets/                    Banner dan social preview
│   ├── banners/
│   └── social-preview.jpg
├── docs/portfolio.json        Metadata portofolio tiga bahasa
├── hasil/                     29 gambar keluaran asli
├── inspeksi-tutup-kaleng/     Notebook inspeksi tutup kaleng
├── tests/                     Pengujian dan checksum gambar asli
├── *.py                       13 skrip praktikum dan utilitas
├── *.jpg, *.jpeg, *.png        3 citra uji serta 1 citra referensi
├── README.md
├── README.en.md
├── README.zh-CN.md
├── requirements.txt
└── .gitignore
```

## Instalasi dan penggunaan

Gunakan Python 3.11 atau lebih baru serta Git. Contoh di bawah dijalankan dari direktori proyek.

```bash
git clone https://github.com/Hauzlyyy/segmentasi-citra-digital.git
cd segmentasi-citra-digital
```

### Windows PowerShell

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### Linux / macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Instal dependensi dan jalankan contoh

```bash
python -m pip install -r requirements.txt
python Tugas_1.py
python soal1.py
```

`Tugas_1.py` sampai `Tugas_5.py` memakai citra sintetis. `soal1.py` sampai `soal3.py` memakai foto bunga, sedangkan `soal4.py` dan `soal5.py` memakai foto anak kucing. `Latihan_Segmentasi_Bunga_dan_Hewan.py` menampilkan panel masukan. Untuk membuat ulang citra sintetis, jalankan `python Latihan_Praktikum_Segmentasi_Citra_Digital.py`.

Jalankan contoh pada desktop dengan dukungan GUI OpenCV. Tekan tombol apa saja atau tutup jendela untuk melanjutkan. Menjalankan skrip akan menulis ulang keluaran terkait di `hasil/`. Gunakan perintah pengujian di bawah untuk menjalankan semua contoh tanpa layar dan tanpa menyentuh gambar yang dilacak Git.

### Pengujian tanpa layar

```bash
python -m unittest discover -s tests -v
```

## Contoh penerapan

Teknik segmentasi dapat mendukung deteksi objek, analisis citra medis, persepsi kendaraan otonom, pemantauan tanaman, inspeksi kualitas industri, penghapusan latar, dan sistem visi komputer lain. Proyek ini menyediakan latihan teknik dasar pada citra yang disertakan.

## Penulis

**Ega Maulana Arda Saputra** · [Hauzlyyy](https://github.com/Hauzlyyy)

- **Universitas** Universitas Teknologi Yogyakarta
- **Program studi** Informatika
- **Minat** Kecerdasan buatan, pembelajaran mesin, sains data, visi komputer, dan rekayasa perangkat lunak
- **Portofolio** [ega-portfolio.netlify.app](https://ega-portfolio.netlify.app/)
- [Metadata proyek dalam tiga bahasa](docs/portfolio.json) · [Social preview](assets/social-preview.jpg)

<p align="center">
  <img src="assets/banners/segmentation-footer.svg" width="1200" alt="Developed by Ega Maulana Arda Saputra. Learning, Building, and Exploring Computer Vision.">
</p>
