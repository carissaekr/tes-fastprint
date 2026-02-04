from django.shortcuts import render, redirect, get_object_or_404
from .models import Produk, Kategori, Status
from django import forms

# FORM VALIDASI
class ProdukForm(forms.ModelForm):
    class Meta:
        model = Produk
        fields = ['nama_produk', 'harga', 'kategori', 'status']

# LIST PRODUK BISA DIJUAL
def produk_list(request):
    produk = Produk.objects.filter(status__nama_status="bisa dijual")
    return render(request, 'produk_list.html', {'produk': produk})

# TAMBAH PRODUK
def produk_tambah(request):
    if request.method == "POST":
        form = ProdukForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('produk_list')
    else:
        form = ProdukForm()
    return render(request, 'produk_form.html', {'form': form})

# EDIT PRODUK
def produk_edit(request, id):
    produk = get_object_or_404(Produk, id_produk=id)
    if request.method == "POST":
        form = ProdukForm(request.POST, instance=produk)
        if form.is_valid():
            form.save()
            return redirect('produk_list')
    else:
        form = ProdukForm(instance=produk)
    return render(request, 'produk_form.html', {'form': form})

# HAPUS PRODUK
def produk_hapus(request, id):
    produk = get_object_or_404(Produk, id_produk=id)
    produk.delete()
    return redirect('produk_list')
