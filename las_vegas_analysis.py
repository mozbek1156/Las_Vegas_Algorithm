import random
import time
import math
import numpy as np

# --- ÖDEV PARAMETRELERİ ---
STUDENT_ID = 5240505089
N = 10**6  # Y > 5 olduğu için n = 10^6
ITERATIONS = 100
CONDITION_MOD = 7
CONDITION_REM = 3

def main():
    # --- 1. SEED VE VERİ SETİ OLUŞTURMA ---
    random.seed(STUDENT_ID)
    print(f"--- Ödev Analizi (Öğrenci No: {STUDENT_ID}) ---")
    print(f"Algoritma: Las Vegas (Son iki hane 89 - Tek)")
    print(f"Veri Boyutu: {N} (Son hane 9 > 5)")

    # Rastgele dizi oluşturma
    print("Veri seti oluşturuluyor...")
    data = [random.randint(0, 10**6) for _ in range(N)]

    # --- 2. TEORİK HESAPLAMA ---
    m = sum(1 for x in data if x % CONDITION_MOD == CONDITION_REM)
    p = m / N
    expected_steps = 1 / p if p > 0 else float('inf')

    print(f"\nDizideki uygun eleman sayısı (m): {m}")
    print(f"Başarı Olasılığı (p): {p:.6f}")
    print(f"Teorik Beklenen Adım Sayısı E[X] = 1/p: {expected_steps:.2f}")

    # --- 3. LAS VEGAS ALGORİTMASI VE DENEYSEL ANALİZ ---
    def las_vegas_search():
        steps = 0
        start_time = time.perf_counter()
        while True:
            steps += 1
            idx = random.randint(0, N - 1)
            if data[idx] % CONDITION_MOD == CONDITION_REM:
                end_time = time.perf_counter()
                return steps, (end_time - start_time)

    results_steps = []
    results_times = []

    print(f"\nAlgoritma {ITERATIONS} kez çalıştırılıyor...")
    for i in range(ITERATIONS):
        s, t = las_vegas_search()
        results_steps.append(s)
        results_times.append(t)

    # --- 4. İSTATİSTİKSEL SONUÇLAR ---
    avg_steps = np.mean(results_steps)
    avg_time = np.mean(results_times)
    std_dev_time = np.std(results_times)
    min_steps = min(results_steps)
    max_steps = max(results_steps)

    print("\n--- DENEYSEL SONUÇLAR ---")
    print(f"Ortalama Adım Sayısı: {avg_steps:.2f}")
    print(f"Minimum Adım Sayısı: {min_steps}")
    print(f"Maksimum Adım Sayısı: {max_steps}")
    print(f"Ortalama Çalışma Süresi: {avg_time:.8f} saniye")
    print(f"Süredeki Standart Sapma: {std_dev_time:.8f}")
    print(f"Teorik E[X] ile Fark: {abs(avg_steps - expected_steps):.2f}")

    # Rapor için sonuçları bir dosyaya da kaydedelim
    with open("results_summary.txt", "w", encoding="utf-8") as f:
        f.write(f"Öğrenci No: {STUDENT_ID}\n")
        f.write(f"Dizideki uygun eleman (m): {m}\n")
        f.write(f"Başarı Olasılığı (p): {p:.6f}\n")
        f.write(f"Teorik E[X]: {expected_steps:.2f}\n")
        f.write(f"Deneysel Ortalama Adım: {avg_steps:.2f}\n")
        f.write(f"Ortalama Süre: {avg_time:.8f} s\n")
        f.write(f"Süre Standart Sapması: {std_dev_time:.8f}\n")

if __name__ == "__main__":
    main()
