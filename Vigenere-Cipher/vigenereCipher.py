'''
Nama Program : vigenereCipher.py
Nama         : Aulia Fadhila Mumtaza
NPM          : 140810240005
Tanggal Buat : 21 September 2026
Deskripsi    : Mengenkripsi dan Dekripsi menggunakan Vigenere Cipher
'''

def generate_key(string, key):
    key = list(key)
    if len(string) == len(key):
        return "".join(key)
    elif len(string) < len(key):
        return "".join(key[:len(string)])
    else:
        for i in range(len(string) - len(key)):
            key.append(key[i % len(key)])
    return "".join(key)

def encrypt_vigenere(string, key):
    cipher_text = []
    key = generate_key(string, key)
    for i in range(len(string)):
        if string[i].isalpha():
            # E(x) = (x + K) mod 26
            x = (ord(string[i].upper()) + ord(key[i].upper()) - 130) % 26
            x += ord('A')
            cipher_text.append(chr(x))
        else:
            cipher_text.append(string[i])
    return "".join(cipher_text)

def decrypt_vigenere(cipher_text, key):
    orig_text = []
    key = generate_key(cipher_text, key)
    for i in range(len(cipher_text)):
        if cipher_text[i].isalpha():
            # D(x) = (x - K) mod 26
            x = (ord(cipher_text[i].upper()) - ord(key[i].upper()) + 26) % 26
            x += ord('A')
            orig_text.append(chr(x))
        else:
            orig_text.append(cipher_text[i])
    return "".join(orig_text)

if __name__ == "__main__":
    print("=== PROGRAM VIGENERE CIPHER ===")
    
    plaintext = input("Masukkan Plaintext  : ").replace(" ", "").upper()
    keyword = input("Masukkan Key        : ").replace(" ", "").upper()
    
    ciphertext = encrypt_vigenere(plaintext, keyword)
    decrypted_text = decrypt_vigenere(ciphertext, keyword)
    
    print("\n--- HASIL ---")
    print(f"Plaintext Awal  : {plaintext}")
    print(f"Key yang dipakai: {generate_key(plaintext, keyword)}")
    print(f"Ciphertext      : {ciphertext}")
    print(f"Hasil Dekripsi  : {decrypted_text}")