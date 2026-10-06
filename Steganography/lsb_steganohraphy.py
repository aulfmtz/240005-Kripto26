'''
Nama Program : lsb_steganohraphy.py
Nama         : Aulia Fadhila Mumtaza
NPM          : 140810240005
Tanggal Buat : 6 Oktober 2026
Deskripsi    : Program untuk menyembunyikan pesan rahasia ke dalam gambar menggunakan 
                metode LSB (Least Significant Bit) dan juga dapat mengekstrak pesan 
                rahasia dari gambar yang telah disisipkan pesan.
'''
from PIL import Image

def get_binary(data):
    if isinstance(data, str):
        return ''.join([format(ord(i), "08b") for i in data])
    elif isinstance(data, bytes) or isinstance(data, bytearray):
        return [format(i, "08b") for i in data]
    elif isinstance(data, int):
        return format(data, "08b")
    else:
        raise TypeError("Tipe data tidak didukung.")

def encode_image(image_path, secret_message, output_path):
    image = Image.open(image_path)
    secret_message += "#####"
    binary_secret_msg = get_binary(secret_message)
    data_len = len(binary_secret_msg)
    
    pixels = image.load()
    width, height = image.size
    data_index = 0

    print(f"Panjang pesan biner yang akan disisipkan: {data_len} bits")

    for y in range(height):
        for x in range(width):
            pixel = list(pixels[x, y])
            
            for i in range(3): 
                if data_index < data_len:
                    pixel[i] = int(bin(pixel[i])[2:-1] + binary_secret_msg[data_index], 2)
                    data_index += 1
            
            pixels[x, y] = tuple(pixel)
            
            if data_index >= data_len:
                break
        if data_index >= data_len:
            break

    image.save(output_path)
    print(f"Pesan berhasil disembunyikan. Gambar disimpan di: {output_path}")

def decode_image(image_path):
    image = Image.open(image_path)
    pixels = image.load()
    width, height = image.size
    
    binary_data = ""
    
    for y in range(height):
        for x in range(width):
            pixel = list(pixels[x, y])
            for i in range(3):
                binary_data += bin(pixel[i])[-1]

    # Mengelompokkan setiap 8 bit menjadi 1 karakter
    all_bytes = [binary_data[i: i+8] for i in range(0, len(binary_data), 8)]
    
    decoded_msg = ""
    for byte in all_bytes:
        decoded_msg += chr(int(byte, 2))
        if decoded_msg[-5:] == "#####":
            break

    return decoded_msg[:-5]

if __name__ == "__main__":
    print("=== Program Steganografi LSB ===")
    pilihan = input("Pilih mode\n1: Encode\n2: Decode:\n""Masukkan pilihan (1/2): ")
    
    if pilihan == '1':
        img_input = input("Masukkan nama file gambar (contoh: cover.png): ")
        pesan = input("Masukkan pesan rahasia: ")
        img_output = input("Masukkan nama file output (contoh: stego.png): ")
        encode_image(img_input, pesan, img_output)
    elif pilihan == '2':
        img_stego = input("Masukkan nama file gambar stego (contoh: stego.png): ")
        pesan_ditemukan = decode_image(img_stego)
        print(f"Pesan rahasia yang ditemukan: {pesan_ditemukan}")
    else:
        print("Pilihan tidak valid.")