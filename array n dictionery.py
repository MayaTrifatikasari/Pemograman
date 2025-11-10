#ARRAY 
#ARRAY adalah struktur data terstruktur yang menyimpan sekumpulan elemen dengan satu variabel tunggal.

mahasiswa_list = [ "Ana", "Yemima", "Indri", "Soleha" , "Marna"]
print("Daftar Nama Mahasiswa:", mahasiswa_list)

# Mengakses 
print("Mahasiswa pertama:", mahasiswa_list[0])

# Menambah 
mahasiswa_list.append("Dewi")
print("Setelah menambah Dewi:", mahasiswa_list)

# Menghapus 
mahasiswa_list.remove("Yemima")
print("Setelah menghapus Yemima:", mahasiswa_list)

# DICTIONARY 
# DICTIONARY adalah struktur data yang menyimpan koleksi pasangan
mahasiswa = {
    "nama": "Maya Trifatikasari",
    "nim": "D0425331",
    "jurusan": "Sistem Informasi",
    "kelas": "Sisfo A",
    "angkatan": 2025,
    "alamat": "Mamuju, Sulawesi Barat",

    "nilai": {
        "algoritma_pemrograman": 90,
        "struktur_data": 87,
        "basis_data": 96,
        "pemrograman_python": 98
    },

    "mata_kuliah_diambil": [
        "Algoritma Pemrograman",
        "Basis Data",
        "Pemrograman Python",
        "Kalkulus Informatika"
    ]
}

# Menampilkan data
print("\nData Mahasiswa:", mahasiswa)

# Mengakses data
print("Nama:", mahasiswa["nama"])
print("Kelas:", mahasiswa["kelas"])
print("Nilai Python:", mahasiswa["nilai"]["pemrograman_python"])

# Update nilai
mahasiswa["nilai"]["pemrograman_python"] = 98
print("Nilai Python Setelah Update:", mahasiswa["nilai"]["pemrograman_python"])

# Menambah data baru
mahasiswa["status"] = "Aktif"
print("Setelah menambah status:", mahasiswa)
