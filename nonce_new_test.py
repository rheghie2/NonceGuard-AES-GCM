from nonce_guard import NonceGuard

guard = NonceGuard()

# Key sama dengan pengujian pertama
key = b"0123456789abcdef0123456789abcdef"

# Nonce baru
nonce = b"987654321098"

message = b"Testing new nonce"

print("=== NEW NONCE EXPERIMENT ===")

try:
    result = guard.encrypt(key, nonce, message)

    print("Status: ENKRIPSI BERHASIL")
    print("Ciphertext:", result.hex())

except ValueError as error:
    print("Status: ENKRIPSI DITOLAK")
    print("Alasan:", error)