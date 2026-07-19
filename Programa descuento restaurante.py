# ------------------------------------------
# Programa: Promoción de un menú de restaurante
# Autor: Estudiante de Ingeniería Electrónica
# ------------------------------------------

# Matriz del menú
menu = [
    ["Hamburguesa Clásica", "Comidas", 25000],
    ["Pizza Personal", "Comidas", 32000],
    ["Jugo Natural", "Bebidas", 9000],
    ["Limonada Especial", "Bebidas", 12000],
    ["Helado", "Postres", 11000],
    ["Cheesecake", "Postres", 18000]
]

# Categoría que tendrá descuento
categoria_objetivo = "Comidas"

# Precio mínimo para aplicar el descuento
umbral_precio = 30000


# Función para calcular el precio final
def calcular_precio_final(categoria, precio):
    if categoria == categoria_objetivo and precio > umbral_precio:
        descuento = precio * 0.15
        precio_final = precio - descuento
    else:
        precio_final = precio

    return precio_final


# Encabezado
print("=" * 70)
print("           PROMOCIÓN DEL MENÚ DEL RESTAURANTE")
print("=" * 70)

# Recorrido de la matriz
for producto in menu:
    nombre = producto[0]
    categoria = producto[1]
    precio = producto[2]

    precio_final = calcular_precio_final(categoria, precio)

    print(f"\nProducto      : {nombre}")
    print(f"Categoría     : {categoria}")
    print(f"Precio Base   : ${precio:,.0f}")
    print(f"Precio Final  : ${precio_final:,.0f}")

print("\nPromoción aplicada correctamente.")