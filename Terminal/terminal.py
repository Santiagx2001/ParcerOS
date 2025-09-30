import os
import time
import sys
from datetime import datetime
from Archivos.archivo import Archivo
from Procesos.proceso import Proceso

# Colores para la terminal
class Color:
    # Colores de texto
    NEGRO = '\033[30m'
    ROJO = '\033[31m'
    VERDE = '\033[32m'
    AMARILLO = '\033[33m'
    AZUL = '\033[34m'
    MAGENTA = '\033[35m'
    CYAN = '\033[36m'
    BLANCO = '\033[37m'
    
    # Colores brillantes
    ROJO_B = '\033[91m'
    VERDE_B = '\033[92m'
    AMARILLO_B = '\033[93m'
    AZUL_B = '\033[94m'
    MAGENTA_B = '\033[95m'
    CYAN_B = '\033[96m'
    BLANCO_B = '\033[97m'
    
    # Estilos
    NEGRITA = '\033[1m'
    SUBRAYADO = '\033[4m'
    RESET = '\033[0m'

class Terminal:
    def __init__(self):
        self.archivos = []
        self.procesos = []
        self.pid_contador = 1000
        self.usuario = ""
        self.hostname = "ParcerOS"
        self.directorio = "~"
        
        # Habilitar colores en Windows
        if os.name == 'nt':
            os.system('color')
    
    def banner_inicio(self):
        """Muestra un banner animado al inicio"""
        banner = f"""
{Color.CYAN}{Color.NEGRITA}
╔══════════════════════════════════════════════════════════════════════╗
║                                                                      ║
║     ██████╗  █████╗ ██████╗  ██████╗███████╗██████╗  ██████╗ ███████╗
║     ██╔══██╗██╔══██╗██╔══██╗██╔════╝██╔════╝██╔══██╗██╔═══██╗██╔════╝
║     ██████╔╝███████║██████╔╝██║     █████╗  ██████╔╝██║   ██║███████╗
║     ██╔═══╝ ██╔══██║██╔══██╗██║     ██╔══╝  ██╔══██╗██║   ██║╚════██║
║     ██║     ██║  ██║██║  ██║╚██████╗███████╗██║  ██║╚██████╔╝███████║
║     ╚═╝     ╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝╚══════╝╚═╝  ╚═╝ ╚═════╝ ╚══════╝
║                                                                      ║
║                    {Color.VERDE_B}Sistema Operativo v1.0{Color.CYAN}                        ║
║                                                                      ║
╚══════════════════════════════════════════════════════════════════════╝
{Color.RESET}"""
        print(banner)
        time.sleep(0.5)
        print(f"{Color.VERDE_B}[✓]{Color.RESET} Iniciando sistema operativo...")
        time.sleep(0.3)
        print(f"{Color.VERDE_B}[✓]{Color.RESET} Cargando módulos del kernel...")
        time.sleep(0.3)
        print(f"{Color.VERDE_B}[✓]{Color.RESET} Inicializando sistema de archivos...")
        time.sleep(0.3)
        print(f"{Color.VERDE_B}[✓]{Color.RESET} Sistema listo para usar")
        time.sleep(0.5)
        print(f"\n{Color.AMARILLO_B}💡 Escribe '{Color.CYAN}ayuda{Color.AMARILLO_B}' para ver los comandos disponibles{Color.RESET}\n")
    
    def prompt(self):
        return f"{Color.VERDE_B}{self.usuario}{Color.BLANCO}@{Color.AZUL_B}{self.hostname}{Color.RESET}:{Color.MAGENTA_B}{self.directorio}{Color.RESET}$ "
    
    def linea_decorativa(self, char="═", longitud=70):
        print(f"{Color.CYAN}{char * longitud}{Color.RESET}")
    
    def help(self):
        """Muestra todos los comandos disponibles"""
        self.clear()
        print(f"\n{Color.CYAN}{Color.NEGRITA}")
        print("╔══════════════════════════════════════════════════════════════════════╗")
        print("║                       COMANDOS DISPONIBLES                           ║")
        print("╚══════════════════════════════════════════════════════════════════════╝")
        print(Color.RESET)
        
        print(f"{Color.AMARILLO_B}📁 GESTIÓN DE ARCHIVOS:{Color.RESET}")
        print(f"  {Color.VERDE}crear{Color.RESET} <nombre> <tamaño>  - Crear un archivo")
        print(f"  {Color.VERDE}borrar{Color.RESET} <nombre>          - Eliminar un archivo")
        print(f"  {Color.VERDE}lista{Color.RESET}                    - Listar archivos")
        print(f"  {Color.VERDE}lista -l{Color.RESET}                 - Listar archivos con detalles")
        
        print(f"\n{Color.AMARILLO_B}⚙️  GESTIÓN DE PROCESOS:{Color.RESET}")
        print(f"  {Color.VERDE}correr{Color.RESET} <nombre>          - Crear y ejecutar un proceso")
        print(f"  {Color.VERDE}dtner{Color.RESET} <pid>              - Detener un proceso")
        print(f"  {Color.VERDE}kill{Color.RESET} <pid>               - Eliminar un proceso")
        print(f"  {Color.VERDE}ps{Color.RESET}                       - Listar procesos")
        print(f"  {Color.VERDE}ps -a{Color.RESET}                    - Listar todos los procesos con detalles")
        
        print(f"\n{Color.AMARILLO_B}🖥️  SISTEMA:{Color.RESET}")
        print(f"  {Color.VERDE}ayuda{Color.RESET}                    - Mostrar esta ayuda")
        print(f"  {Color.VERDE}limpiar{Color.RESET}                  - Limpiar la terminal")
        print(f"  {Color.VERDE}estado{Color.RESET}                   - Estado general del sistema")
        print(f"  {Color.VERDE}acerca{Color.RESET}                   - Información del sistema")
        print(f"  {Color.VERDE}salir{Color.RESET}                    - Salir del sistema")
        
        print(f"\n{Color.CYAN}")
        self.linea_decorativa()
        print(Color.RESET)
    
    def clear(self):
        """Limpia la consola"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def touch(self, args):
        """Crear un archivo"""
        if len(args) < 2:
            print(f"{Color.ROJO_B}❌ Error:{Color.RESET} Uso correcto: {Color.CYAN}crear <nombre> <tamaño>{Color.RESET}")
            return
        
        nombre = args[0]
        
        # Verificar si ya existe
        for archivo in self.archivos:
            if archivo.nombre == nombre:
                print(f"{Color.ROJO_B}❌ Error:{Color.RESET} El archivo '{Color.CYAN}{nombre}{Color.RESET}' ya existe")
                return
        
        try:
            tamaño = int(args[1])
            if tamaño <= 0:
                print(f"{Color.ROJO_B}❌ Error:{Color.RESET} El tamaño debe ser mayor a 0")
                return
        except ValueError:
            print(f"{Color.ROJO_B}❌ Error:{Color.RESET} El tamaño debe ser un número")
            return
        
        archivo = Archivo(nombre, tamaño)
        self.archivos.append(archivo)
        print(f"{Color.VERDE_B}✅ Archivo '{Color.CYAN}{nombre}{Color.VERDE_B}' creado ({Color.AMARILLO}{tamaño} KB{Color.VERDE_B}){Color.RESET}")
    
    def rm(self, args):
        """Eliminar un archivo"""
        if len(args) < 1:
            print(f"{Color.ROJO_B}❌ Error:{Color.RESET} Uso correcto: {Color.CYAN}borrar <nombre>{Color.RESET}")
            return
        
        nombre = args[0]
        
        for i, archivo in enumerate(self.archivos):
            if archivo.nombre == nombre:
                self.archivos.pop(i)
                print(f"{Color.VERDE_B}✅ Archivo '{Color.CYAN}{nombre}{Color.VERDE_B}' eliminado{Color.RESET}")
                return
        
        print(f"{Color.ROJO_B}❌ Error:{Color.RESET} Archivo '{Color.CYAN}{nombre}{Color.RESET}' no encontrado")
    
    def ls(self, args):
        """Listar archivos"""
        if not self.archivos:
            print(f"{Color.AMARILLO}📂 El directorio está vacío{Color.RESET}")
            return
        
        if args and args[0] == "-l":
            print(f"\n{Color.CYAN}{Color.NEGRITA}")
            self.linea_decorativa()
            print(f"{'NOMBRE':<20} {'TAMAÑO':>8}      {'FECHA CREACIÓN'}")
            self.linea_decorativa()
            print(Color.RESET)
            for archivo in self.archivos:
                print(f"  {archivo}")
            print(f"\n{Color.VERDE}Total: {len(self.archivos)} archivo(s){Color.RESET}")
            print(f"{Color.CYAN}")
            self.linea_decorativa()
            print(Color.RESET)
        else:
            print(f"\n{Color.AMARILLO}📁 Archivos:{Color.RESET}")
            for archivo in self.archivos:
                print(f"  {Color.CYAN}▸{Color.RESET} {archivo.nombre}")
            print()
    
    def run(self, args):
        """Crear y ejecutar un proceso"""
        if len(args) < 1:
            print(f"{Color.ROJO_B}❌ Error:{Color.RESET} Uso correcto: {Color.CYAN}correr <nombre>{Color.RESET}")
            return
        
        nombre = args[0]
        proceso = Proceso(nombre, self.pid_contador)
        self.pid_contador += 1
        self.procesos.append(proceso)
        print(f"{Color.VERDE_B}✅ Proceso '{Color.CYAN}{nombre}{Color.VERDE_B}' iniciado {Color.MAGENTA}[PID: {proceso.pid}]{Color.RESET}")
    
    def stop(self, args):
        """Detener un proceso"""
        if len(args) < 1:
            print(f"{Color.ROJO_B}❌ Error:{Color.RESET} Uso correcto: {Color.CYAN}dtner <pid>{Color.RESET}")
            return
        
        try:
            pid = int(args[0])
        except ValueError:
            print(f"{Color.ROJO_B}❌ Error:{Color.RESET} El PID debe ser un número")
            return
        
        for proceso in self.procesos:
            if proceso.pid == pid:
                if proceso.estado == "stopped":
                    print(f"{Color.AMARILLO}⚠️  El proceso {Color.MAGENTA}[PID: {pid}]{Color.AMARILLO} ya está detenido{Color.RESET}")
                else:
                    proceso.detener()
                    print(f"{Color.VERDE_B}✅ Proceso {Color.MAGENTA}[PID: {pid}]{Color.VERDE_B} detenido{Color.RESET}")
                return
        
        print(f"{Color.ROJO_B}❌ Error:{Color.RESET} Proceso con PID {Color.MAGENTA}{pid}{Color.RESET} no encontrado")
    
    def kill(self, args):
        """Eliminar un proceso"""
        if len(args) < 1:
            print(f"{Color.ROJO_B}❌ Error:{Color.RESET} Uso correcto: {Color.CYAN}kill <pid>{Color.RESET}")
            return
        
        try:
            pid = int(args[0])
        except ValueError:
            print(f"{Color.ROJO_B}❌ Error:{Color.RESET} El PID debe ser un número")
            return
        
        for i, proceso in enumerate(self.procesos):
            if proceso.pid == pid:
                nombre = proceso.nombre
                self.procesos.pop(i)
                print(f"{Color.VERDE_B}✅ Proceso '{Color.CYAN}{nombre}{Color.VERDE_B}' {Color.MAGENTA}[PID: {pid}]{Color.VERDE_B} eliminado{Color.RESET}")
                return
        
        print(f"{Color.ROJO_B}❌ Error:{Color.RESET} Proceso con PID {Color.MAGENTA}{pid}{Color.RESET} no encontrado")
    
    def ps(self, args):
        """Listar procesos"""
        if not self.procesos:
            print(f"{Color.AMARILLO}⚙️  No hay procesos en ejecución{Color.RESET}")
            return
        
        if args and args[0] == "-a":
            print(f"\n{Color.CYAN}{Color.NEGRITA}")
            self.linea_decorativa()
            print(f"{'PID':<8} {'NOMBRE':<20} {'ESTADO':<12} {'CPU':>5}   {'MEMORIA':>6}")
            self.linea_decorativa()
            print(Color.RESET)
            for proceso in self.procesos:
                print(f"  {proceso}")
            print(f"\n{Color.VERDE}Total: {len(self.procesos)} proceso(s){Color.RESET}")
            print(f"{Color.CYAN}")
            self.linea_decorativa()
            print(Color.RESET)
        else:
            print(f"\n{Color.AMARILLO}⚙️  Procesos:{Color.RESET}")
            for proceso in self.procesos:
                color_estado = Color.VERDE_B if proceso.estado == "running" else Color.ROJO
                print(f"  {Color.MAGENTA}{proceso.pid:<8}{Color.RESET} {Color.CYAN}{proceso.nombre:<20}{Color.RESET} {color_estado}{proceso.estado}{Color.RESET}")
            print()
    
    def status(self):
        """Muestra el estado general del sistema"""
        print(f"\n{Color.CYAN}{Color.NEGRITA}")
        print("╔══════════════════════════════════════════════════════════════════════╗")
        print("║                      ESTADO DEL SISTEMA                              ║")
        print("╚══════════════════════════════════════════════════════════════════════╝")
        print(Color.RESET)
        
        print(f"{Color.AMARILLO}📁 Archivos:{Color.RESET}   {Color.VERDE_B}{len(self.archivos)}{Color.RESET}")
        print(f"{Color.AMARILLO}⚙️  Procesos:{Color.RESET}   {Color.VERDE_B}{len(self.procesos)}{Color.RESET}")
        
        procesos_activos = sum(1 for p in self.procesos if p.estado == "running")
        procesos_detenidos = sum(1 for p in self.procesos if p.estado == "stopped")
        
        print(f"   {Color.CYAN}▸{Color.RESET} Activos:  {Color.VERDE_B}{procesos_activos}{Color.RESET}")
        print(f"   {Color.CYAN}▸{Color.RESET} Detenidos: {Color.ROJO}{procesos_detenidos}{Color.RESET}")
        
        tamaño_total = sum(a.tamaño for a in self.archivos)
        print(f"{Color.AMARILLO}💾 Espacio usado:{Color.RESET} {Color.VERDE_B}{tamaño_total} KB{Color.RESET}")
        print(f"{Color.AMARILLO}🕐 Fecha/Hora:{Color.RESET} {Color.BLANCO}{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}{Color.RESET}")
        
        print(f"\n{Color.CYAN}")
        self.linea_decorativa()
        print(Color.RESET)
    
    def about(self):
        """Información del sistema"""
        print(f"\n{Color.CYAN}{Color.NEGRITA}")
        print("╔══════════════════════════════════════════════════════════════════════╗")
        print("║                    INFORMACIÓN DEL SISTEMA                           ║")
        print("╚══════════════════════════════════════════════════════════════════════╝")
        print(Color.RESET)
        print(f"{Color.AMARILLO}Nombre:{Color.RESET}    {Color.CYAN}ParcerOS{Color.RESET}")
        print(f"{Color.AMARILLO}Versión:{Color.RESET}   {Color.VERDE_B}1.0.0{Color.RESET}")
        print(f"{Color.AMARILLO}Kernel:{Color.RESET}    {Color.BLANCO}Python Simulator{Color.RESET}")
        print(f"{Color.AMARILLO}Usuario:{Color.RESET}   {Color.MAGENTA}{self.usuario}{Color.RESET}")
        print(f"{Color.AMARILLO}Licencia:{Color.RESET}  {Color.BLANCO}MIT{Color.RESET}")
        print(f"\n{Color.CYAN}")
        self.linea_decorativa()
        print(Color.RESET)
    
    def ejecutar_comando(self, comando):
        """Procesa y ejecuta un comando"""
        if not comando.strip():
            return True
        
        partes = comando.strip().split()
        cmd = partes[0].lower()
        args = partes[1:]
        
        comandos = {
            'ayuda': lambda: self.help(),
            'limpiar': lambda: self.clear(),
            'crear': lambda: self.touch(args),
            'borrar': lambda: self.rm(args),
            'lista': lambda: self.ls(args),
            'correr': lambda: self.run(args),
            'dtner': lambda: self.stop(args),
            'kill': lambda: self.kill(args),
            'ps': lambda: self.ps(args),
            'estado': lambda: self.status(),
            'acerca': lambda: self.about(),
            'salir': lambda: False
        }
        
        if cmd in comandos:
            resultado = comandos[cmd]()
            return resultado if resultado is not None else True
        else:
            print(f"{Color.ROJO_B}❌ Comando '{Color.CYAN}{cmd}{Color.ROJO_B}' no reconocido.{Color.RESET} Escribe '{Color.CYAN}ayuda{Color.RESET}' para ver los comandos disponibles.")
            return True
    
    def iniciar(self):
        """Inicia la terminal"""
        self.clear()
        self.usuario = input(f"{Color.CYAN}Por favor ingrese su nombre de usuario 🙍‍♂️: {Color.RESET}")
        self.clear()
        self.banner_inicio()
        
        while True:
            try:
                comando = input(self.prompt())
                if not self.ejecutar_comando(comando):
                    print(f"\n{Color.AMARILLO}👋 Apagando sistema...{Color.RESET}")
                    time.sleep(0.5)
                    print(f"{Color.VERDE_B}Sistema apagado. ¡Hasta luego!{Color.RESET}\n")
                    break
            except KeyboardInterrupt:
                print(f"\n\n{Color.AMARILLO}⚠️  Usa '{Color.CYAN}salir{Color.AMARILLO}' para salir del sistema{Color.RESET}")
            except Exception as e:
                print(f"{Color.ROJO_B}❌ Error: {e}{Color.RESET}")