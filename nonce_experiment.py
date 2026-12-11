import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

# Membuat satu key untuk eksperimen
key = AESGCM.generate_key(bit_length=256)
aesgcm = AESGCM(key)

# Dua pesan berbeda
message_a = b"Halo Foresty"
message_b = b"Halo Telkom"

# =================================
# SKENARIO A: NONCE BERBEDA
# =================================

nonce_a = os.urandom(12)
nonce_b = os.urandom(12)

cipher_a = aesgcm.encrypt(nonce_a, message_a, None)
cipher_b = aesgcm.encrypt(nonce_b, message_b, None)

print("=== SKENARIO A: NONCE UNIK ===")
print("Nonce A:", nonce_a.hex())
print("Nonce B:", nonce_b.hex())
print("Nonce berbeda:", nonce_a != nonce_b)

# =================================
# SKENARIO B: NONCE SAMA
# =================================

reused_nonce = os.urandom(12)

nonce_c = reused_nonce
nonce_d = reused_nonce

cipher_c = aesgcm.encrypt(nonce_c, message_a, None)
cipher_d = aesgcm.encrypt(nonce_d, message_b, None)

print("\n=== SKENARIO B: NONCE REUSE ===")
print("Nonce C:", nonce_c.hex())
print("Nonce D:", nonce_d.hex())
print("Nonce sama:", nonce_c == nonce_d)

print("Ciphertext C:", cipher_c.hex())
print("Ciphertext D:", cipher_d.hex())

# Mengambil ciphertext tanpa authentication tag
ciphertext_c = cipher_c[:-16]
ciphertext_d = cipher_d[:-16]

# Menghitung XOR ciphertext
xor_ciphertext = bytes(
    a ^ b for a, b in zip(ciphertext_c, ciphertext_d)
)

# Menghitung XOR plaintext
xor_plaintext = bytes(
    a ^ b for a, b in zip(message_a, message_b)
)

print("XOR Ciphertext:", xor_ciphertext.hex())
print("XOR Plaintext :", xor_plaintext.hex())
print("Hasil XOR sama:", xor_ciphertext == xor_plaintext)

print("\nEksperimen selesai.")