
from models.paket import Paket
from structures.binary_search_tree import BinarySearchTree


bst = BinarySearchTree()

# Membuat data paket.
daftar_paket = [
    Paket("PKT050", "Buku", 1, "Pekanbaru"),
    Paket("PKT030", "Sepatu", 2, "Dumai"),
    Paket("PKT070", "Laptop", 3, "Padang"),
    Paket("PKT020", "Mouse", 1, "Medan"),
    Paket("PKT040", "Keyboard", 2, "Jakarta"),
    Paket("PKT060", "Monitor", 4, "Bandung"),
    Paket("PKT080", "Kamera", 2, "Surabaya"),
    Paket("PKT065", "Headset", 1, "Malang"),
]

for paket in daftar_paket:
    bst.insert(paket)

print("=== PENGUJIAN SEARCH ===")

hasil = bst.search("pkt050")

if hasil is not None:
    print("Paket ditemukan:", hasil.id_paket)
else:
    print("Paket tidak ditemukan.")

print("Paket tidak tersedia:", bst.search("PKT999"))

print("\n=== PENGUJIAN DELETE ===")

# Kasus 1: menghapus leaf.
print("Hapus PKT020:", bst.delete("PKT020"))

# Kasus 2: menghapus node dengan satu anak.
print("Hapus PKT030:", bst.delete("PKT030"))

# Kasus 3: menghapus root dengan dua anak.
print("Hapus PKT050:", bst.delete("PKT050"))

print("\n=== HASIL AKHIR ===")
print("Jumlah node:", len(bst))
print("Root baru:", bst.root.key)
print("Pencarian PKT050:", bst.search("PKT050"))
print("Pencarian PKT060:", bst.search("PKT060").id_paket)
print("Pencarian PKT065:", bst.search("PKT065").id_paket)
