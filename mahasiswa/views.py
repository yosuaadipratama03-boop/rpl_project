from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
@login_required(login_url='/accounts/login/')

def logout_view(request):
    logout(request)
    return render(request, 'mahasiswa/logout.html')


def index(request):
    context = {
        'judul': 'Halo Mahasiswa',
        'deskripsi': 'Contoh halaman index menggunakan Django templates dan static files.'
    }
    return render(request, 'mahasiswa/index.html', context)


from .models import Mahasiswa

def daftar_mahasiswa(request):
    mahasiswas = Mahasiswa.objects.all()
    return render(request, 'mahasiswa/daftar.html', {'mahasiswas': mahasiswas})

def tambah_mahasiswa(request):
    if request.method == 'POST':
        nim = request.POST['nim']
        nama = request.POST['nama']
        programstudi = request.POST['programstudi']
        angkatan = request.POST['angkatan']
        Mahasiswa.objects.create(nim=nim, nama=nama, programstudi=programstudi, angkatan=angkatan)
        return redirect('daftar_mahasiswa')
    return render(request, 'mahasiswa/tambah.html')

def edit_mahasiswa(request, id):
    mhs = Mahasiswa.objects.get(id=id)
    if request.method == 'POST':
        mhs.nim = request.POST['nim']
        mhs.nama = request.POST['nama']
        mhs.programstudi = request.POST['programstudi']
        mhs.angkatan = request.POST['angkatan'] 
        mhs.save()
        return redirect('daftar_mahasiswa')
    return render(request, 'mahasiswa/edit.html', {'mhs': mhs})

def hapus_mahasiswa(request, id):
    mhs = Mahasiswa.objects.get(id=id)
    mhs.delete()
    return redirect('daftar_mahasiswa')

