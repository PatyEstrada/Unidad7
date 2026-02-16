from abc import ABC, abstractmethod
import os

numeroUsuarios = 0
numeroProductos = 0
numeroFacturas = 0

categorias = {"Verduras", "Leches", "Carnes", "Bebidas", "Detergentes", "Belleza"}

class Usuario:
    def __init__(self, nombres, apellidos, contrasena, rol="cliente"):
        global numeroUsuarios
        numeroUsuarios += 1
        self.__id = numeroUsuarios
        self.__nombres = nombres
        self.__apellidos = apellidos
        self.__password = contrasena
        self.__rol = rol
        self.__username = self.generar_username()
        self.__primer_login = True 

    #getters
    def get_nombres(self):
        return self.__nombres
    
    def get_apellidos(self):
        return self.__apellidos
    
    def get_password(self):
        return self.__password
    
    def get_rol(self):
        return self.__rol
    
    def get_username(self):
        return self.__username
    
    #setters
    def set_nombre(self, nombre):
        self.__nombres = nombre

    def set_apellidos(self, apellidos):
        self.__apellidos = apellidos

    def to_text(self):
        return f"{self.get_username()},{self.get_nombres()},{self.get_apellidos()},{self.get_password()},{self.get_rol()}"

    def __str__(self):
        return (f"Nombre_usuario: {self.get_username} Nombre: {self.get_nombres()}\nApellidos:{self.get_apellidos()}\npassword: ******** \trol: {self.get_rol()}")
    
    def generar_username(self):
        partes = self.__apellidos.split()
        siglas_apellidos = "".join([apellido[0].upper() for apellido in partes])
        return f"{siglas_apellidos}{self.__id}" 

    def verificar_password(self, password):
        return self.__password == password

    def cambiar_password(self, nueva_password):
        self.__password = nueva_password
        self.__primer_login = False
        print("✅ Contraseña actualizada correctamente.")

    def es_primer_login(self):
        return self.__primer_login


class Producto:
    def __init__(self, nombre, categoria, precio=0.0, cantidad_stock=0):
        global numeroProductos
        numeroProductos =+ 1
        self.__id = numeroProductos
        self.__nombre = nombre
        if precio > 0.0:
            self.__precio = float(precio)
        if cantidad_stock >= 0:   
            self.__stock = int(cantidad_stock)
        if categoria in categorias:
            self.__categoria = categoria

    #getters
    def getNombre(self):
        return self.__nombre
    
    def getCategoria(self):
        return self.__categoria
    
    def getPrecio(self):
        return self.__precio
    
    def getCantidadStock(self):
        return self.__cantidad_stock
    
    def getId(self):
        return self.__id
    
class items_Factura:
    def __init__(self, id_factura, producto, cantidad, precio_unitario=0.0):
        self.__id_factura = id_factura
        self.__nombre_producto = producto
        self.__cantidad = int(cantidad)
        self.__precio = float(precio_unitario)
        self.__subtotal = self.__cantidad * self.__precio

    #getters
    def getId(self):
        return self.__id_factura
    
    def getNombreProducto(self):
        return self.__nombre_producto
    
    def getCantidad(self):
        return self.__cantidad
    
    def getPrecio(self):
        return self.__precio
    
    def getSubTotal(self):
        return self.__subtotal
    
    
class Factura:  
    def __init__(self, fecha, lista_items, total=0.0):
        global numeroFacturas
        numeroFacturas += 1
        self.__id = numeroFacturas
        self.__lista_items = list(lista_items)

    def getId(self):
        return self.__id
    
    def getListaItems(self):
        return self.__lista_items
    
class sistema:
    def __init__(self, archivo="usuarios_challenge2.txt"):
        self.archivo = archivo
        if not os.path.isfile(self.archivo):
            open(self.archivo, "w").close()  # crea el archivo si no existe

    def registrar_usuario(self):
        identificacion = input("Identificación: ")

        if self.buscar_usuario(identificacion):
            print("El usuario ya existe.")
            return

        nombre = input("Nombre: ")
        apellidos = input("Apellidos: ")
        password = input("Contraseña: ")
        rol = input("Rol: CLIENTE/ADMINISTRADOR: ")
        if rol not in ["CLIENTE", "ADMINISTRADOR"]:
            rol = "CLIENTE"
        nuevo = Usuario(nombre, apellidos, password, rol)

        with open(self.archivo, "a", encoding="utf-8") as file:
            file.write(nuevo.to_text() + "\n")

        print("Usuario registrado correctamente.")

    def buscar_usuario(self, nombre_usuario):
        with open(self.archivo, "r", encoding="utf-8") as file:
            for linea in file:
                datos = linea.strip().split(",")
                if datos[0] == nombre_usuario:
                    return datos  # retorna lista [nombre_usuario, nombre, apellidos, password, rol]
        return None

    def iniciar_sesion(self):
        nombre_usuario = input("Nombre_usuario: ")
        password = input("Contraseña: ")

        datos = self.buscar_usuario(nombre_usuario)

        if datos and datos[3] == password:
            print("Inicio de sesión exitoso.")
            usuario_obj = Usuario(datos[1], datos[2], datos[3], datos[4])
            #si el usuario es Cliente
            if usuario_obj.get_rol() == "CLIENTE":
                while usuario_obj.es_primer_login():
                    nuevo_password = input("Digite un nuevo password:")
                    usuario_obj.cambiar_password(nuevo_password)
                self.menu_usuario(usuario_obj)
        else:
            print("Credenciales incorrectas.")

    def menu_usuario(self, usuario_obj):
        while True:
            print("\n1. Comprar")
            print("2. Ver facturas pasadas")
            print("3. Actualizar mis datos")
            print("4. Cerrar sesión")

            opcion = input("Seleccione una opción: ")

            if opcion == "1":
                print("Compra")

            elif opcion == "2":
                print("Ver facturas pasadas")

            elif opcion == "3":
                print("Actualización de datos")
                opcion = 0
                while 0 < opcion <= 3:
                    opcion = int(input("Que dato quiere cambiar: 1: Nombre, 2: Apellidos, 3: Password"))
                
                match opcion:
                    case 1:
                        nombre1 = input("Digite el nombre: ")
                        usuario_obj.setNombre(nombre1)
                    case 2:
                        apellido1 = input("Digite el apellido: ")
                        usuario_obj.setApellidos(apellido1)
                    case 3:
                        passw = input("Digite nuevo password: ")
                        usuario_obj.cambiar_password(passw)
      
            elif opcion == "4":
                print("Sesión cerrada.")
                break
            else:
                print("Opción inválida.")

cl1=Usuario("Patricia","Estrada","0000")
print(cl1)