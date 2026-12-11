import os
import json
import hashlib
from pathlib import Path
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

# Lokasi database
DATABASE = Path("nonce_database.json")


class NonceGuard:

    def __init__(self, database=DATABASE):
        self.database = Path(database)

    # Membaca database JSON
    def load_database(self):

        if not self.database.exists():
            raise FileNotFoundError(
                "DATABASE HILANG! Enkripsi ditolak."
            )

        try:
            with open(self.database, "r") as file:
                data = json.load(file)

            if not isinstance(data, dict):
                raise ValueError("Format database tidak valid!")

            for key_id, nonces in data.items():

                if not isinstance(key_id, str) or not isinstance(nonces, list):
                    raise ValueError("Struktur database tidak valid!")

                if not all(isinstance(n, str) for n in nonces):
                    raise ValueError("Format nonce tidak valid!")

                # Memeriksa format hexadecimal nonce
                for nonce_hex in nonces:
                    try:
                        decoded_nonce = bytes.fromhex(nonce_hex)
                    except ValueError:
                        raise ValueError("Nonce bukan hexadecimal!")

                    if len(decoded_nonce) != 12:
                        raise ValueError("Nonce harus berukuran 12 byte!")

                # Memeriksa nonce duplikat
                if len(nonces) != len(set(nonces)):
                    raise ValueError("Terdapat nonce duplikat!")

            return data

        except (json.JSONDecodeError, OSError) as error:
            raise RuntimeError(
                f"Database rusak atau tidak dapat dibaca: {error}"
            )

    # Menyimpan database JSON
    def save_database(self, data):

        temp_file = self.database.with_suffix(".tmp")

        with open(temp_file, "w") as file:
            json.dump(data, file, indent=4)

        os.replace(temp_file, self.database)

    # Melakukan enkripsi dengan pemeriksaan nonce
    def encrypt(self, key, nonce, plaintext):

        # Validasi panjang key AES
        if not isinstance(key, bytes) or len(key) not in (16, 24, 32):
            raise ValueError(
                "Key AES harus berukuran 16, 24, atau 32 byte!"
            )

        # Validasi nonce
        if not isinstance(nonce, bytes) or len(nonce) != 12:
            raise ValueError("Nonce harus berukuran 12 byte!")

        # Validasi plaintext
        if not isinstance(plaintext, bytes):
            raise ValueError("Plaintext harus berupa bytes!")

        # Membuat objek AES-GCM
        aesgcm = AESGCM(key)

        # Membuat identitas key tanpa menyimpan key asli
        key_id = hashlib.sha256(key).hexdigest()

        # Membaca database
        database = self.load_database()

        used_nonces = database.get(key_id, [])

        # Memeriksa apakah nonce sudah pernah digunakan
        if nonce.hex() in used_nonces:
            raise ValueError(
                "PERINGATAN: Nonce sudah pernah digunakan!"
            )

        # Mencatat nonce sebelum proses enkripsi
        used_nonces.append(nonce.hex())
        database[key_id] = used_nonces

        # Menyimpan database terlebih dahulu
        self.save_database(database)

        # Melakukan enkripsi AES-GCM
        ciphertext = aesgcm.encrypt(
            nonce,
            plaintext,
            None
        )

        return ciphertext


# ===================================
# DEMONSTRASI NONCEGUARD
# ===================================

if __name__ == "__main__":

    guard = NonceGuard()

    # Kunci dan nonce khusus untuk pengujian
    key = b"0123456789abcdef0123456789abcdef"

    # Menggunakan nonce acak untuk setiap percobaan baru
    nonce = os.urandom(12)

    message = b"Mini Research FORESTY"

    print("=== NONCEGUARD EXPERIMENT ===")

    try:
        result = guard.encrypt(key, nonce, message)

        print("Status     : ENKRIPSI BERHASIL")
        print("Nonce      :", nonce.hex())
        print("Ciphertext :", result.hex())

    except (ValueError, FileNotFoundError, RuntimeError) as error:

        print("Status     : ENKRIPSI DITOLAK")
        print("Alasan     :", error)