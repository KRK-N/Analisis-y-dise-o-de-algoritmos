import csv
import time

def merge_sort_transacciones(lista):
    """
    Algoritmo de Ordenamiento por Mezcla (Merge Sort) implementado desde cero.
    Ordena una lista de diccionarios de transacciones por la clave 'monto'.
    """
    if len(lista) <= 1:
        return lista
    
    medio = len(lista) // 2
    izquierda = merge_sort_transacciones(lista[:medio])
    derecha = merge_sort_transacciones(lista[medio:])
    
    return merge(izquierda, derecha)

def merge(izquierda, derecha):
    resultado = []
    i = 0
    j = 0
    
    # Proceso de mezcla comparando elementos de ambas sublistas
    while i < len(izquierda) and j < len(derecha):
        if izquierda[i]['monto'] <= derecha[j]['monto']:
            resultado.append(izquierda[i])
            i += 1
        else:
            resultado.append(derecha[j])
            j += 1
            
    # Concatenar elementos restantes (evitando librerías externas de ordenamiento)
    while i < len(izquierda):
        resultado.append(izquierda[i])
        i += 1
        
    while j < len(derecha):
        resultado.append(derecha[j])
        j += 1
        
    return resultado

def cargar_y_ordenar(filepath="transacciones_ecommerce.csv"):
    # Cargar archivo CSV
    transacciones = []
    with open(filepath, mode='r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            row['monto'] = float(row['monto'])
            transacciones.append(row)
            
    # Medir tiempo de ejecución del ordenamiento
    inicio = time.perf_counter()
    transacciones_ordenadas = merge_sort_transacciones(transacciones)
    fin = time.perf_counter()
    
    tiempo_total = fin - inicio
    print(f"Total de registros ordenados: {len(transacciones_ordenadas)}")
    print(f"Tiempo de ejecución Merge Sort: {tiempo_total:.4f} segundos")
    
    return transacciones_ordenadas, tiempo_total

if __name__ == "__main__":
    cargar_y_ordenar()
