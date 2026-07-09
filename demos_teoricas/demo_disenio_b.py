# demos_teoricas/demo_diseño_b.py

def demostracion_problema_listas_paralelas() -> None:
    """
    Muestra graficamente el peligro de usar listas paralelas independientes.

    args:
        None

    returns:
        None
    """
    print("--- ❌ EL PROBLEMA: 4 Listas Independientes ---")
    
    lista_nombres = ["Ithiel Ruiz", "Juan Perez"]
    lista_dni = ["33444555", "44555666"]
    lista_coberturas = ["OSDE", "PAMI"]
    lista_edades = [21, 72]

    lista_dni.pop(0) 

    print("¡CORRUPCIÓN DE DATOS!")
    print(f"Nombre en índice 0: {lista_nombres[0]}")
    print(f"DNI en índice 0 (Ahora es el de Juan!): {lista_dni[0]}")
    print(f"Edad en índice 0: {lista_edades[0]}")
    print("-> Resultado: Los datos se desfasaron y el sistema quedó corrupto.")


def demostracion_solucion_diccionario() -> None:
    """
    Muestra la solucion profesional unificando los datos en un Diccionario.

    args:
        None

    returns:
        None
    """
    print("\n---  LA SOLUCIÓN: Diccionario Estructurado ---")
    
    pacientes_db = {
        "33444555": {
            "nombre": "Ithiel Ruiz",
            "cobertura": "OSDE",
            "edad": 21
        },
        "44555666": {
            "nombre": "Juan Perez",
            "cobertura": "PAMI",
            "edad": 72
        }
    }

    dni_busqueda = "33444555"
    print(f"Búsqueda segura del paciente {dni_busqueda}: {pacientes_db[dni_busqueda]['nombre']}")


if __name__ == "__main__":
    print("=== EJECUCIÓN PARTE B: ANÁLISIS DE DISEÑO ===")
    demostracion_problema_listas_paralelas()
    demostracion_solucion_diccionario()