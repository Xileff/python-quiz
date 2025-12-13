from db import get_db

questions = [
    ("Library Python dasar untuk membuat model AI adalah?",
     "Pandas", "Matplotlib", "Scikit-learn", "Flask", "C"),

    ("Apa itu dataset dalam machine learning?",
     "Kumpulan data untuk melatih model", "Hasil prediksi model", "Program Python", "Gambar berwarna", "A"),

    ("Fungsi fit() digunakan untuk…",
     "Menguji model", "Melatih model dengan data", "Menyimpan model", "Membersihkan data", "B"),

    ("NumPy terutama digunakan untuk…",
     "Mengolah teks", "Mengelola array dan angka", "Membuat API", "Mengedit foto", "B"),

    ("Mengapa data perlu dibersihkan sebelum training?",
     "Membuat file lebih kecil", "Agar model belajar lebih baik", "Untuk mempercepat download", "Agar warnanya lebih bagus", "B"),

    ("Library terkenal untuk visi komputer di Python adalah?",
     "OpenCV", "Pandas", "Flask", "BeautifulSoup", "A"),

    ("Computer vision digunakan untuk…",
     "Mengolah suara", "Mengenali atau menganalisis gambar", "Mengirim email otomatis", "Membuat animasi", "B"),

    ("Operasi blur pada gambar biasanya digunakan untuk…",
     "Membuat gambar lebih halus", "Menghapus gambar", "Menambah warna", "Mengubah ukuran teks", "A"),

    ("CNN cocok digunakan untuk…",
     "Teks bahasa Indonesia", "Audio musik", "Gambar dan video", "Data penjualan", "C"),

    ("Image augmentation berguna untuk…",
     "Menambah variasi gambar saat training", "Menghapus data", "Membuat model lebih kecil", "Mempercepat komputer", "A"),

    ("Library populer untuk NLP adalah?",
     "OpenCV", "spaCy", "Pandas", "Flask", "B"),

    ("Tokenisasi berarti…",
     "Mengubah teks menjadi potongan-potongan kata", "Menggabungkan kalimat", "Menyalin file", "Menghapus angka", "A"),

    ("Contoh model yang pakai arsitektur Transformer adalah…",
     "CNN", "RNN", "BERT", "K-Means", "C"),

    ("Stemming berguna untuk…",
     "Menjadikan kata ke bentuk dasar", "Menambah kata baru", "Menghapus model", "Menyortir angka", "A"),

    ("Word embedding digunakan untuk…",
     "Mengubah teks menjadi angka/vektor", "Mengompres gambar", "Mengedit teks", "Menyimpan file", "A"),

    ("Library yang sering digunakan untuk menyimpan model adalah?",
     "joblib", "Pillow", "CSV", "JSON", "A"),

    ("Inference model digunakan untuk…",
     "Melatih model baru", "Memberikan prediksi dari input baru", "Menghapus dataset", "Mengurutkan file", "B"),

    ("Format umum model TensorFlow adalah?",
     ".txt", ".mp3", ".h5", ".zip", "C"),

    ("API dalam aplikasi AI digunakan untuk…",
     "Menyambungkan model AI ke aplikasi", "Menjalankan game", "Mengubah warna gambar", "Menghapus folder", "A"),

    ("Flask dalam proyek AI biasanya untuk…",
     "Menyediakan server API untuk model AI", "Melatih model", "Mengedit foto", "Mengolah data excel", "A")
]

conn = get_db()
cursor = conn.cursor()

cursor.executemany("""
    INSERT INTO questions (question, option_a, option_b, option_c, option_d, correct_option)
    VALUES (?, ?, ?, ?, ?, ?)
""", questions)

conn.commit()
conn.close()

print("Questions successfully populated!")
