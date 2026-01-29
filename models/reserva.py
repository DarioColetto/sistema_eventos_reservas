# reserva.py
class Reserva:
    
    id = None
    
    def __init__(self, evento_id, nombre_cliente, email, cantidad):
        self.evento_id = evento_id
        self.nombre_cliente = nombre_cliente
        self.email = email
        self.cantidad = cantidad
    
    def __str__(self):
        return f"{self.id} - Evento ID: {self.evento_id} - Cliente: {self.nombre_cliente} - Email: {self.email} - Cantidad: {self.cantidad}"