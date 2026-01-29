from models.evento import Evento
from models.reserva import Reserva

eventos = [
    Evento("Rock", "02/04/2026", 300),
    Evento("Jazz", "05/04/2026", 200),
    Evento("DJ", "02/06/2026", 1000)
]

# asignar IDs manualmente
eventos[0].id = 1
eventos[1].id = 2
eventos[2].id = 3


reservas = [
    Reserva(1, "Juan Pérez", "juan@email.com", 2),
    Reserva(1, "María García", "maria@email.com", 1),
    Reserva(2, "Carlos López", "carlos@email.com", 3)
]

reservas[0].id = 1
reservas[1].id = 2
reservas[2].id = 3