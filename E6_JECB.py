# Diccionario en Python
# JECB

import pyfiglet
from colorama import init, Fore, Back, Style
# Inicializamos el autoreset para no mezclar colores
init(autoreset = True)
# Título (Azul brillante)
titulo = pyfiglet.figlet_format("Jefferson")
print(Fore.BLUE + Style.BRIGHT + titulo)

# Inicializamos un diccionario completamente vacío
persona = {}
# Definimos una bandera booleana para controlar el ciclo repetitivo
continuar = True
# Iniciamos el bucle que se ejecutará mientras 'continuar' sea verdadero
while continuar:
    # Solicitamos la clave, la guardamos con la etiqueta 'Clave' y la asignamos
    clave_input = input(Fore.YELLOW + Style.BRIGHT + '🔑 ¿Qué dato quieres introducir?')
    persona['Clave'] = clave_input
    # Solicitamos el nombre, lo guardamos con la etiqueta 'Nombre' y lo asignamos
    nombre_input = input(Fore.YELLOW + Style.BRIGHT + '👤 ¿Qué dato quieres introducir?')
    persona['Nombre'] = nombre_input
    # Solicitamos la sección, la guardamos con la etiqueta 'Sección' y la asignamos
    seccion_input = input(Fore.YELLOW + Style.BRIGHT +'🏫 ¿Qué dato quieres introducir?')
    persona['Sección'] = seccion_input
    # Mostramos el estado actual del diccionario en tiempo real
    print("📁", persona)
    # Preguntamos si desea seguir. Si la respuesta es exactamente "Si", el ciclo continúa
    continuar = input(Fore.MAGENTA + Style.BRIGHT + '🔄 ¿Quieres añadir más información (Si/No)? ') == "Si"
