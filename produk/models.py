from django.db import models

class Kategori(models.Model):
    nama_kategori = models.CharField(max_length=100, unique=True)
    
    class Meta:
        db_table = 'kategori'
    
    def __str__(self):
        return self.nama_kategori

class SubKategori(models.Model):
    nama_subkategori = models.CharField(max_length=100)
    kategori = models.ForeignKey(Kategori, on_delete=models.CASCADE, related_name='sub_kategoris')
    
    class Meta:
        db_table = 'sub_kategori'
        unique_together = ['nama_subkategori', 'kategori']
    
    def __str__(self):
        return self.nama_subkategori

class Status(models.Model):
    nama_status = models.CharField(max_length=50, unique=True)
    
    class Meta:
        db_table = 'status'
    
    def __str__(self):
        return self.nama_status

class Produk(models.Model):
    id_produk = models.CharField(max_length=50, unique=True, primary_key=True)
    nama_produk = models.CharField(max_length=255, blank=False)
    harga = models.DecimalField(max_digits=10, decimal_places=2)
    kategori = models.ForeignKey(Kategori, on_delete=models.CASCADE)
    sub_kategori = models.ForeignKey(SubKategori, on_delete=models.CASCADE, null=True, blank=True)  # Tambah null=True
    status = models.ForeignKey(Status, on_delete=models.CASCADE)
    
    class Meta:
        db_table = 'produk'
    
    def __str__(self):
        return self.nama_produk