from cryptography.hazmat.primitives.ciphers.aead import AESGCM
import os

# 1. Membuat key AES-256
key = AESGCM.generate_key(bit_length=256)
aesgcm = AESGCM(key)

# 2. Membuat satu nonce
nonce = os.urandom(12)

# 3. Dua pesan berbeda dengan panjang sama
plaintext_1 = b"ATTACK AT DAWN"
plaintext_2 = b"DEFEND AT DUSK"

# 4. Mengenkripsi kedua pesan dengan key dan nonce sama
result_1 = aesgcm.encrypt(nonce, plaintext_1, None)
result_2 = aesgcm.encrypt(nonce, plaintext_2, None)

# 5. Memisahkan ciphertext dan authentication tag
ciphertext_1 = result_1[:-16]
ciphertext_2 = result_2[:-16]

# 6. Fungsi XOR
def xor_bytes(data1, data2):
    return bytes(a ^ b for a, b in zip(data1, data2))

# 7. Membandingkan hasil XOR
ciphertext_xor = xor_bytes(ciphertext_1, ciphertext_2)
plaintext_xor = xor_bytes(plaintext_1, plaintext_2)

# 8. Menampilkan hasil
print("=== NONCE REUSE IMPACT EXPERIMENT ===")

print("\nNonce:", nonce.hex())

print("\nPlaintext 1:", plaintext_1)
print("Plaintext 2:", plaintext_2)

print("\nCiphertext 1:", ciphertext_1.hex())
print("Ciphertext 2:", ciphertext_2.hex())

print("\nXOR Ciphertext:", ciphertext_xor.hex())
print("XOR Plaintext :", plaintext_xor.hex())

print("\nHasil XOR sama:", ciphertext_xor == plaintext_xor)