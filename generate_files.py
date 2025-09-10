import os

# Ukuran file yang akan dibuat dalam byte
# 1 KB = 1024 byte
# 1 MB = 1024 * 1024 byte
FILE_SIZES = {
    "10kb": 10 * 1024,
    "100kb": 100 * 1024,
    "1mb": 1024 * 1024,
    "5mb": 5 * 1024 * 1024,
    "10mb": 10 * 1024 * 1024,
}

# Direktori tempat file HTML akan disimpan
HTML_DIR = "html_files"

def create_html_file(filename, size):
    """
    Membuat file HTML dengan ukuran tertentu.
    Konten file akan dipenuhi dengan karakter spasi non-breaking (&nbsp;)
    untuk mencapai ukuran yang diinginkan.
    """
    # Bagian template awal yang statis
    html_start = f"""
    <!doctype html>
    <html lang="id">
    <head>
        <meta charset="UTF-8">
        <title>Halaman {filename.upper()}</title>
        <script src="https://cdn.tailwindcss.com"></script>
        <link rel="preconnect" href="https://fonts.googleapis.com">
        <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
        <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;700&display=swap" rel="stylesheet">
        <style>
            body {{
                font-family: 'Inter', sans-serif;
            }}
        </style>
    </head>
    <body class="bg-gray-100 text-gray-800 flex items-center justify-center min-h-screen">
        <div class="bg-white p-8 rounded-2xl shadow-lg w-full max-w-lg text-center">
            <h1 class="text-3xl font-bold mb-4">Ini adalah Halaman {filename.upper()}</h1>
            <p class="text-sm text-gray-600 mb-6">Ukuran file ini adalah sekitar {filename.upper()}.</p>
            <p class="text-xs text-gray-400">Konten di bawah ini adalah spasi non-breaking (&amp;nbsp;) untuk memenuhi ukuran file.</p>
            <div class="mt-4 p-4 bg-gray-50 border border-gray-200 rounded-lg max-h-60 overflow-y-auto">
    """
    
    # Bagian template akhir yang statis
    html_end = """
            </div>
            <a href="/" class="mt-6 inline-block px-4 py-2 rounded-lg bg-blue-500 text-white hover:bg-blue-600 transition-colors duration-200">Kembali ke Halaman Utama</a>
        </div>
    </body>
    </html>
    """

    # Hitung sisa ruang yang diperlukan untuk padding
    # Kurangi ukuran total yang diinginkan dengan panjang HTML statis
    total_static_html = len(html_start.encode('utf-8')) + len(html_end.encode('utf-8'))
    remaining_bytes = size - total_static_html
    
    # Isi dengan spasi non-breaking (&nbsp;) untuk mengisi sisa ruang
    # Setiap &nbsp; adalah 6 bytes saat dienkode
    padding_content = ""
    if remaining_bytes > 0:
        padding_content = "&nbsp;" * int(remaining_bytes / 6)
    
    # Gabungkan semua bagian menjadi konten HTML final
    final_content = html_start + padding_content + html_end

    # Menulis file ke disk
    with open(os.path.join(HTML_DIR, f"{filename}.html"), "w", encoding="utf-8") as f:
        f.write(final_content)

def main():
    """Fungsi utama untuk menjalankan proses pembuatan file."""
    # Membuat direktori jika belum ada
    if not os.path.exists(HTML_DIR):
        os.makedirs(HTML_DIR)
        print(f"Direktori '{HTML_DIR}' telah dibuat.")

    # Membuat file-file HTML
    for filename, size in FILE_SIZES.items():
        create_html_file(filename, size)
        print(f"File '{filename}.html' dengan ukuran sekitar {round(size / 1024, 2)} KB telah dibuat.")

if __name__ == "__main__":
    main()
