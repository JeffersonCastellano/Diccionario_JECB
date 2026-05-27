# Diccionario en Python
# JECB

import pyfiglet
from colorama import init, Fore, Back, Style

# Inicializamos el autoreset para no mezclar colores
init(autoreset = True)

# Título (Azul brillante)
titulo = pyfiglet.figlet_format("Jefferson")
print(Fore.BLUE + Style.BRIGHT + titulo)

# Definimos las asignaturas del curso con sus respectivos créditos asignados
curso = {Fore.YELLOW + Style.BRIGHT + 'Matemáticas': 6, Fore.YELLOW + Style.BRIGHT +  'Física': 4, Fore.YELLOW + Style.BRIGHT + 'Química': 5, Fore.YELLOW + Style.BRIGHT + 'Análisis de Sistemas': 10, Fore.YELLOW + Style.BRIGHT + 'Tecnología': 10}

# Inicializamos un acumulador para el total de los créditos
total_creditos = 0

# Iteramos de forma simultánea sobre las claves y valores del diccionario usando .items()
for asignatura, creditos in curso.items():
    # Mostramos los créditos de cada asignatura individualmente
    print(asignatura, Fore.YELLOW + Style.BRIGHT +  'tiene 📚', creditos, Fore.YELLOW + Style.BRIGHT + 'créditos')
    # Sumamos los créditos de la materia actual al total acumulado
    total_creditos += creditos

# Al finalizar el ciclo, mostramos la suma total de todos los créditos del curso
print(Fore.RED + Style.BRIGHT + '📊 Número total de créditos del curso: ', total_creditos)