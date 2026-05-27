# Diccionario en Python
# JECB

import pyfiglet
from colorama import init, Fore, Back, Style

# Inicializamos el autoreset para no mezclar colores
init(autoreset = True)
# Título (Azul brillante)
titulo = pyfiglet.figlet_format("Jefferson")
print(Fore.BLUE + Style.BRIGHT + titulo)

# Definimos un diccionario con los precios por kilo de cada fruta
frutas = {'Plátano':1.35, 'Manzana':0.8, 'Pera':0.85, 'Naranja':0.7}
# Solicitamos la fruta deseada y la formateamos con la primera letra en mayúscula
fruta = input(Fore.YELLOW + Style.BRIGHT + '🍏 ¿Qué fruta quieres? ').title()
# Solicitamos la cantidad de kilos y la convertimos a tipo flotante (decimal)
kg = float(input(Fore.YELLOW + Style.BRIGHT +'⚖️ ¿Cuántos kilos? '))
# Validamos si la fruta ingresada se encuentra dentro del diccionario
if fruta in frutas:
    # Calculamos el precio total multiplicando el precio unitario por los kilos
    print(kg, 'kilos de 🍏', fruta, 'valen 💵 Q.', frutas[fruta]*kg)
else:
    # Si la fruta no está en el diccionario, notificamos al usuario
    print(Fore.RED + Style.BRIGHT +"❌ Lo siento, la fruta", fruta, "no está disponible.")