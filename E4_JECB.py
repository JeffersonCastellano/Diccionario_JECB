# Diccionario en Python
# JECB

import pyfiglet
from colorama import init, Fore, Back, Style

# Inicializamos el autoreset para no mezclar colores
init(autoreset = True)
# Título (Azul brillante)
titulo = pyfiglet.figlet_format("Jefferson")
print(Fore.BLUE + Style.BRIGHT + titulo)

# Ordenamos los números de los meses con sus nombres correspondientes en un diccionario
meses = {1:'enero', 2:'febrero', 3:'marzo', 4:'abril', 5:'mayo', 6:'junio', 7:'julio', 8:'agosto', 9:'septiembre', 10:'octubre', 11:'noviembre', 12:'diciembre'}
# Solicitamos una fecha
fecha = input(Fore.RED + Style.BRIGHT +'📅 Introduce una fecha en formato dd/mm/aaaa: ')
# Dividimos la cadena de texto en una lista
fecha = fecha.split('/')
# Convertimos el string del mes fecha[1] a entero para usarlo como clave del diccionario meses
print(fecha[0], 'de 📅', meses[int(fecha[1])], 'de', fecha[2])