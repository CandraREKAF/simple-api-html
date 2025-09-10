import os
from flask import Flask, render_template_string

app = Flask(__name__)

# Direktori tempat file HTML disimpan
HTML_DIR = "html_files"

# Fungsi untuk membuat template halaman indeks
def create_index_page():
    links = ""
    sizes = ["10KB", "100KB", "1MB", "5MB", "10MB"]
    for size in sizes:
        file_path = size.replace('B', '').lower()
        links += f'<li class="mb-2"><a href="/{file_path}.html" class="text-blue-500 hover:underline">{size} Page ({file_path.upper()} File)</a></li>'

    html_template = f"""
    <!doctype html>
    <html lang="id">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Berbagai Ukuran Halaman Web</title>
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
        <div class="bg-white p-8 rounded-2xl shadow-lg w-full max-w-md text-center">
            <h1 class="text-3xl font-bold mb-4">Halaman Web Berbagai Ukuran</h1>
            <p class="text-sm text-gray-600 mb-6">Pilih salah satu tautan di bawah ini untuk melihat halaman web dengan ukuran file yang berbeda.</p>
            <ul class="list-none p-0 m-0 text-left">
                {links}
            </ul>
            <p class="mt-8 text-xs text-gray-400">Dibuat dengan Python Flask dan Docker.</p>
        </div>
    </body>
    </html>
    """
    return html_template

@app.route("/")
def index():
    return render_template_string(create_index_page())

# Fungsi untuk membaca dan menyajikan file HTML secara langsung
def serve_html_file(filename):
    file_path = os.path.join(HTML_DIR, filename)
    if not os.path.exists(file_path):
        return "File tidak ditemukan.", 404
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()
    return content

# Membuat rute eksplisit untuk setiap file
@app.route("/10kb.html")
def page_10kb():
    return serve_html_file("10kb.html")

@app.route("/100kb.html")
def page_100kb():
    return serve_html_file("100kb.html")

@app.route("/1mb.html")
def page_1mb():
    return serve_html_file("1mb.html")

@app.route("/5mb.html")
def page_5mb():
    return serve_html_file("5mb.html")

@app.route("/10mb.html")
def page_10mb():
    return serve_html_file("10mb.html")

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)
