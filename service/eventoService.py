import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

from db.fakeDb import eventos
from models.evento import Evento
from service.service import Service  #FAKE DATABASE

class EventoService(Service):

    database = eventos

    @classmethod                          # @Decorador   dotar de funcionalidad extra a una funcion/clase
    def crear_evento(cls, nombre, fecha, cupo):
        evento = Evento(nombre, fecha, cupo)
        cls().crear(evento)
    
    @classmethod
    def listar_eventos(cls):
        cls().listar()

    @classmethod
    def buscar_por_id(cls, id: int) -> Evento:
        index = cls().get_index_by_id(id)
        return cls.database[index]

    @classmethod
    def eliminar_evento(cls, id: int):
        cls().eliminar(id)

