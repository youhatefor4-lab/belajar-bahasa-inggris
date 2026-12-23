# English for Intermediate

Aplikasi belajar grammar offline berbasis Python dan Kivy. Materi mencakup
Present Simple, Present Continuous, Present Perfect, dan Present Perfect
Continuous. Latihan berisi 10 soal isian; aplikasi menerima variasi jawaban
yang tercantum, menampilkan pembahasan, lalu menghitung skor.

## Build APK

Build APK dilakukan otomatis oleh GitHub Actions saat ada push ke `main`, atau
dapat dimulai dari **Actions → Build Android APK → Run workflow**.

Untuk mengambil APK, buka hasil workflow yang sukses, unduh artifact
`english-for-intermediate-apk`, lalu ekstrak berkas APK dari ZIP. Build ini
menghasilkan APK debug untuk ARM 64-bit dan ARM 32-bit; GitHub menyimpan
artifact selama 30 hari. Sebelum instalasi di ponsel, izinkan pemasangan dari
sumber tersebut saat diminta oleh Android.

Untuk build lokal pada Linux, gunakan Python 3.12, Java 17, Android SDK command
line tools, dan paket sistem yang diperlukan Buildozer. Setelah memasang
Buildozer 1.6.0 serta Cython 0.29.37, jalankan:

```sh
buildozer android debug
```

Konfigurasi menggunakan python-for-android `v2026.05.09`, Android target API
35, minimum API 24, dan NDK r28c. Kivy dipatok pada versi stabil 2.3.1.
`charset-normalizer` dipatok ke 3.3.2 agar p4a memakai wheel Python universal
yang dapat dipasang untuk Android.
`assets/app_icon.png` adalah ikon aplikasi.

## Menjalankan tes

```sh
python -m unittest discover -s tests
```
