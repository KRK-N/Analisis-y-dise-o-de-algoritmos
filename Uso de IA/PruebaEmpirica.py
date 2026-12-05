import csv
import time
import math
import matplotlib.pyplot as plt
from Mergesort import merge_sort_transacciones, merge

# Reutilizamos la función merge_sort_transacciones definida en la sección 1.2

def ejecutar_experimento(filepath="transacciones_ecommerce.csv"):
    # Cargar dataset completo
    transacciones = []
    with open(filepath, mode='r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            row['monto'] = float(row['monto'])
            transacciones.append(row)
            
    tamanos = [1000, 5000, 10000, 25000, 50000, 75000, 100000]
    tiempos_promedio = []
    
    print("--- INICIANDO PRUEBA EMPÍRICA ---")
    print(f"{'N':<10} | {'Rep 1 (s)':<10} | {'Rep 2 (s)':<10} | {'Rep 3 (s)':<10} | {'Promedio (s)':<12}")
    print("-" * 60)
    
    for n in tamanos:
        subconjunto = transacciones[:n]
        tiempos = []
        for rep in range(3):
            # Copiamos la lista para evitar efectos de cache u orden previo
            datos = list(subconjunto)
            t_inicio = time.perf_counter()
            _ = merge_sort_transacciones(datos)
            t_fin = time.perf_counter()
            tiempos.append(t_fin - t_inicio)
            
        prom = sum(tiempos) / len(tiempos)
        tiempos_promedio.append(prom)
        print(f"{n:<10} | {tiempos[0]:<10.4f} | {tiempos[1]:<10.4f} | {tiempos[2]:<10.4f} | {prom:<12.4f}")
        
    # Normalización de la curva teórica O(N log N)
    # Factor de escala c basando el ajuste en el punto N maximo
    n_max = tamanos[-1]
    t_max = tiempos_promedio[-1]
    c = t_max / (n_max * math.log2(n_max))
    
    curva_teorica = [c * n * math.log2(n) for n in tamanos]
    
    # Graficar resultados
    plt.figure(figsize=(10, 6))
    plt.plot(tamanos, tiempos_promedio, 'o-', label='Tiempo Empírico T(N)', color='blue', linewidth=2)
    plt.plot(tamanos, curva_teorica, '--', label='Curva Teórica Normalizada O(N log N)', color='red', linewidth=2)
    plt.title('Prueba Empírica de Complejidad Temporal: Merge Sort')
    plt.xlabel('Tamaño del Dataset (N)')
    plt.ylabel('Tiempo de Ejecución (segundos)')
    plt.grid(True, linestyle=':', alpha=0.6)
    plt.legend()
    plt.tight_layout()
    plt.savefig('grafica_complejidad.png')
    plt.show()

if __name__ == "__main__":
    ejecutar_experimento()
