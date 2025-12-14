
'''
Ejemplo de Hola Mundo con la librería colorama
'''

from colorama import Fore, Back, Style, init

# Inicializar colorama para que funcione en Windows
init(autoreset=True)

print(Fore.RED + "Hola Mundo en color rojo")
print(Fore.GREEN + Back.YELLOW + "Hola Mundo en verde sobre fondo amarillo")
print(Style.BRIGHT + Fore.BLUE + "Hola Mundo en azul brillante")
print(Fore.CYAN + "Este es un texto en cyan")
print(Fore.MAGENTA + "Y este en magenta")

print("\n" + Style.RESET_ALL + "Los colores se resetean automáticamente en cada línea.")
