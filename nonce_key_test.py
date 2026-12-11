import os
from pathlib import Path
from nonce_guard import NonceGuard

# Database khusus pengujian
test_db = Path("nonce_key_test.json")
test_db.write_text("{}", encoding="utf-8")

# Dua key berbeda
key_a = b"A" * 32
key_b = b"B" * 32

# Nonce yang sama
nonce = b"123456789012"

message = b"Testing different keys"

guard = NonceGuard(database=test_db)

print("=== DIFFERENT KEY EXPERIMENT ===")

# Pengujian dengan key pertama
try:
    guard.encrypt(key_a, nonce, message)
    print("Key A: BERHASIL")
except Exception as error:
    print("Key A: DITOLAK", error)

# Pengujian dengan key kedua dan nonce yang sama
try:
    guard.encrypt(key_b, nonce, message)
    print("Key B: BERHASIL")
except Exception as error:
    print("Key B: DITOLAK", error)

# Membersihkan database pengujian
if test_db.exists():
    test_db.unlink()

print("Eksperimen selesai.")