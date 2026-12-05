import csv
import random
import uuid
from datetime import datetime, timedelta

def generar_dataset_ecommerce(filename="transacciones_ecommerce.csv", n_registros=100000):
    categorias = ["Electrónica", "Ropa", "Hogar", "Libros", "Deportes"]
    fecha_fin = datetime.now()
    fecha_inicio = fecha_fin - timedelta(days=365)
    
    print(f"Generando dataset con {n_registros} registros...")
    
    with open(filename, mode='w', newline='', encoding='utf-8') as archivo:
        writer = csv.writer(archivo)
        # Encabezados
        writer.writerow(["id_transaccion", "monto", "timestamp", "categoria"])
        
        for _ in range(n_registros):
            # Generación de campos
            id_tx = uuid.uuid4().hex[:12].upper()
            monto = round(random.uniform(10.00, 5000.00), 2)
            
            # Fecha aleatoria en formato ISO 8601
            delta_segundos = int((fecha_fin - fecha_inicio).total_seconds())
            segundos_random = random.randint(0, delta_segundos)
            fecha_random = fecha_inicio + timedelta(seconds=segundos_random)
            timestamp = fecha_random.isoformat()
            
            categoria = random.choice(categorias)
            
            writer.writerow([id_tx, monto, timestamp, categoria])
            
    print(f"¡Dataset '{filename}' generado con éxito!")

if __name__ == "__main__":
    generar_dataset_ecommerce()
