import csv


def leer_archivo(archivo):
    productos = []
    with open(archivo, 'r', encoding='utf-8') as f:
        lector = csv.DictReader(f)
        for fila in lector:
            productos.append(fila)
    return productos


def merge_sort(lista):
    if len(lista) <= 1:
        return lista
    

    mitad = len(lista) // 2
    izq = lista[:mitad]
    der = lista[mitad:]
    
   
    izq = merge_sort(izq)
    der = merge_sort(der)
    
    
    return combinar(izq, der)

def combinar(izq, der):
    resultado = []
    i = 0
    j = 0
    
    while i < len(izq) and j < len(der):
        cal_izq = float(izq[i]['calificacion'])
        cal_der = float(der[j]['calificacion'])
        
        if cal_izq > cal_der:
            resultado.append(izq[i])
            i += 1
        elif cal_izq < cal_der:
            resultado.append(der[j])
            j += 1
        else:
            precio_izq = float(izq[i]['precio'])
            precio_der = float(der[j]['precio'])
            if precio_izq < precio_der:
                resultado.append(izq[i])
                i += 1
            else:
                resultado.append(der[j])
                j += 1
    

    while i < len(izq):
        resultado.append(izq[i])
        i += 1
    
    while j < len(der):
        resultado.append(der[j])
        j += 1
    
    return resultado


print("Taller de Divide y Venceras - Ordenamiento de Productos")
print("-" * 50)


archivo = "productos.csv"
print(f"Leyendo archivo {archivo}...")
productos = leer_archivo(archivo)
print(f"Total de productos: {len(productos)}")


print("\nOrdenando productos...")
productos_ordenados = merge_sort(productos)
print("Listo!")


print("\n=== TOP 15 MEJORES PRODUCTOS ===")
print("(Ordenados por calificacion y precio)")
print()
for i in range(15):
    p = productos_ordenados[i]
    print(f"{i+1}. {p['nombre']}")
    print(f"   Precio: ${p['precio']} - Calificacion: {p['calificacion']} estrellas - Stock: {p['stock']}")
    print()


print("\n=== PRODUCTOS CON 5 ESTRELLAS (primeros 10) ===")
contador = 0
for p in productos_ordenados:
    if float(p['calificacion']) == 5.0 and contador < 10:
        print(f"- {p['nombre']} | Precio: ${p['precio']}")
        contador += 1

print("\nPrograma terminado.")