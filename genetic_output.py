import random

# ---------------------------
# 1. Data Masalah Knapsack (Diambil dari input user)
# ---------------------------
# Catatan: Variabel global ini digunakan oleh fungsi utama run_genetic_algorithm
# tetapi kode sumbernya dimasukkan dalam string di bawah.

ITEMS = {
    'A': {'weight': 7, 'value': 5},
    'B': {'weight': 2, 'value': 4},
    'C': {'weight': 1, 'value': 7},
    'D': {'weight': 9, 'value': 2},
}
CAPACITY = 15
ITEM_LIST = list(ITEMS.keys())
N_ITEMS = len(ITEM_LIST)

# ---------------------------
# 2. Fungsi Bantu
# ---------------------------

def decode(chromosome):
    """Mengembalikan list item, total berat, total nilai"""
    total_weight = 0
    total_value = 0
    chosen_items = []

    for gene, name in zip(chromosome, ITEM_LIST):
        if gene == 1:
            total_weight += ITEMS[name]['weight']
            total_value += ITEMS[name]['value']
            chosen_items.append(name)
            
    return chosen_items, total_weight, total_value

def fitness(chromosome):
    """Fungsi fitness dengan penalti berat"""
    chosen_items, total_weight, total_value = decode(chromosome)
    
    if total_weight <= CAPACITY:
        return total_value
    else:
        # Penalti berat berlebihan
        return 0

def roulette_selection(population, fitnesses):
    """Seleksi roulette wheel"""
    total_fit = sum(fitnesses)
    
    if total_fit == 0:
        return random.choice(population)
        
    pick = random.uniform(0, total_fit)
    current = 0
    
    for chrom, fit in zip(population, fitnesses):
        current += fit
        if current >= pick:
            # Karena list kromosom adalah list of lists, kita harus memastikan
            # yang dikembalikan adalah salinan
            return chrom[:] 
    
    return population[-1][:]

def crossover(p1, p2):
    """Single-point crossover"""
    point = random.randint(1, len(p1) - 1)
    
    child1 = p1[:point] + p2[point:]
    child2 = p2[:point] + p1[point:]
    
    return child1, child2

def mutate(chromosome, mutation_rate=0.1):
    """Flip bit dengan probabilitas mutation_rate"""
    # Pastikan mutasi dilakukan pada salinan kromosom
    mutated_chrom = [1 - g if random.random() < mutation_rate else g for g in chromosome]
    return mutated_chrom

# ------------------------------
# 3. Algoritma Genetika Utama
# ------------------------------

def run_genetic_algorithm(pop_size=8, generations=7, crossover_rate=0.8, mutation_rate=0.1, elitism=True):
    """Fungsi utama yang dipanggil oleh app.py, mengembalikan string log."""
    
    # Keterbatasan: Flask hanya bisa memanggil fungsi dengan parameter sederhana
    # Elitism di-hardcode ke True untuk konsistensi log
    
    random.seed(43) # Seed hardcoded untuk hasil konsisten di server
    
    # 1. Inisialisasi populasi acak
    population = [[random.randint(0, 1) for _ in range(N_ITEMS)] for _ in range(pop_size)]
    
    log = []
    
    for gen in range(generations):
        # Hitung fitness
        fitnesses = [fitness(ch) for ch in population]
        
        # Catat individu terbaik
        best_index = fitnesses.index(max(fitnesses))
        best_chrom = population[best_index]
        best_fit = fitnesses[best_index]
        
        # Decode untuk logging
        best_items, w, v = decode(best_chrom)
        
        log.append(f'Generasi {gen+1}:')
        log.append(f'Terbaik: {best_chrom} | Item: {best_items} | Berat: {w} | Nilai: {v} | Fitness: {best_fit}')
        
        # Buat generasi baru
        new_population = []
        
        # Elitism: pertahankan individu terbaik
        if elitism:
            new_population.append(best_chrom[:]) # Tambahkan salinan
            
        while len(new_population) < pop_size:
            # Seleksi orang tua
            parent1 = roulette_selection(population, fitnesses)
            parent2 = roulette_selection(population, fitnesses)

            # Crossover
            if random.random() < crossover_rate:
                child1, child2 = crossover(parent1, parent2)
            else:
                child1, child2 = parent1[:], parent2[:]
                
            # Mutasi
            child1 = mutate(child1, mutation_rate)
            child2 = mutate(child2, mutation_rate)

            # Tambah ke populasi baru
            new_population.extend([child1, child2])

        # Batasi ukuran populasi dan set generasi baru
        population = new_population[:pop_size]

    # Ambil hasil akhir untuk log
    fitnesses = [fitness(ch) for ch in population]
    best_index = fitnesses.index(max(fitnesses))
    best_chrom = population[best_index]
    best_items, w, v = decode(best_chrom)
    
    log.append('\n' + "="*20 + " HASIL AKHIR " + "="*20)
    log.append(f'Kromosom terbaik: {best_chrom}')
    log.append(f'Item terpilih: {best_items}')
    log.append(f'Total berat: {w} kg')
    log.append(f'Total nilai: ${v}')
    log.append(f'Fitness akhir: {fitness(best_chrom)}')
    log.append("="*53)
    
    return '\n'.join(log)


