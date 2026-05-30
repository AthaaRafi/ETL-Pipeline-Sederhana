# ETL Pipeline Sederhana

Sebuah ETL (Extract, Transform, Load) pipeline sederhana yang mengekstrak data produk fashion dari website, melakukan transformasi data, dan menyimpannya ke dalam file CSV.

## Fitur

- **Extract**: Mengambil data produk dari https://fashion-studio.dicoding.dev menggunakan web scraping
- **Transform**: Membersihkan dan mengubah format data (harga, rating, dll) sesuai kebutuhan
- **Load**: Menyimpan data yang sudah ditransformasi ke dalam file CSV dengan penanganan duplikat dan null values

## Requirements

- Python 3.7+
- Library yang dibutuhkan:
  - `requests` - untuk HTTP requests
  - `beautifulsoup4` - untuk web scraping
  - `pandas` - untuk data manipulation

## Instalasi

1. Clone atau download repository ini

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Cara Menjalankan

### Menjalankan ETL Pipeline
Untuk menjalankan keseluruhan proses ETL:
```bash
python main.py
```

Pipeline akan melakukan:
1. **Extract** - Mengambil data dari 50 halaman website
2. **Transform** - Membersihkan dan mengubah format data
3. **Load** - Menyimpan hasil ke file `products.csv`

### Menjalankan Unit Tests
Untuk menjalankan semua unit test:
```bash
python -m pytest tests
```

### Menjalankan Test Coverage
Untuk melihat test coverage dari kode yang ditulis:
```bash
coverage run -m pytest tests
coverage report
```

## Struktur Folder

```
.
├── main.py                 # File utama untuk menjalankan ETL pipeline
├── products.csv            # Output file hasil ETL
├── requirements.txt        # List dependencies
├── README.md              # File dokumentasi ini
├── submission.txt         # Informasi submission
├── utils/                 # Folder utilitas
│   ├── extract.py         # Module untuk ekstraksi data
│   ├── transform.py       # Module untuk transformasi data
│   └── load.py            # Module untuk loading data
└── tests/                 # Folder unit tests
    ├── test_extract.py    # Tests untuk extract module
    ├── test_transform.py  # Tests untuk transform module
    └── test_load.py       # Tests untuk load module
```

## Deskripsi Module

### extract.py
- `ambil_content()` - Mengambil HTML content dari setiap halaman website
- `extract_product()` - Mengekstrak informasi produk dari HTML

### transform.py
- `transform_harga()` - Mengubah format harga dan konversi ke Rupiah
- `transform_rating()` - Mengubah format rating

### load.py
- `load_data()` - Membersihkan data (duplikat, null values) dan menyimpan ke CSV

## Output

Hasil ETL pipeline akan tersimpan dalam file `products.csv` yang berisi:
- Nama produk
- Harga (dalam Rupiah)
- Rating
- Dan informasi produk lainnya

## Lisensi

Proyek ini dibuat sebagai tugas pelatihan DBS X Dicoding
