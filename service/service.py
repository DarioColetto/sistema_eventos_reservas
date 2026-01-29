import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

from models.evento import Evento
from models.reserva import Reserva
from db.fakeDb import eventos , reservas #FAKE DATABASE

class Service:

    database = []

    def get_last_id(self):
        if not self.database:
            return 0
        return self.database[-1].id

    def crear(self, objeto):
        objeto.id = self.get_last_id() + 1
        self.database.append(objeto)

    def get_index_by_id(self, id: int) -> int:
        for index, obj in enumerate(self.database):
            if obj.id == id:
                return index
        raise Exception("Elemento no encontrado")

    def eliminar(self, id: int):
        index = self.get_index_by_id(id)
        del self.database[index]

    def listar(self):
        for obj in self.database:
            print(obj)





