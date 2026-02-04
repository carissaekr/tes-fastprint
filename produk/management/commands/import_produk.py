from django.core.management.base import BaseCommand
import requests, hashlib
from datetime import datetime
from produk.models import Produk, Kategori, Status

class Command(BaseCommand):
    help = "Import produk dari API Fastprint"

    def handle(self, *args, **kwargs):
        # Generate password
        today = datetime.now()
        pwd_raw = f"bisacoding-{today.day}-{today.month}-{str(today.year)[2:]}"
        pwd_md5 = hashlib.md5(pwd_raw.encode()).hexdigest()

        USERNAME = f"tesprogrammer{today.strftime('%d%m%y')}C09"
        PASSWORD = pwd_md5

        url = "https://recruitment.fastprint.co.id/tes/api_tes_programmer"

        res = requests.post(url, data={
            "username": USERNAME,
            "password": PASSWORD
        })

        json_data = res.json()
        print("RESPONSE:", json_data)  # debug

        # Kalau API pakai key data
        if isinstance(json_data, dict) and "data" in json_data:
            data = json_data["data"]
        else:
            data = json_data

        for p in data:
            kategori, _ = Kategori.objects.get_or_create(
                nama_kategori=p["kategori"]
            )
            status, _ = Status.objects.get_or_create(
                nama_status=p["status"]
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

        self.stdout.write(self.style.SUCCESS("IMPORT SELESAI!"))