# ----------------------------------------------------
# 4. Variabel SOURCE CODE untuk tampilan Frontend
# ----------------------------------------------------

# Variabel ini yang diimpor oleh app.py
SOURCE_CODE_GENETIKA = """
import random

# ---------------------------
# 1. Data Masalah Knapsack
# ---------------------------
items = {
    'A': {'weight': 7, 'value': 5},
    'B': {'weight': 2, 'value': 4},
    'C': {'weight': 1, 'value': 7},
    'D': {'weight': 9, 'value': 2},
}
capacity = 15
item_list = list(items.keys())
n_items = len(item_list)

# ---------------------------
# 2. Fungsi bantu
# ---------------------------

def decode(chromosome):
    # Mengembalikan list item, total berat, total nilai
    total_weight = 0
    total_value = 0
    chosen_items = []

    for gene, name in zip(chromosome, item_list):
        if gene == 1:
            total_weight += items[name]['weight']
            total_value += items[name]['value']
            chosen_items.append(name)
            
    return chosen_items, total_weight, total_value

def fitness(chromosome):
    # Fungsi fitness dengan penalti berat
    chosen_items, total_weight, total_value = decode(chromosome)
    
    if total_weight <= capacity:
        return total_value
    else:
        # Penalti berat berlebihan
        return 0

def roulette_selection(population, fitnesses):
    # Seleksi roulette wheel
    total_fit = sum(fitnesses)
    
    if total_fit == 0:
        # jika semua fitness nol, pilih acak
        return random.choice(population)
        
    pick = random.uniform(0, total_fit)
    current = 0
    
    for chrom, fit in zip(population, fitnesses):
        current += fit
        if current >= pick:
            return chrom
    
    return population[-1]

def crossover(p1, p2):
    # Single-point crossover
    point = random.randint(1, len(p1) - 1)
    
    child1 = p1[:point] + p2[point:]
    child2 = p2[:point] + p1[point:]
    
    return child1, child2

def mutate(chromosome, mutation_rate=0.1):
    # Flip bit dengan probabilitas mutation_rate
    return [1 - g if random.random() < mutation_rate else g for g in chromosome]

# ------------------------------
# 3. Algoritma Genetika Utama
# ------------------------------

def genetic_algorithm(pop_size=10, generations=10, crossover_rate=0.8, mutation_rate=0.1, elitism=True):
    # 1. Inisialisasi populasi acak
    population = [[random.randint(0, 1) for _ in range(n_items)] for _ in range(pop_size)]

    for gen in range(generations):
        # Hitung fitness
        fitnesses = [fitness(ch) for ch in population]
        
        # Catat individu terbaik
        best_index = fitnesses.index(max(fitnesses))
        best_chrom = population[best_index]
        best_fit = fitnesses[best_index]
        best_items, w, v = decode(best_chrom)
        
        print(f'Generasi {gen+1}:')
        print(f'Terbaik: {best_chrom} | Item: {best_items} | Berat: {w} | Nilai: {v} | Fitness: {best_fit}')
        
        # Buat generasi baru
        new_population = []
        
        # Elitism: pertahankan individu terbaik
        if elitism:
            new_population.append(best_chrom)

        while len(new_population) < pop_size:
            # Seleksi orang tua
            parent1 = roulette_selection(population, fitnesses)
            parent2 = roulette_selection(population, fitnesses)

            # Crossover
            if random.random() < crossover_rate:
                child1, child2 = crossover(parent1, parent2)
            else:
                child1, child2 = parent1[:], parent2[:]
                
            # Mutasi
            child1 = mutate(child1, mutation_rate)
            child2 = mutate(child2, mutation_rate)

            # Tambah ke populasi baru
            new_population.extend([child1, child2])

        # Batasi ukuran populasi
        population = new_population[:pop_size]

    # Ambil hasil akhir
    fitnesses = [fitness(ch) for ch in population]
    best_index = fitnesses.index(max(fitnesses))
    best_chrom = population[best_index]
    best_items, w, v = decode(best_chrom)
    
    print('\\n' + "="*20 + " HASIL AKHIR " + "="*20)
    print(f'Kromosom terbaik: {best_chrom}')
    print(f'Item terpilih: {best_items}')
    print(f'Total berat: {w} kg')
    print(f'Total nilai: ${v}')
    print(f'Fitness akhir: {fitness(best_chrom)}')
    print("="*53)


# ---------------------
# 4. Jalankan Program
# ---------------------

if __name__ == '__main__':
    random.seed(43)
    genetic_algorithm(pop_size=8, generations=7, crossover_rate=0.8, mutation_rate=0.1)
"""