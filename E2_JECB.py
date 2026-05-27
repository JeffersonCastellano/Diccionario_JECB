# Diccionario en Python
# JECB

import pyfiglet
from colorama import init, Fore, Back, Style

# Inicializamos el autoreset para no mezclar colores
init(autoreset = True)

# Título (Azul brillante)
titulo = pyfiglet.figlet_format("Jefferson")
print(Fore.BLUE + Style.BRIGHT + titulo)

# Solicitamos los datos personales al usuario
nombre = input(Fore.YELLOW + Style.BRIGHT + '👤 ¿Cómo te llamas? ')
clave = input(Fore.YELLOW + Style.BRIGHT + '🧑‍🦱 ¿Cual es tu clave? ')
edad = input(Fore.YELLOW + Style.BRIGHT + '🎂 ¿Cuántos años tienes? ')
direccion = input(Fore.YELLOW + Style.BRIGHT + '📍 ¿Cuál es tu dirección? ')
telefono = input(Fore.YELLOW + Style.BRIGHT + '📞 ¿Cuál es tu número de teléfono? ')

# Almacenamos las respuestas dentro de un diccionario usando claves descriptivas
persona = {'nombre': nombre, 'clave': clave, 'edad': edad, 'direccion': direccion, 'telefono': telefono}

# Imprimimos los datos estructurados en una sola frase accediendo a cada clave
print(persona['nombre'], 'clave', persona['clave'], 'tiene', persona['edad'], 'años, vive en 📍', persona['direccion'], 'y su número de teléfono es 📞', persona['telefono'])