# 1. Matriz del menú: [Nombre del producto, Categoría, Precio base]
# Usando valores de referencia locales (COP)
menu = [
    ["Bandeja Paisa", "Platos Fuertes", 38000],
    ["Ajiaco Santafereño", "Platos Fuertes", 28000],
    ["Empanadas (x3)", "Entradas", 9000],
    ["Patacón con Hogao", "Entradas", 12000],
    ["Jugo Natural en Agua", "Bebidas", 7000],
    ["Limonada de Coco", "Bebidas", 11000],
    ["Churrasco Argentino", "Platos Fuertes", 45000]
]

# Parámetros de la promoción previamente definidos
CATEGORIA_OBJETIVO = "Platos Fuertes"
UMBRAL_PRECIO = 30000
PORCENTAJE_DESCUENTO = 0.15


# 2. Módulo: Función que calcula el precio final de un producto
def calcular_precio_final(producto, categoria_objetivo, umbral):
    nombre, categoria, precio_base = producto

    # 3. Lógica de negocio: verificar categoría y umbral de precio
    if categoria == categoria_objetivo and precio_base > umbral:
        descuento = precio_base * PORCENTAJE_DESCUENTO
        precio_final = precio_base - descuento
    else:
        precio_final = precio_base

    return precio_final


# 4. Salida: Recorrer la matriz y mostrar los resultados
print(f"--- PROMOCIÓN: 15% DCTO EN '{CATEGORIA_OBJETIVO.upper()}' MAYORES A ${UMBRAL_PRECIO:,} ---\n")

for item in menu:
    nombre_producto = item[0]
    precio_base = item[2]
    precio_final = calcular_precio_final(item, CATEGORIA_OBJETIVO, UMBRAL_PRECIO)

    print(f"Producto: {nombre_producto:<22} | Precio Base: ${precio_base:>7,} | Precio Final: ${precio_final:>9,.0f}")
