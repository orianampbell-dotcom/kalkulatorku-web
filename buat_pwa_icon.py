from PIL import Image
from pathlib import Path

base = Path(__file__).resolve().parent

gambar = Image.open(base / "static" / "naga.png").convert("RGB")

# Crop jadi kotak supaya cocok untuk icon aplikasi
ukuran = min(gambar.width, gambar.height)

kiri = (gambar.width - ukuran) // 2
atas = (gambar.height - ukuran) // 2

gambar = gambar.crop((
    kiri,
    atas,
    kiri + ukuran,
    atas + ukuran
))

icon192 = gambar.resize((192, 192))
icon512 = gambar.resize((512, 512))

icon192.save(base / "static" / "icon-192.png")
icon512.save(base / "static" / "icon-512.png")

print("BERHASIL! Icon PWA sudah dibuat.")