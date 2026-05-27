# Diccionario en Python
# JECB

import pyfiglet
from colorama import init, Fore, Back, Style

# Inicializamos el autoreset para no mezclar colores
init(autoreset = True)
# Título (Azul brillante)
titulo = pyfiglet.figlet_format("Jefferson")
print(Fore.BLUE + Style.BRIGHT + titulo)

# Creamos un diccionario vacío para simular nuestro carrito de compras
carrito_compra = {}
# Para mantener el bucle activo
continuar = True
# Ciclo para todos los artículos de la compra
while continuar:
    # Solicitamos el nombre del producto
    item = input(Fore.YELLOW + Style.BRIGHT +  '🛍️ Introduce un artículo: ')
    # Solicitamos su precio unitario y lo convertimos a decimal
    precio = float(input(Fore.YELLOW + Style.BRIGHT +  '💵 Introduce el precio de ' + item + ': '))
    # Guardamos el artículo y su precio dentro del carrito de compras
    carrito_compra[item] = precio
    # Validamos si el usuario desea seguir agregando más elementos a la lista
    continuar = input(Fore.MAGENTA + Style.BRIGHT +  '🔄 ¿Quieres añadir artículos a la lista (Si/No)? ') == "Si"

# Inicializamos una variable para calcular el precio acumulado
coste = 0
# Imprimimos el encabezado del ticket final
print(Fore.GREEN + Style.BRIGHT + '🛒 Lista de la compra')
# Recorremos el carrito para desplegar los artículos y calcular el total
for item, precio in carrito_compra.items():
    # Mostramos el producto y su precio alineados con una tabulación '\t'
    print(item, '\t 💵', precio)
    # Sumamos el costo del artículo actual al costo general
    coste += precio
# Mostramos el valor total final que se debe pagar por la compra
print(Fore.RED + Style.BRIGHT +  '💳 Coste total: ', coste)