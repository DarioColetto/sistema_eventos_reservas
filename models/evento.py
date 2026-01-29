class Evento:

    id= None    

    def __init__(self, nombre, fecha, cupo):

        self.nombre = nombre
        self.fecha = fecha
        self.cupo_maximo = cupo

    def __str__(self):
        return f"{self.id} - {self.nombre} - {self.fecha} - {self.cupo_maximo} "
    
  

