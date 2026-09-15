# 240005-Kripto26

# Hill Cipher (2x2 Matrix) Implementation

 Program mengimplementasikan algoritma **Hill Cipher** berbasis matriks ordo 2x2 dengan aritmatika modulo 26, yang mencakup fungsi Enkripsi, Dekripsi, dan Pencarian Kunci (*Known Plaintext Attack*).

---

## Alur Program (Program Flow)

Program berjalan secara interaktif menggunakan *looping* menu utama (`while True`) dan baru akan berhenti jika pengguna memilih opsi **4 (Keluar)**.

### 1. Enkripsi Teks (Menu 1)
* Pengguna memasukkan teks pesan (*plaintext*) dan 4 elemen matriks kunci 2x2 ($K$).
* Teks dibersihkan dari karakter non-alfabet dan dikonversi menjadi indeks angka ($A=0, B=1, \dots, Z=25$).
* Jika panjang teks ganjil, program secara otomatis menambahkan huruf padding `'X'` di akhir teks agar dapat dibentuk menjadi matriks kolom $2 \times 1$.
* Program memeriksa apakah matriks kunci valid dengan menghitung determinannya:
  $$\det(K) = (k_{11} \cdot k_{22} - k_{12} \cdot k_{21}) \bmod 26$$
  Matriks kunci valid jika $\det(K)$ memiliki invers modulo 26 (yaitu $\gcd(\det(K), 26) = 1$).
* Rumus enkripsi yang diterapkan per blok matriks teks $P$:
  $$C = (K \cdot P) \bmod 26$$
* Hasil matriks angka dikonversi kembali ke bentuk huruf menjadi *ciphertext*.

### 2. Dekripsi Teks (Menu 2)
* Pengguna memasukkan pesan rahasia (*ciphertext*) dan matriks kunci 2x2 ($K$).
* Program menghitung invers matriks kunci modulo 26 ($K^{-1}$):
  $$K^{-1} = (\det(K)^{-1} \cdot \text{adj}(K)) \bmod 26$$
  di mana $\text{adj}(K) = \begin{pmatrix} k_{22} & -k_{12} \\ -k_{21} & k_{11} \end{pmatrix}$.
* Rumus dekripsi yang diterapkan per blok matriks ciphertext $C$:
  $$P = (K^{-1} \cdot C) \bmod 26$$
* Hasil dikonversi kembali ke bentuk huruf pesan asli (*plaintext*).

### 3. Cari Kunci / Known Plaintext Attack (Menu 3)
* Pengguna memasukkan minimal 4 huruf pertama *plaintext* ($P$) dan 4 huruf *ciphertext* ($C$) yang bersesuaian.
* Program menyusun matriks $P$ dan $C$ berukuran $2 \times 2$.
* Program menghitung invers modulo dari matriks plaintext ($P^{-1}$). Jika determinan $P$ tidak koprima dengan 26, program menampilkan pesan error.
* Kunci $K$ ditemukan menggunakan persamaan:
  $$K = (C \cdot P^{-1}) \bmod 26$$

---

## Persyaratan Sistem & Dependensi

* **Python** 3.x
* **NumPy** (`pip install numpy`)

### Cara Menjalankan Program:
```bash
python hillcipher.py
```

Lokasi file program: `Hill-Cipher/hillcipher.py`

## Screenshoot Hasil Running Program
Test 1 ![Test 1](Test1.png)
Test 2 ![Test 2](Test2.png)
Test 3 ![Test 3](Test3.png)