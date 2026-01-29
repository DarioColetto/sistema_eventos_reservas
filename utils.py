from datetime import date, datetime

def nombre_evento_validator(nombre:str):
    nombre.strip()
    sin_espacios = nombre != ""
    longitud = 2 <= len(nombre) <= 30
    return sin_espacios and longitud



def date_validator(fecha:str):

    try:                                    # 01/02/3026 = ['01', '02', '2026']
        day, month, year = map(int, fecha.split('/'))
        #Compara fechas
        fecha_evento = datetime(year, month, day)
        fecha_actual = datetime.now() #TODO validar fecha no mayor a 5 anios
        return fecha_evento >= fecha_actual
    except (ValueError, TypeError):
        return False

    
    
def cupo_validator(cupo) -> bool:
    try:
        cupo = int(cupo)
        return cupo > 0  #TODO cupo minimo > 10 ???
    except (ValueError, TypeError):
        return False



if __name__ == "__main__":
    print(cupo_validator('-1'))
    print(nombre_evento_validator(""))    
       