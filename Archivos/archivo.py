from datetime import datetime

# Colores para la terminal
class Color:
    CYAN = '\033[36m'
    AMARILLO = '\033[33m'
    BLANCO = '\033[37m'
    RESET = '\033[0m'

class Archivo:
    def __init__(self, nombre, tamaño):
        self.nombre = nombre
        self.tamaño = tamaño
        self.fecha_creacion = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    def __str__(self):
        return f"{Color.CYAN}{self.nombre:<20}{Color.RESET} {Color.AMARILLO}{self.tamaño:>8} KB{Color.RESET}    {Color.BLANCO}{self.fecha_creacion}{Color.RESET}"