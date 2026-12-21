# Analisis Sentimen Ulasan Pengguna Aplikasi TikTok Menggunakan Algoritma Support Vector Machine (SVM)

## Deskripsi Proyek

Proyek ini merupakan implementasi Artificial Intelligence dalam bidang Natural Language Processing (NLP) untuk menganalisis sentimen ulasan pengguna aplikasi TikTok yang diperoleh dari Google Play Store.

Penelitian ini menggunakan algoritma **Support Vector Machine (SVM)** untuk mengklasifikasikan ulasan ke dalam tiga kategori sentimen, yaitu positif, negatif, dan netral.

## Identitas

- **Nama:** Ceszia Christmas F. Turnip
- **NPM:** 2402050121
- **Program Studi:** Ilmu Komputer
- **Universitas:** Universitas HKBP Nommensen Pematangsiantar
- **Mata Kuliah:** Artificial Intelligence

## Tujuan

1. Mengolah data ulasan pengguna aplikasi TikTok.
2. Melakukan preprocessing teks sebelum pemodelan.
3. Membangun model klasifikasi sentimen menggunakan SVM.
4. Mengevaluasi performa model berdasarkan data pengujian.

## Dataset

Dataset yang digunakan berasal dari Kaggle dengan sumber ulasan pengguna aplikasi TikTok di Google Play Store.

Jumlah data akhir yang digunakan adalah **1.000 ulasan**, dengan pembagian kelas:

| Sentimen | Jumlah |
|---|---:|
| Positif | 334 |
| Negatif | 333 |
| Netral | 333 |
| **Total** | **1.000** |

Pelabelan dilakukan berdasarkan rating:
- Rating 1–2: Negatif
- Rating 3: Netral
- Rating 4–5: Positif

Label berdasarkan rating merupakan pendekatan otomatis dan belum tentu sepenuhnya menggambarkan makna sentimen dalam teks ulasan.

## Metode dan Teknologi

- Python
- Google Colab
- Pandas dan NumPy
- Natural Language Processing (NLP)
- Text Preprocessing
- TF-IDF (Term Frequency-Inverse Document Frequency)
- Support Vector Machine (SVM)
- LinearSVC
- GridSearchCV
- Scikit-learn
- Matplotlib dan Seaborn

## Tahapan Penelitian

1. Pengumpulan dataset.
2. Exploratory Data Analysis (EDA).
3. Pembersihan data.
4. Pelabelan sentimen berdasarkan rating.
5. Preprocessing teks.
6. Ekstraksi fitur menggunakan TF-IDF.
7. Pembagian data training dan testing.
8. Pelatihan model SVM.
9. Optimasi parameter menggunakan GridSearchCV.
10. Evaluasi hasil klasifikasi.

## Hasil Evaluasi Model

Model diuji menggunakan 200 data testing.

| Metrik | Hasil |
|---|---:|
| Accuracy | 48.50% |
| Macro F1-Score | 0.4825 |

### Confusion Matrix

```text
[[35, 19, 13],
 [27, 24, 15],
 [18, 11, 38]]
```

Hasil menunjukkan bahwa model sudah mampu mengklasifikasikan ulasan ke dalam tiga kategori sentimen, tetapi performanya masih perlu ditingkatkan.

## Keterbatasan

- Label sentimen ditentukan berdasarkan rating pengguna.
- Penggunaan preprocessing bahasa Inggris dapat memengaruhi ulasan yang menggunakan bahasa campuran atau slang.
- Akurasi model masih perlu ditingkatkan.
- Beberapa ulasan dapat memiliki makna yang tidak sesuai dengan rating yang diberikan.

## Struktur Repository

```text
tiktok-sentiment-analysis-svm/
├── dataset/
├── demo/
├── docs/
├── models/
├── notebooks/
├── results/
├── src/
├── README.md
├── requirements.txt
└── .gitignore
```

## Pengembangan Selanjutnya

- Meningkatkan kualitas preprocessing teks.
- Mencoba algoritma klasifikasi lainnya.
- Menggunakan data yang lebih beragam.
- Meningkatkan performa model.
- Mengembangkan aplikasi demo untuk prediksi sentimen.

## Penulis

**Ceszia Christmas F. Turnip**

Mahasiswa Ilmu Komputer  
Universitas HKBP Nommensen Pematangsiantar

---

*Proyek ini dibuat sebagai tugas besar mata kuliah Artificial Intelligence.*
