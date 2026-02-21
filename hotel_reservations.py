"""Sistema de Reservas de Hotel."""

import json
import os


class Utilidades:
    """Utilidades para manejar archivos."""

    @staticmethod
    def cargar_datos(archivo):
        """Cargar datos en archivo JSON."""
        if not os.path.exists(archivo):
            return []
        try:
            with open(archivo, 'r', encoding='utf-8') as arch:
                return json.load(arch)
        except json.JSONDecodeError:
            print(f"El archivo {archivo} contiene datos invalidos")
            return []
        except OSError as error:
            return f"Error {error} al leer el archivo {archivo}"

    @staticmethod
    def guardar_datos(archivo, datos):
        "Guardar datos en archivo JSON."
        try:
            with open(archivo, 'w', encoding='utf-8') as arch:
                json.dump(datos, arch, indent=4)
        except OSError as error:
            print(f"Error {error} al leer el archivo {archivo}")


class Hotel:
    """Administración de Hoteles."""
    archivo = 'hoteles.json'

    def __init__(self, id_hotel, nombre, ciudad, cuartos):
        self.id_hotel = id_hotel
        self.nombre = nombre
        self.ciudad = ciudad
        self.cuartos = cuartos

    def diccionario(self):
        """Convertir instancia a diccionario."""
        return self.__dict__

    @classmethod
    def crear_hotel(cls, id_hotel, nombre, ciudad, cuartos):
        """Crear un hotel."""
        hoteles = Utilidades.cargar_datos(cls.archivo)
        if any(h['id_hotel'] == id_hotel for h in hoteles):
            print(f"El ID {id_hotel} ya existe.")
            return None

        nuevo_hotel = cls(id_hotel, nombre, ciudad, cuartos)
        hoteles.append(nuevo_hotel.diccionario())
        Utilidades.guardar_datos(cls.archivo, hoteles)
        print(f"Hotel {id_hotel} ha sido creado.")
        return nuevo_hotel

    @classmethod
    def borrar_hotel(cls, id_hotel):
        """Eliminar un hotel."""
        hoteles = Utilidades.cargar_datos(cls.archivo)
        cantidad_inicial = len(hoteles)
        hoteles = [h for h in hoteles if h['id_hotel'] != id_hotel]

        if len(hoteles) < cantidad_inicial:
            Utilidades.guardar_datos(cls.archivo, hoteles)
            print(f"El hotel {id_hotel} ha sido eliminado.")
        else:
            print(f"El hotel {id_hotel} no ha sido encontrado "
                  f"para elimimarlo.")

    @classmethod
    def mostrar_info_hotel(cls, id_hotel):
        """Mostrar información del hotel."""
        hoteles = Utilidades.cargar_datos(cls.archivo)
        for hotel in hoteles:
            if hotel['id_hotel'] == id_hotel:
                print(f"Mostrando información de hotel {id_hotel}")
                return hotel
        print(f"Hotel {id_hotel} no encontrado.")
        return None

    @classmethod
    def modificar_info_hotel(cls, id_hotel, **kwargs):
        """Modificar la información de un hotel existente."""
        hoteles = Utilidades.cargar_datos(cls.archivo)
        encontrado = False
        for hotel in hoteles:
            if hotel['id_hotel'] == id_hotel:
                hotel.update(kwargs)
                encontrado = True
                break
        if encontrado:
            Utilidades.guardar_datos(cls.archivo, hoteles)
            print(f"El Hotel {id_hotel} ha sido modificado.")
        else:
            print(f"Hotel {id_hotel} no encontrado para modificar.")


class Reservacion:
    """Manejo de reservaciones."""
    archivo = 'reservaciones.json'

    def __init__(self, id_reservacion, id_cliente, id_hotel):
        self.id_reservacion = id_reservacion
        self.id_cliente = id_cliente
        self.id_hotel = id_hotel

    def diccionario(self):
        """Convertir instancia a diccionario"""
        return self.__dict__

    @classmethod
    def crear_reservacion(cls, id_reservacion, id_cliente, id_hotel):
        """Crear una reservación"""
        reservaciones = Utilidades.cargar_datos(cls.archivo)
        if any(res['id_reservacion'] == id_reservacion
                for res in reservaciones):
            print(f"La reservación {id_reservacion} ya existe.")
            return None
        nueva_reservacion = cls(id_reservacion, id_cliente, id_hotel)
        reservaciones.append(nueva_reservacion.diccionario())
        Utilidades.guardar_datos(cls.archivo, reservaciones)
        print(f"La reservación {id_reservacion} ha sido creada.")
        return nueva_reservacion

    @classmethod
    def cancelar_reservacion(cls, id_reservacion):
        """Cancelar una reservación"""
        reservaciones = Utilidades.cargar_datos(cls.archivo)
        cancelacion = None
        for res in reservaciones:
            if res['id_reservacion'] == id_reservacion:
                cancelacion = res
                break
        if cancelacion:
            reservaciones.remove(cancelacion)
            Utilidades.guardar_datos(cls.archivo, reservaciones)
            print(f"La reservación {id_reservacion} ha sido cancelada.")
        else:
            print(f"Reservacion {id_reservacion} no encontrada.")


class Cliente:
    """Manejo de clientes"""
    archivo = 'clientes.json'

    def __init__(self, id_cliente, nombre, telefono):
        self.id_cliente = id_cliente
        self.nombre = nombre
        self.telefono = telefono

    def diccionario(self):
        """Convertir instancia a diccionario"""
        return self.__dict__

    @classmethod
    def crear_cliente(cls, id_cliente, nombre, telefono):
        """Crear un cliente."""
        clientes = Utilidades.cargar_datos(cls.archivo)
        if any(c['id_cliente'] == id_cliente for c in clientes):
            print(f"El cliente {id_cliente} ya existe.")
            return None
        nuevo_cliente = cls(id_cliente, nombre, telefono)
        clientes.append(nuevo_cliente.diccionario())
        Utilidades.guardar_datos(cls.archivo, clientes)
        print(f"El cliente {id_cliente} ha sido creado.")
        return nuevo_cliente

    @classmethod
    def borrar_cliente(cls, id_cliente):
        """Eliminar un cliente."""
        clientes = Utilidades.cargar_datos(cls.archivo)
        cantidad = len(clientes)
        clientes = [c for c in clientes if c['id_cliente'] != id_cliente]
        if len(clientes) < cantidad:
            Utilidades.guardar_datos(cls.archivo, clientes)
            print(f"El cliente {id_cliente} ha sido eliminado.")
        else:
            print(f"Cliente {id_cliente} no encontrado para eliminar.")

    @classmethod
    def mostrar_info_cliente(cls, id_cliente):
        """Mostrar información del cliente"""
        clientes = Utilidades.cargar_datos(cls.archivo)
        for cliente in clientes:
            if cliente['id_cliente'] == id_cliente:
                print(f"Mostrando información del cliente {id_cliente}.")
                return cliente
        print(f"Cliente {id_cliente} no encontrado.")
        return None

    @classmethod
    def modificar_info_cliente(cls, id_cliente, **kwargs):
        """Modificar datos del cliente."""
        clientes = Utilidades.cargar_datos(cls.archivo)
        encontrado = False
        for cliente in clientes:
            if cliente['id_cliente'] == id_cliente:
                cliente.update(kwargs)
                encontrado = True
                break
        if encontrado:
            Utilidades.guardar_datos(cls.archivo, clientes)
            print(f"El cliente {id_cliente} ha sido modificado.")
        else:
            print(f"Cliente {id_cliente} no encontrado para modificar.")
