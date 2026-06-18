# Static Uneven Distribution Using Python Multiprocessing

## Deskripsi

Project ini merupakan implementasi konsep **Static Uneven Distribution** menggunakan bahasa pemrograman Python dan modul Multiprocessing.

Pada metode ini, beban kerja dibagi secara statis sejak awal dan tidak berubah selama proses eksekusi. Setiap worker menerima jumlah task yang berbeda sehingga distribusi kerja menjadi tidak merata.

## Tujuan

* Memahami konsep Static Uneven Distribution.
* Mengimplementasikan pemrosesan paralel menggunakan Python Multiprocessing.
* Mengamati pengaruh distribusi beban kerja yang tidak merata terhadap waktu eksekusi.

## Distribusi Task

| Worker   | Jumlah Task |
| -------- | ----------- |
| Worker 1 | 8           |
| Worker 2 | 6           |
| Worker 3 | 4           |
| Worker 4 | 2           |

Total task yang diproses adalah 20 task.

## Cara Menjalankan Program

Pastikan Python 3 telah terinstal.

Jalankan perintah berikut:

```bash
python static_distribution.py
```

## Penjelasan Program

Program membagi 20 task ke dalam 4 worker dengan distribusi yang tidak merata.

* Worker 1 memproses 8 task.
* Worker 2 memproses 6 task.
* Worker 3 memproses 4 task.
* Worker 4 memproses 2 task.

Setiap worker menjalankan task yang telah ditentukan sejak awal dan tidak dapat mengambil task dari worker lain.

## Hasil Eksekusi

Tambahkan screenshot hasil program pada folder `screenshots`.

![Output Program](screenshots/output.png)

## Hasil Pengamatan

Distribusi tugas dilakukan sebelum proses dimulai dan tidak berubah selama eksekusi. Worker dengan jumlah task paling banyak memiliki waktu penyelesaian paling lama sehingga menjadi faktor utama yang menentukan total execution time program.

## Kesimpulan

Implementasi Static Uneven Distribution berhasil dilakukan menggunakan Python Multiprocessing. Hasil menunjukkan bahwa pembagian beban kerja yang tidak merata dapat menyebabkan sebagian worker selesai lebih cepat, sementara worker dengan beban terbesar menjadi penentu waktu penyelesaian keseluruhan sistem.
