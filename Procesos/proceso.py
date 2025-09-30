from datetime import datetime

# Colores para la terminal
class Color:
    MAGENTA = '\033[35m'
    CYAN = '\033[36m'
    VERDE_B = '\033[92m'
    ROJO = '\033[31m'
    AMARILLO = '\033[33m'
    AZUL_B = '\033[94m'
    RESET = '\033[0m'

class Proceso:
    def __init__(self, nombre, pid):
        self.nombre = nombre
        self.pid = pid
        self.estado = "running"
        self.cpu = 0
        self.memoria = 0
        self.fecha_inicio = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    def detener(self):
        self.estado = "stopped"
    
    def __str__(self):
        color_estado = Color.VERDE_B if self.estado == "running" else Color.ROJO
        return f"{Color.MAGENTA}{self.pid:<8}{Color.RESET} {Color.CYAN}{self.nombre:<20}{Color.RESET} {color_estado}{self.estado:<12}{Color.RESET} {Color.AMARILLO}{self.cpu:>5}%{Color.RESET}  {Color.AZUL_B}{self.memoria:>6} MB{Color.RESET}"