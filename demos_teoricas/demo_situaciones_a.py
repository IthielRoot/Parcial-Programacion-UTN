

def demostracion_situacion_1_matriz() -> None:
    """ 
    Demuestra la situacion 1 representando una agenda semanal organizada 
    en dias y horarios mediante una matriz construida con diccionarios anidados.

    args:
        None

    returns:
        None
    """
    print("\n--- SITUACIÓN 1: Agenda Semanal (Matriz bidimensional) ---")
    
    agenda_semanal = {
        "Lunes": {"09:00": "Disponible", "10:00": "Turno Ocupado"},
        "Martes": {"09:00": "Turno Ocupado", "10:00": "Disponible"}
    }
    dia = "Lunes"
    hora = "10:00"
    print(f"Consultando estado para el {dia} a las {hora}: {agenda_semanal[dia][hora]}")


def demostracion_situacion_2_tupla() -> None:
    """ 
    Demuestra la situacion 2 resguardando la informacion fija de un medico 
    mediante una tupla para garantizar su inmutabilidad en memoria.

    args:
        None

    returns:
        None
    """
    print("\n--- SITUACIÓN 2: Informacion Fija de un Medico (Tupla) ---")
    medico_datos = (14522, "Dr. Meloni", "Pediatria")
    print(f"Medico resguardado de forma segura: {medico_datos}")
    print(f"Acceso directo por indice (Especialidad): {medico_datos[2]}")
    


def demostracion_situacion_3_set() -> None:
    """ 
    Demuestra la situacion 3 evitando el ingreso de pacientes duplicados 
    mediante el uso de un conjunto (set).

    args:
        None

    returns:
        None
    """
    print("\n--- SITUACIÓN 3: Evitar Pacientes Duplicados (Conjunto) ---")
    pacientes_unicos = set()
    pacientes_unicos.add("33444555")
    pacientes_unicos.add("33444555") 
    print(f"Conjunto final de DNI (autofiltrado): {pacientes_unicos}")


def demostracion_situacion_4_dict() -> None:
    """ 
    Demuestra la situacion 4 buscando un paciente de forma inmediata 
    por su DNI mediante el uso de un diccionario de clave-valor.

    args:
        None

    returns:
        None
    """
    print("\n--- SITUACIÓN 4: Busqueda Rapida por DNI (Diccionario) ---")
    pacientes_db = {
        "33444555": {"nombre": "Ithiel Ruiz", "cobertura": "OSDE"},
        "44555666": {"nombre": "Juan Perez", "cobertura": "PAMI"}
    }
    dni_busqueda = "33444555"
    print(f"Resultado directo en tiempo constante para DNI {dni_busqueda}: {pacientes_db[dni_busqueda]['nombre']}")


def demostracion_situacion_5_mapeo() -> None:
    """ 
    Demuestra la situacion 5 relacionando cada especialidad con todos los medicos 
    que pertenecen a ella mediante un diccionario de colecciones.

    args:
        None

    returns:
        None
    """
    print("\n--- SITUACIÓN 5: Especialidad y sus Medicos (Mapeo uno a muchos) ---")
    especialidades_db = {
        "Pediatria": ("Dr. Meloni", "Dra. Gomez"),
        "Cardiologia": ("Dr. Zotti",)
    }
    print(f"Medicos pertenecientes a Pediatria: {especialidades_db['Pediatria']}")


def demostracion_situacion_6_lista() -> None:
    """ 
    Demuestra la situacion 6 conservando todos los turnos registrados 
    respetando de manera estricta el orden cronologico de insercion usando una lista.

    args:
        None

    returns:
        None
    """
    print("\n--- SITUACIÓN 6: Historial de Turnos Cronologico (Lista) ---")
    historial_turnos = [
        {"hora": "09:00", "paciente": "Ithiel Ruiz"},
        {"hora": "09:30", "paciente": "Juan Perez"}
    ]
    print(f"Primer turno cronologico recibido: {historial_turnos[0]}")


def demostracion_situacion_7_set_dias() -> None:
    """ 
    Demuestra la situacion 7 representando los dias de atencion disponibles 
    evitando repeticiones mediante un conjunto (set).

    args:
        None

    returns:
        None
    """
    print("\n--- SITUACIÓN 7: Dias de Atencion Unicos (Conjunto) ---")
    dias_atencion = set()
    dias_atencion.add("Lunes")
    dias_atencion.add("Lunes")
    print(f"Dias de atencion unicos almacenados: {dias_atencion}")


def demostracion_situacion_8_json() -> None:
    """ 
    Demuestra la situacion 8 logrando la persistencia permanente de los datos 
    del sistema en un archivo externo plano con formato JSON.

    args:
        None

    returns:
        None
    """
    print("\n--- SITUACIÓN 8: Persistencia de Datos (Archivo JSON) ---")
    import json
    datos_ejemplo = {"estado_sistema": "Guardado Exitoso"}
    
    with open("backup_turnos_demo.json", "w") as archivo:
        json.dump(datos_ejemplo, archivo)
    print("Estado de la memoria RAM respaldado correctamente en archivo secundario.")


if __name__ == "__main__":
    print("====================================================")
    print(" EJECUCIÓN DEL SCRIPT TEÓRICO: SITUACIONES 1 A 8 ")
    print("====================================================")
    demostracion_situacion_1_matriz()
    demostracion_situacion_2_tupla()
    demostracion_situacion_3_set()
    demostracion_situacion_4_dict()
    demostracion_situacion_5_mapeo()
    demostracion_situacion_6_lista()
    demostracion_situacion_7_set_dias()
    demostracion_situacion_8_json()