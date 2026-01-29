import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))


from messeges import Message
from utils import date_validator , nombre_evento_validator, cupo_validator
from service.eventoService import EventoService 

class MenuEvento:

    def main(self):

        opciones = ['Crear Evento', 'Listar Eventos', 'Actualizar Eventos', "Eliminar Evento" , 'Salir']
        
        print("** Menu Principal **")
        for i in range(len(opciones)):
            print( f"{i + 1}:{opciones[i]}")

        try:     
        
            opcion = int(input( Message().input('Elige una opcion: ') ))  
            
            print("\033c", end="")
            match opcion:
                case 1:
                    self.menu_crear_evento()
                case 2:
                    EventoService.listar_eventos()
                case 3:
                    self.menu_actualizar_evento()
                case 4: 
                    EventoService.eliminar_evento()    
                case 5:
                    self.salir()
                case _:
                    print("\033c", end="")    #TODO separar codio repetido en una nueva funcion
                    print( Message().error("Opcion invalida. Intenta de nuevo."))
                    self.main()
                            

        except ValueError:
            print("\033c", end="")
            print('\033[31m' + "Opcion invalida. Intenta de nuevo." + '\033[0m')
            self.main()            
        
        

    def menu_crear_evento(self):

        print(Message().title("Nuevo evento:"))

        nombre = self.set_name()
        fecha = self.set_date()
        cupo = self.set_cupo_maximo()

        opcion = input("Confirmar crear evento(y) | volver (any key)")
        match opcion:
            case "y":        
        
                EventoService.crear_evento(nombre, fecha, cupo)
                print('Evento creado')
                return True
            
            case _:
                self.main()
        
        

    def menu_actualizar_evento(self):
        

        EventoService.listar_eventos()
        id = int(input("Id del evento a actualizar: "))

        evento = EventoService.buscar_por_id(id)

        campo = int(input("Campo a actualizar 1) nombre, 2) fecha, 3) cupo: "))

        match campo:
            case 1:
                evento.nombre = input("Nuevo nombre: ")
            case 2:
                evento.fecha = input("Nueva fecha: ")
            case 3:
                evento.cupo_maximo = input("Nuevo cupo: ")
            case _:
                print(Message().error("Campo inválido"))


    def menu_eliminar_evento(self):
        print(Message.title("Eliminar Evento"))
        EventoService.listar_eventos()
        id = int(input("Ingrese Id del evento a eliminar: "))
        EventoService.eliminar_evento(id)
        print(Message().ok("Evento eliminado"))


    def salir(self):
        r = input(Message().warning("Desea volver? y/"))
        if r != 'y' :
            return True


    #TODO  implementar raise exection y try catch en las validaciones. 
    def set_att(self, input_msj, validator, error_msj):
        while True:
            res = input(input_msj)
            if  validator(res):
                    return res
            else:
                print("\033c", end="")
                print(Message().error(error_msj))  

            
    def set_name(self):
        return self.set_att('Nombre de evento: ', nombre_evento_validator, "La longitud de nombre debe ser mayor a 2 caracteres")        

      
    def set_date(self):
        return self.set_att('Fecha: ', date_validator, "Fecha invalida")
        

    def set_cupo_maximo(self):
        return self.set_att('Cupo maximo: ', cupo_validator, "Error de ingreso de cupo")        




if __name__ =="__main__":
    MenuEvento().menu_crear_evento()