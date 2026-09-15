'''
Nama Program : hillcipher.py
Nama         : Aulia Fadhila Mumtaza
NPM          : 140810240005
Tanggal Buat : 14 September 2025
Deskripsi    : Implementasi Hill Cipher dengan Python
'''

import numpy as np

# Konversi karakter ke angka (A=0, B=1, ..., Z=25)
def char_to_num(c):
    return ord(c.upper()) - ord('A')

def num_to_char(n):
    return chr((n % 26) + ord('A'))

def text_to_matrix(text, block_size):
    clean_text = ''.join([c.upper() for c in text if c.isalpha()])
    while len(clean_text) % block_size != 0:
        clean_text += 'X'
    
    matrix = []
    for i in range(0, len(clean_text), block_size):
        block = [char_to_num(c) for c in clean_text[i:i+block_size]]
        matrix.append(block)
    return np.array(matrix).T, clean_text

def mod_inverse(a, m=26):
    a = a % m
    for x in range(1, m):
        if (a * x) % m == 1:
            return x
    return None

def matrix_mod_inv(matrix, m=26):
    det = int(np.round(np.linalg.det(matrix))) % m
    det_inv = mod_inverse(det, m)
    
    if det_inv is None:
        return None, "Determinan tidak memiliki invers modulo 26 (TIDAK KOPRIMA dengan 26)."
    
    if matrix.shape == (2, 2):
        adj = np.array([
            [matrix[1, 1], -matrix[0, 1]],
            [-matrix[1, 0], matrix[0, 0]]
        ])
    else:
        return None, "Program ini saat ini khusus mendukung matriks 2x2."
    
    inv_matrix = (det_inv * adj) % m
    return inv_matrix.astype(int), None


def encrypt():
    print("\n--- ENKRIPSI HILL CIPHER ---")
    plaintext = input("Masukkan Plaintext: ")
    print("Masukkan Matriks Kunci 2x2 (pisahkan angka dengan spasi):")
    try:
        r1 = list(map(int, input("Baris 1 (k11 k12): ").split()))
        r2 = list(map(int, input("Baris 2 (k21 k22): ").split()))
        K = np.array([r1, r2])
    except Exception:
        print("❌ Error: Input matriks harus berupa angka!")
        return

    det = int(np.round(np.linalg.det(K))) % 26
    if mod_inverse(det, 26) is None:
        print(f"❌ Error: Matriks Kunci INVALID! Determinan (det = {det}) tidak koprima dengan 26.")
        return

    P_matrix, clean_text = text_to_matrix(plaintext, 2)
    C_matrix = (np.dot(K, P_matrix)) % 26
    
    ciphertext = ""
    for col in range(C_matrix.shape[1]):
        for row in range(C_matrix.shape[0]):
            ciphertext += num_to_char(C_matrix[row, col])
            
    print(f"Teks Bersih (Padded) : {clean_text}")
    print(f"Ciphertext           : {ciphertext}")


def decrypt():
    print("\n--- DEKRIPSI HILL CIPHER ---")
    ciphertext = input("Masukkan Ciphertext: ")
    print("Masukkan Matriks Kunci 2x2 (pisahkan angka dengan spasi):")
    try:
        r1 = list(map(int, input("Baris 1 (k11 k12): ").split()))
        r2 = list(map(int, input("Baris 2 (k21 k22): ").split()))
        K = np.array([r1, r2])
    except Exception:
        print("❌ Error: Input matriks harus berupa angka!")
        return

    K_inv, err = matrix_mod_inv(K, 26)
    if K_inv is None:
        print(f"❌ Error: {err}")
        return

    C_matrix, clean_text = text_to_matrix(ciphertext, 2)
    P_matrix = (np.dot(K_inv, C_matrix)) % 26
    
    plaintext = ""
    for col in range(P_matrix.shape[1]):
        for row in range(P_matrix.shape[0]):
            plaintext += num_to_char(P_matrix[row, col])
            
    print(f"Plaintext Hasil Dekripsi: {plaintext}")

# (K = C * P^-1 mod 26)
def find_key():
    print("\n--- CARI KUNCI HILL CIPHER ---")
    print("Dibutuhkan 4 huruf (2 pasang blok) Plaintext dan Ciphertext.")
    p_text = input("Masukkan Plaintext (min 4 huruf, contoh: FRID): ")
    c_text = input("Masukkan Ciphertext (min 4 huruf, contoh: PQCF): ")
    
    P_mat, _ = text_to_matrix(p_text[:4], 2)
    C_mat, _ = text_to_matrix(c_text[:4], 2)
    
    # P_mat dan C_mat berbentuk 2x2
    P_inv, err = matrix_mod_inv(P_mat, 26)
    if P_inv is None:
        print(f"❌ Error: Matriks Plaintext tidak dapat di-inverskan! ({err})")
        return
        
    K = (np.dot(C_mat, P_inv)) % 26
    print("\nMatriks Kunci K yang Ditemukan:")
    print(K)

def main():
    while True:
        print("\n==========================================")
        print("       PROGRAM HILL CIPHER (2x2)          ")
        print("==========================================")
        print("1. Enkripsi Teks")
        print("2. Dekripsi Teks")
        print("3. Cari Kunci (Known Plaintext Attack)")
        print("4. Keluar")
        print("==========================================")
        
        pilihan = input("Pilih menu (1-4): ").strip()
        
        if pilihan == '1':
            encrypt()
        elif pilihan == '2':
            decrypt()
        elif pilihan == '3':
            find_key()
        elif pilihan == '4':
            print("\nTerima kasih! Program selesai.")
            break
        else:
            print("❌ Pilihan tidak valid! Silakan masukkan angka 1 - 4.")

if __name__ == "__main__":
    main()