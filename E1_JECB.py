# Diccionario en Python
# JECB

import pyfiglet
from colorama import init, Fore, Back, Style

# Inicializamos el autoreset para no mezclar colores
init(autoreset = True)

# Título (Azul brillante)
titulo = pyfiglet.figlet_format("Jefferson")
print(Fore.BLUE + Style.BRIGHT + titulo)

# Definimos un diccionario con las divisas y sus respectivos símbolos
monedas = {'Euro':'€', 'Dollar':'$', 'Yen':'¥', 'Quetzal':'Q'}

# Solicitamos al usuario que introduzca el nombre de una divisa
moneda = input(Fore.YELLOW + Style.BRIGHT + "💱 Introduce una divisa: ")

# Buscamos la divisa usando .get(); .title() asegura que la primera letra sea mayúscula.
# Si no se encuentra, mostrará el mensaje por defecto.
print(Fore.MAGENTA + Style.BRIGHT + monedas.get(moneda.title(), "❌ La divisa no está."))