from flask import Flask, render_template, jsonify, request
import os
import textwrap
# Pastikan kedua file ini ada di direktori yang sama
from genetic_output import run_genetic_algorithm, SOURCE_CODE_GENETIKA
from tsp_ga import run_tsp_ga, SOURCE_CODE_TSP 

# --- Setup Global ---
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
STATIC_FOLDER = os.path.join(BASE_DIR, 'static')
TEMPLATE_FOLDER = os.path.join(BASE_DIR, 'templates')

app = Flask(__name__, static_folder=STATIC_FOLDER, template_folder=TEMPLATE_FOLDER)

# --- Data Statis Tugas 1 ---
ALGORITMA_DATA = {
    "fuzzy": {
        "judul": "Algoritma Fuzzy Logic",
        "pengertian": "Logika Fuzzy memperluas logika klasik dengan derajat kebenaran antara 0 dan 1, sehingga cocok untuk memodelkan ketidakpastian atau data samar.",
        "kelebihan": ["Mampu menangani ketidakpastian dan ambiguitas data.", "Mudah diinterpretasikan dengan aturan IF-THEN.", "Tidak butuh model matematis yang rumit."],
        "kekurangan": ["Akurasi bergantung pada pakar untuk rule base.", "Membutuhkan banyak validasi dan verifikasi."]
    },
    "jst": {
        "judul": "Jaringan Syaraf Tiruan (JST)",
        "pengertian": "JST adalah model komputasi yang terinspirasi dari struktur dan fungsi jaringan saraf biologis di otak manusia. JST belajar dari data untuk mengenali pola.",
        "kelebihan": ["Kemampuan belajar dan beradaptasi.", "Mampu memproses data secara paralel.", "Memiliki toleransi kesalahan."],
        "kekurangan": ["Bersifat Black Box (Sulit diinterpretasi).", "Membutuhkan data pelatihan besar.", "Membutuhkan sumber daya komputasi tinggi."]
    },
    "genetika": {
        "judul": "Algoritma Genetika",
        "pengertian": "Algoritma pencarian adaptif yang meniru proses seleksi alam dan evolusi biologis untuk mencari solusi optimal melalui operator seleksi, crossover, dan mutasi.",
        "kelebihan": ["Mampu menangani masalah optimasi yang kompleks.", "Cocok untuk masalah multi-kriteria.", "Sangat robust."],
        "kekurangan": ["Bersifat stokastik (tidak ada jaminan optimal).", "Membutuhkan banyak iterasi (waktu konvergen lama).", "Sensitif terhadap pemilihan parameter."]
    }
}


# --- Rute Web Utama ---
@app.route('/')
def projects():
    # Menampilkan halaman kartu proyek (Modern Landing Page)
    return render_template('projects.html')

@app.route('/app')
def index():
    # Menampilkan halaman aplikasi interaktif (Hanya menampilkan satu tugas yang dipilih)
    return render_template('index.html')

@app.route('/api/materi/<algoritma_name>')
def get_materi(algoritma_name):
    data = ALGORITMA_DATA.get(algoritma_name.lower())
    if data:
        return jsonify(data)
    return jsonify({"error": "Algoritma tidak ditemukan"}), 404

# --- Rute Tugas 2 (Knapsack) ---
@app.route('/api/get_ga_source')
def get_ga_source():
    return jsonify({"source_code": SOURCE_CODE_GENETIKA})

@app.route('/api/run_ga', methods=['POST'])
def run_ga_with_params():
    data = request.get_json()
    try:
        pop_size = int(data.get('pop_size', 8))
        generations = int(data.get('generations', 7))
        crossover_rate = float(data.get('crossover_rate', 0.8))
        mutation_rate = float(data.get('mutation_rate', 0.1))
        random_seed = int(data.get('random_seed', 43))
        
        if not (0 <= crossover_rate <= 1 and 0 <= mutation_rate <= 1):
            raise ValueError("Rate Crossover dan Mutasi harus antara 0.0 dan 1.0.")
    except ValueError as e:
        return jsonify({"error": f"Input tidak valid: {e}"}), 400

    output = run_genetic_algorithm(pop_size, generations, crossover_rate, mutation_rate, random_seed)
    return jsonify({"output": output, "parameters": data})

# --- Rute Tugas 3 (TSP) ---
@app.route('/api/get_tsp_source')
def get_tsp_source():
    return jsonify({"source_code": SOURCE_CODE_TSP})

@app.route('/api/run_tsp_ga', methods=['POST'])
def run_tsp_ga_with_params():
    data = request.get_json()
    try:
        pop_size = int(data.get('pop_size', 100))
        generations = int(data.get('generations', 500))
        tournament_k = int(data.get('tournament_k', 5))
        pc = float(data.get('pc', 0.9))
        pm = float(data.get('pm', 0.2))
        elite_size = int(data.get('elite_size', 1))
        random_seed = int(data.get('random_seed', 42))

        if not (0 <= pc <= 1 and 0 <= pm <= 1):
            raise ValueError("PC dan PM harus antara 0.0 dan 1.0.")
    except ValueError as e:
        return jsonify({"error": f"Input tidak valid: {e}"}), 400

    # Panggil algoritma TSP
    output = run_tsp_ga(pop_size, generations, tournament_k, pc, pm, elite_size, random_seed)
    
    if "File data tidak ditemukan" in output or "Gagal memproses data Excel" in output:
          return jsonify({"error": output}), 400
          
    return jsonify({"output": output, "parameters": data})

if __name__ == '__main__':
    print("="*50)
    print("✅ Aplikasi Soft Computing Berjalan")
    print("🔗 Akses di Chrome: http://127.0.0.1:5000/")
    print("="*50)
    app.run(debug=True, host='127.0.0.1')