import os
from pathlib import Path
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from nonce_guard import NonceGuard

# Membuat database rusak
test_db = Path("nonce_corrupt_test.json")
test_db.write_text("{ database rusak", encoding="utf-8")

# Membuat key, nonce, dan pesan
key = AESGCM.generate_key(bit_length=256)
nonce = os.urandom(12)
message = b"Mini Research FORESTY"

guard = NonceGuard(database=test_db)

print("=== DATABASE CORRUPTION EXPERIMENT ===")

try:
    guard.encrypt(key, nonce, message)
    print("Enkripsi: BERHASIL")
except (ValueError, FileNotFoundError, RuntimeError) as error:
    print("Enkripsi: DITOLAK")
    print("Alasan:", error)

# Membersihkan file pengujian
if test_db.exists():
    test_db.unlink()

print("Eksperimen selesai.")