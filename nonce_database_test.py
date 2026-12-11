import os
from pathlib import Path
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from nonce_guard import NonceGuard

# Database khusus pengujian
test_db = Path("nonce_test_missing.json")

if test_db.exists():
    test_db.unlink()

# Membuat key, nonce, dan pesan
key = AESGCM.generate_key(bit_length=256)
nonce = os.urandom(12)
message = b"Mini Research FORESTY"

print("=== DATABASE LOSS EXPERIMENT ===")

# Membuat database awal untuk pengujian
test_db.write_text("{}", encoding="utf-8")

guard = NonceGuard(database=test_db)
try:
    guard.encrypt(key, nonce, message)
    print("Enkripsi pertama: BERHASIL")
except (ValueError, FileNotFoundError, RuntimeError) as error:
    print("Enkripsi pertama: DITOLAK", error)

# Simulasi database hilang
if test_db.exists():
    test_db.unlink()

print("Database dihapus:", not test_db.exists())

# Mencoba menggunakan nonce yang sama
guard_new = NonceGuard(database=test_db)

try:
    guard_new.encrypt(key, nonce, message)
    print("Enkripsi kedua: BERHASIL")

except (ValueError, FileNotFoundError, RuntimeError) as error:
    print("Enkripsi kedua: DITOLAK", error)

print("Eksperimen selesai.")