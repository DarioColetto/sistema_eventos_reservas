import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))

from menu_evento import MenuEvento
from menu_reserva import MenuReserva

class Main:
    
    def run(self):
        while True:
            print("\n=== SISTEMA DE GESTIÓN DE EVENTOS ===")
            print("1. Menú de Eventos")
            print("2. Menú de Reservas")
            print("3. Salir")
            
            try:
                opcion = input("\nSeleccione una opción: ")
                
                match opcion:
                    case '1':
                        print("\033c", end="")
                        MenuEvento().main()
                    case '2':
                        print("\033c", end="")
                        MenuReserva().main()
                    case '3':
                        print("\n¡Gracias por usar el sistema!")
                        break
                    case _:
                        print("\033c", end="")
                        print("Opción inválida. Intente de nuevo.")
            
            except Exception as e:
                print(f"Error: {str(e)}")
                input("Presione Enter para continuar...")
                print("\033c", end="")


if __name__ == "__main__":
    app = Main()
    app.run()