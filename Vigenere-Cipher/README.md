# Tugas 3 Kriptografi - Kode Vigenere Cipher
**Nama:** Aulia Fadhila Mumtaza
**NPM:** 140810240005

## Penjelasan Alur Program
Program ini bekerja dengan mengubah karakter menjadi nilai indeks angka (A=0, B=1, ... Z=25).

Program secara otomatis menangani pemprosesan input, penyesuaian panjang kunci (*key adjustment*), hingga proses transformasi numerik berbasis alfabet $0 - 25$ ($A=0, B=1, \dots, Z=25$).

### 1. Input Data Utama (`__main__`)
* Program dimulai dengan meminta dua input dari pengguna:
  * **Plaintext:** Teks asli yang ingin dienkripsi.
  * **Key (Keyword):** Kata atau frasa kunci.
* **Pra-pemrosesan Input:** Setiap input langsung dibersihkan dari spasi menggunakan `.replace(" ", "")` dan diubah menjadi huruf kapital menggunakan `.upper()`. Hal ini dilakukan agar seluruh karakter yang diproses homogen dan memenuhi standar kriptografi klasik berbasis alfabet 26 huruf.

### 2. Penyesuaian Panjang Kunci (`generate_key(string, key)`)
Fungsi ini bertugas memastikan panjang `key` selalu sama dengan panjang `string` (plaintext atau ciphertext) yang diproses:
* **Kondisi 1 (Panjang Sama):** Jika panjang `string` sama dengan `key`, kunci langsung dikembalikan tanpa perubahan.
* **Kondisi 2 (Key Lebih Panjang):** Jika `key` lebih panjang dari `string`, kunci dipotong (*truncate*) menggunakan *slicing* `key[:len(string)]`.
* **Kondisi 3 (Key Lebih Pendek):** Jika `key` lebih pendek dari `string`, karakter kunci diulang secara periodik (*looping modulo*) hingga jumlah karakternya tepat sama dengan panjang `string`.

### 3. Proses Enkripsi (`encrypt_vigenere(string, key)`)
1. Program memanggil `generate_key()` untuk mendapatkan kunci yang panjangnya sudah disesuaikan.
2. Program mengiterasi setiap karakter dalam `string`:
   * **Untuk Karakter Alfabet (`.isalpha()`):**
     * Mengambil nilai ASCII dari huruf plaintext (`ord(string[i].upper())`) dan huruf kunci (`ord(key[i].upper())`).
     * Karena nilai ASCII huruf 'A' adalah 65, penjumlahan dua huruf kapital menghasilkan offset ASCII sebesar $65 + 65 = 130$. 
     * Nilai dihitung menggunakan rumus enkripsi Vigenere:  
       $$x = (\text{ASCII(PT)} + \text{ASCII(Key)} - 130) \pmod{26}$$
     * Hasilnya dikembalikan ke karakter huruf kapital dengan menambahkan offset ASCII 'A' (65): `chr(x + 65)`.
   * **Untuk Karakter Non-Alfabet:** Karakter langsung dimasukkan ke hasil ciphertext tanpa diubah.
3. Fungsi mengembalikan string **Ciphertext** utuh.

### 4. Proses Dekripsi (`decrypt_vigenere(cipher_text, key)`)
1. Program memanggil `generate_key()` untuk mencocokkan panjang kunci dengan ciphertext.
2. Program mengiterasi setiap karakter dalam `cipher_text`:
   * **Untuk Karakter Alfabet (`.isalpha()`):**
     * Menghitung nilai huruf awal menggunakan rumus dekripsi Vigenere:  
       $x = (\text{ASCII(CT)} - \text{ASCII(Key)} + 26) \pmod{26}$  
       *(Penambahan $+26$ bertujuan mencegah hasil bernilai negatif sebelum dilakukan operasi modulo).*
     * Hasilnya diubah kembali menjadi karakter huruf kapital (`chr(x + 65)`).
   * **Untuk Karakter Non-Alfabet:** Karakter langsung dimasukkan ke hasil plaintext tanpa diubah.
3. Fungsi mengembalikan string **Hasil Dekripsi** (Plaintext asal).

### 5. Output Program
Program mencetak ringkasan hasil ke terminal berupa:
* **Plaintext Awal:** Teks asli setelah dibersihkan dari spasi.
* **Key yang dipakai:** Kunci setelah disesuaikan panjangnya dengan plaintext.
* **Ciphertext:** Hasil enkripsi.
* **Hasil Dekripsi:** Hasil pemulihan kembali ciphertext menjadi plaintext awal.

## Screenshoot hasil running program
![Screenshot hasil running program](./Screenshot%202026-09-21%20at%204.16.07 PM.png)
