import hashlib

# Fungsi untuk membuat hash MD5
def buat_md5(data):
    return hashlib.md5(data.encode()).hexdigest()

# =========================
# INPUT DATA AWAL USER
# =========================
print("=== INPUT DATA USER AWAL ===")

nama = input("Masukkan Nama   : ")
email = input("Masukkan Email  : ")
no_hp = input("Masukkan No HP  : ")


# Menggabungkan semua data user
data_awal = nama + email + no_hp

# Membuat hash MD5 awal
hash_awal = buat_md5(data_awal)

# Menampilkan hash awal
print("\nHash MD5 Awal :")
print(hash_awal)

# =========================
# INPUT DATA BARU USER
# =========================
print("\n=== INPUT DATA USER BARU ===")

nama_baru = input("Masukkan Nama Baru   : ")
email_baru = input("Masukkan Email Baru  : ")
no_hp_baru = input("Masukkan No HP Baru  : ")

# Menggabungkan data baru
data_baru = nama_baru + email_baru + no_hp_baru

# Membuat hash MD5 baru
hash_baru = buat_md5(data_baru)

# Menampilkan hash baru
print("\nHash MD5 Baru :")
print(hash_baru)

# =========================
# PERBANDINGAN HASH
# =========================
print("\n=== HASIL PERBANDINGAN ===")

print("Hash Lama :", hash_awal)
print("Hash Baru :", hash_baru)

# Mengecek apakah data berubah
if hash_awal == hash_baru:
    print("\nStatus : Data TIDAK berubah")
else:
    print("\nStatus : Data TELAH berubah")