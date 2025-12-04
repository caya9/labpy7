# LAPORAN PRAKTIKUM 8 - OOP
Nama         : Chaya Aulia

Nim          : 312510197

Kelas        : TI.25.A2

Mata Kuliah  : Pengantar Pemrograman

## Tujuan Praktikum 
- Mengimplementasikan konsep Object-Oriented Programming (OOP) dalam Python.

- Membuat class dengan beberapa method (tambah, tampilkan, hapus, ubah).

- Menerapkan penyimpanan data sederhana menggunakan struktur dictionary.

- Menganalisis cara kerja program berbasis class.

- Melatih penggunaan logika pemrograman dan manajemen data.

## Dasar Teori
### Class dan Object
Class adalah blueprint yang berisi atribut dan method untuk membuat sebuah object.
Object adalah instance dari class yang memiliki data dan fungsi.
### Method
Method adalah fungsi yang berada di dalam class dan digunakan untuk mengakses atau memanipulasi data.
### Dictionary
Dictionary adalah struktur data Python yang menyimpan pasangan key–value.
Contoh :
``` python
data = {"Andi": 90, "Budi": 85}
```
## Konsep CRUD
Program ini menerapkan operasi CRUD:

- Create → tambah()

- Read → tampilkan()

- Update → ubah()

- Delete → hapus()

## Flowchart Program
``` python
           +-------------------+
           |     Mulai         |
           +---------+---------+
                     |
             +-------v--------+
             |   Tampilkan    |
             |     Menu       |
             +-------+--------+
                     |
        +------------+-----------+
        |        |       |       |
     Tambah    Tampil   Hapus   Ubah
        |        |       |       |
  +-----v--+ +---v---+ +-v---+ +-v----+
  | Input  | |Tampil | |Input| |Input |
  | data   | |Data   | |Nama | |Nama  |
  +-----+--+ +---+---+ +--+--+ +--+---+
        |        |        |       |
        +--------+--------+-------+
                     |
               +-----v-----+
               |   Keluar  |
               +-----------+
```
## Class Diagram (UML)
``` python
+--------------------------+
|      DataMahasiswa       |
+--------------------------+
| - data : dict            |
+--------------------------+
| + tambah(nama, nilai)    |
| + tampilkan()            |
| + hapus(nama)            |
| + ubah(nama, nilai_baru) |
+--------------------------+
```
## Kesimpulan

- Penggunaan class dalam Python mempermudah pengelolaan data mahasiswa menggunakan konsep OOP.

- Struktur dictionary sangat efektif sebagai tempat penyimpanan data sederhana.

- Program dapat menjalankan operasi CRUD (Create, Read, Update, Delete) dengan baik.

- Praktikum ini membantu memahami implementasi method dan class dalam program nyata.
- 
