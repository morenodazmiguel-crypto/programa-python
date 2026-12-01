"""
Universidad Nacional Abierta y a Distancia - UNAD
Curso: Fundamentos de Programación (213022)
Fase 5 - Evaluación Final POA
Problema 2: Promoción en el menú de un restaurante

Estudiante: Miguel Ángel Moreno Daza
Grupo: 213022_1125
Tutor: Pablo Francisco Hernández
"""

# ---------------------------------------------------------------
# Datos iniciales
# Formato de cada fila: [Nombre del producto, Categoría, Precio base]
# ---------------------------------------------------------------
menu = [
    ["Hamburguesa clásica", "Platos fuertes", 28000],
    ["Bandeja paisa", "Platos fuertes", 35000],
    ["Pizza personal", "Platos fuertes", 22000],
    ["Limonada de coco", "Bebidas", 9000],
    ["Jugo natural", "Bebidas", 7000],
    ["Brownie con helado", "Postres", 14000],
    ["Ensalada César", "Entradas", 16000],
]

# Parámetros de la promoción
CATEGORIA_OBJETIVO = "Platos fuertes"
UMBRAL_PRECIO = 25000
PORCENTAJE_DESCUENTO = 0.15  # 15 %


# ---------------------------------------------------------------
# Módulo (función) que calcula el precio final de un producto
# ---------------------------------------------------------------
def calcular_precio_final(categoria, precio_base, categoria_objetivo, umbral):
    """
    Aplica un 15 % de descuento si el producto pertenece a la categoría
    objetivo Y su precio base es mayor al umbral. En otro caso, devuelve
    el precio base sin cambios.
    """
    if categoria == categoria_objetivo and precio_base > umbral:
        return precio_base * (1 - PORCENTAJE_DESCUENTO)
    return precio_base


# ---------------------------------------------------------------
# Programa principal: recorre la matriz y muestra el informe
# ---------------------------------------------------------------
def main():
    print("=" * 62)
    print("        MENÚ DEL RESTAURANTE - PROMOCIÓN APLICADA")
    print("=" * 62)
    print(f"Categoría objetivo: {CATEGORIA_OBJETIVO}")
    print(f"Umbral de precio:   ${UMBRAL_PRECIO:,.0f}")
    print(f"Descuento:          {PORCENTAJE_DESCUENTO * 100:.0f} %")
    print("-" * 62)
    print(f"{'Producto':<24}{'Precio base':>16}{'Precio final':>16}")
    print("-" * 62)

    for fila in menu:
        nombre = fila[0]
        categoria = fila[1]
        precio_base = fila[2]

        precio_final = calcular_precio_final(
            categoria, precio_base, CATEGORIA_OBJETIVO, UMBRAL_PRECIO
        )

        print(f"{nombre:<24}{'$' + format(precio_base, ',.0f'):>16}"
              f"{'$' + format(precio_final, ',.0f'):>16}")

    print("=" * 62)


main()
