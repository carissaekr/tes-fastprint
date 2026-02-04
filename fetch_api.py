import os
import django
import requests
import hashlib
from datetime import datetime
import pytz
import json

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

from produk.models import Produk, Kategori, SubKategori, Status

tz = pytz.timezone('Asia/Jakarta')
today = datetime.now(tz)

day = today.strftime("%d")
month = today.strftime("%m")
year = today.strftime("%y")

pwd_raw = f"bisacoding-{day}-{month}-{year}"
pwd_md5 = hashlib.md5(pwd_raw.encode()).hexdigest()

USERNAME = f"tesprogrammer{day}{month}{year}C0"
PASSWORD = pwd_md5

print("=" * 50)
print("Timezone:", tz)
print("Date (WIB):", today.strftime('%d-%m-%Y %H:%M:%S'))
print("Raw Password:", pwd_raw)
print("MD5 Password:", PASSWORD)
print("Username:", USERNAME)
print("=" * 50)

url = "https://recruitment.fastprint.co.id/tes/api_tes_programmer"

payload = {
    "username": USERNAME,
    "password": PASSWORD
}

try:
    res = requests.post(url, data=payload)
    print("Status Code:", res.status_code)
    
    if res.status_code != 200:
        print("Response:", res.text)
        print("\nKredensial tidak sesuai!")
        exit()
    
    data = res.json()["data"]
    print("Total data:", len(data))
    
    inserted = 0
    for idx, p in enumerate(data, 1):
        try:
            if isinstance(p, str):
                p = json.loads(p)
            
            print("Processing:", p.get('nama_produk', 'Unknown'))
            
            kategori, _ = Kategori.objects.get_or_create(
                nama_kategori=p["kategori"],
                defaults={"nama_kategori": p["kategori"]}
            )
            
            
            status, _ = Status.objects.get_or_create(
                nama_status=p["status"],
                defaults={"nama_status": p["status"]}
            )
            
            Produk.objects.update_or_create(
                id_produk=p["id_produk"],
                defaults={
                    "nama_produk": p["nama_produk"],
                    "harga": p["harga"],
                    "kategori": kategori,
                    "status": status
                }
            )
            inserted += 1
            
        except Exception as e:
            print("Error pada item", idx, ":", e)
    
    print("\nDATA BERHASIL MASUK DATABASE (", inserted, "/", len(data), "items)")

except Exception as e:
    print("Error:", e)