
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))

from models.reserva import Reserva
from messeges import Message
from service.reservaService import ReservaService
from service.eventoService import EventoService
from utils import nombre_evento_validator, cupo_validator
import re

class MenuReserva:
    
    def __init__(self):
        pass
    
    def main(self):
        opciones = ['Crear Reserva', 'Listar Reservas', 'Eliminar Reserva', 'Ver Reservas por Evento', 'Volver al Menú Principal']
        
        print("** Menú de Reservas **")
        for i in range(len(opciones)):
            print(f"{i + 1}: {opciones[i]}")
        
        try:
            opcion = int(input(Message().input('Elige una opción: ')))
            
            print("\033c", end="")
            match opcion:
                case 1:
                    self.menu_crear_reserva()
                case 2:
                    ReservaService.listar_reservas()
                    input("\nPresione Enter para continuar...")
                    print("\033c", end="")
                    self.main()
                case 3:
                    self.menu_eliminar_reserva()
                case 4:
                    self.menu_reservas_por_evento()
                case 5:
                    return  # Volver al menú principal
                case _:
                    print("\033c", end="")
                    print(Message().error("Opción inválida. Intenta de nuevo."))
                    self.main()
        
        except ValueError:
            print("\033c", end="")
            print(Message().error("Opción inválida. Intenta de nuevo."))
            self.main()
    
    def menu_crear_reserva(self):
        print(Message().title("Nueva Reserva:"))
        
        # Mostrar eventos disponibles
        print("\nEventos disponibles:")
        EventoService.listar_eventos()
        
        try:
            evento_id = int(input("\nID del evento: "))
            
            # Verificar que el evento existe
            evento = EventoService.buscar_por_id(evento_id)
            
            # Obtener datos del cliente
            nombre_cliente = self.set_nombre_cliente()
            email = self.set_email()
            cantidad = self.set_cantidad()
            
            print(f"\nResumen:")
            print(f"Evento: {evento.nombre}")
            print(f"Fecha: {evento.fecha}")
            print(f"Cliente: {nombre_cliente}")
            print(f"Email: {email}")
            print(f"Cantidad: {cantidad}")
            
            confirmar = input("\nConfirmar reserva (y/n): ").lower()
            if confirmar == 'y':
                try:
                    reserva = ReservaService.crear_reserva(evento_id, nombre_cliente, email, cantidad)
                    print(Message().ok(f"Reserva creada exitosamente! ID: {reserva.id}"))
                except Exception as e:
                    print(Message().error(f"Error: {str(e)}"))
            else:
                print("Reserva cancelada")
        
        except Exception as e:
            print(Message().error(f"Error: {str(e)}"))
        
        input("\nPresione Enter para continuar...")
        print("\033c", end="")
        self.main()
    
    def menu_eliminar_reserva(self):
        print(Message().title("Eliminar Reserva"))
        ReservaService.listar_reservas()
        
        try:
            id = int(input("\nID de la reserva a eliminar: "))
            
            confirmar = input("¿Está seguro? (y/n): ").lower()
            if confirmar == 'y':
                ReservaService.eliminar_reserva(id)
                print(Message().ok("Reserva eliminada exitosamente"))
            else:
                print("Operación cancelada")
        
        except Exception as e:
            print(Message().error(f"Error: {str(e)}"))
        
        input("\nPresione Enter para continuar...")
        print("\033c", end="")
        self.main()
    
    def menu_reservas_por_evento(self):
        print(Message().title("Reservas por Evento"))
        
        # Mostrar eventos
        EventoService.listar_eventos()
        
        try:
            evento_id = int(input("\nID del evento: "))
            print(f"\nReservas para el evento ID {evento_id}:")
            ReservaService.listar_reservas_por_evento(evento_id)
        
        except Exception as e:
            print(Message().error(f"Error: {str(e)}"))
        
        input("\nPresione Enter para continuar...")
        print("\033c", end="")
        self.main()
    
    def set_nombre_cliente(self):
        while True:
            nombre = input("Nombre del cliente: ").strip()
            if nombre_evento_validator(nombre):
                return nombre
            print(Message().error("El nombre debe tener entre 2 y 30 caracteres"))
    
    def set_email(self):
        while True:
            email = input("Email del cliente: ").strip()
            if self.validar_email(email):
                return email
            print(Message().error("Email inválido"))
    
    def set_cantidad(self):
        while True:
            cantidad = input("Cantidad de entradas: ")
            if cupo_validator(cantidad):
                return int(cantidad)
            print(Message().error("Cantidad inválida"))
    
    def validar_email(self, email):
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None


if __name__ == "__main__":
    MenuReserva().main()