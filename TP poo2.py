class Curso:
    def __init__(self, nombre, nivel, docente):
        self.nombre = nombre
        self.nivel = nivel
        self.docente = docente

    def iniciar_clase(self):
        print(f"La clase de {self.nombre} ha comenzado.")

    def terminar_trimestre(self):
        print(f"El trimestre de {self.nombre} ha finalizado.")




class Computadora:
    def __init__(self, marca, ram, estado):
        self.marca = marca
        self.ram = ram
        self.estado = estado  #encendido o apagado

    def encender(self):
        self.estado = "encendida"
        print("La computadora se ha encendido.")

    def instalar_programa(self, programa):
        print(f"Instalando {programa} en la computadora {self.marca}.")




class TelefonoMovil:
    def __init__(self, bateria, sistema_operativo, numero):
        self.bateria = bateria
        self.sistema_operativo = sistema_operativo
        self.numero = numero

    def llamar(self, destino):
        print(f"Llamando desde {self.numero} a {destino}...")

    def enviar_mensaje(self, texto):
        print(f"Mensaje enviado: {texto}")




class Profesor:
    def __init__(self, nombre, materia, antiguedad):
        self.nombre = nombre
        self.materia = materia
        self.antiguedad = antiguedad

    def calificar_trabajo(self, alumno, nota):
        print(f"{self.nombre} calificó a {alumno} con un {nota}.")

    def dar_clase(self):
        print(f"El profesor {self.nombre} está dando clase de {self.materia}.")




class Cancion:
    def __init__(self, titulo, artista, duracion):
        self.titulo = titulo
        self.artista = artista
        self.duracion = duracion

    def reproducir(self):
        print(f"Reproduciendo '{self.titulo}' de {self.artista}.")

    def pausar(self):
        print(f"La canción '{self.titulo}' ha sido pausada.")




class ListaDeCompras:
    def __init__(self, nombre):
        self.nombre = nombre
        self.productos = []

    def agregar_producto(self, nombre_producto):
        self.productos.append(nombre_producto)
        print(f"Producto '{nombre_producto}' agregado a la lista.")

    def ver_productos(self):
        print("Productos en la lista:")
        for p in self.productos:
            print("-", p)




class EstanteDeLibros:
    def __init__(self, capacidad_maxima):
        self.capacidad_maxima = capacidad_maxima
        self.libros = []

    def prestar_libro(self, titulo):
        if titulo in self.libros:
            self.libros.remove(titulo)
            print(f"El libro '{titulo}' ha sido prestado.")
        else:
            print(f"El libro '{titulo}' no está disponible.")

    def verificar_disponibilidad(self, titulo):
        return titulo in self.libros
    



class BilleteraElectronica:
    def __init__(self, usuario, saldo, moneda):
        self.usuario = usuario
        self.saldo = saldo
        self.moneda = moneda

    def transferir(self, monto):
        if monto <= self.saldo:
            self.saldo -= monto
            print(f"Transferencia de {monto} {self.moneda} realizada.")
        else:
            print("Saldo insuficiente.")

    def recibir_pago(self, monto):
        self.saldo += monto
        print(f"Se recibieron {monto} {self.moneda}. Nuevo saldo: {self.saldo}")




class HistorialMedico:
    def __init__(self, paciente, grupo_sanguineo, alergias):
        self.paciente = paciente
        self.grupo_sanguineo = grupo_sanguineo
        self.alergias = alergias  #lista de alergias

    def agregar_diagnostico(self, descripcion):
        print(f"Nuevo diagnóstico agregado para {self.paciente}: {descripcion}")

    def mostrar_alergias(self):
        print(f"Alergias de {self.paciente}:")
        for alergia in self.alergias:
            print("-", alergia)
