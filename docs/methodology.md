# Metodologi Penelitian

## Tujuan
Mengklasifikasikan ulasan aplikasi TikTok dari Google Play Store ke dalam sentimen positif, negatif, dan netral.

## Sumber dan ukuran data
Dataset Kaggle `tiktok_google_play_reviews.csv`. Dataset awal 460.287 baris; setelah menghapus data kosong menjadi 460.256; setelah deduplikasi menjadi 271.001; dataset akhir pemodelan 1.000 ulasan.

## Pelabelan
Rating 1–2 = Negatif, rating 3 = Netral, rating 4–5 = Positif. Ini adalah label berbasis rating dan bukan anotasi manual semantik.

## Preprocessing
Case folding, cleaning URL/HTML/mention/tanda baca/angka, tokenisasi, stopword removal dan stemming bahasa Inggris.

## Pemodelan
TF-IDF dan LinearSVC. Pembagian 80% training dan 20% testing. Optimasi GridSearchCV dengan 5-fold cross-validation, scoring F1 Macro.

## Hasil tercatat
Accuracy 48,50%; Macro F1 0,4825; 97 prediksi benar dari 200 data uji. Hasil ini menunjukkan performa yang masih terbatas.

## Catatan reproduksibilitas
Sebelum publikasi final, jalankan ulang notebook dari awal sampai akhir dan pastikan semua tabel, file hasil, parameter, dan metrik berasal dari satu eksperimen final yang sama. Pastikan urutan preprocessing dan split mencegah data leakage.
