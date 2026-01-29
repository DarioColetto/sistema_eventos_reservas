# reservaService.py
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

from db.fakeDb import reservas, eventos
from models.reserva import Reserva
from service.service import Service

class ReservaService(Service):
    
    database = reservas
    
    @classmethod
    def crear_reserva(cls, evento_id, nombre_cliente, email, cantidad):
        # Verificar que el evento existe
        evento = None
        for e in eventos:
            if e.id == evento_id:
                evento = e
                break
        
        if not evento:
            raise Exception("Evento no encontrado")
        
        # Verificar cupos disponibles
        reservas_existentes = sum(r.cantidad for r in cls.database if r.evento_id == evento_id)
        if reservas_existentes + cantidad > evento.cupo_maximo:
            raise Exception("No hay suficientes cupos disponibles")
        
        reserva = Reserva(evento_id, nombre_cliente, email, cantidad)
        cls().crear(reserva)
        return reserva
    
    @classmethod
    def listar_reservas(cls):
        cls().listar()
    
    @classmethod
    def buscar_por_id(cls, id: int) -> Reserva:
        index = cls().get_index_by_id(id)
        return cls.database[index]
    
    @classmethod
    def eliminar_reserva(cls, id: int):
        cls().eliminar(id)
    
    @classmethod
    def listar_reservas_por_evento(cls, evento_id: int):
        reservas_evento = [r for r in cls.database if r.evento_id == evento_id]
        if not reservas_evento:
            print("No hay reservas para este evento")
        else:
            for reserva in reservas_evento:
                print(reserva)