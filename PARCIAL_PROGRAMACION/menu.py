from validaciones import es_numero_entero
from productos import (
    registrar_producto,
    listar_productos,
    buscar_producto,
    buscar_por_categoria,
    modificar_producto,
    eliminar_producto
)
from estadisticas import (
    total_productos,
    valor_total_inventario,
    precio_promedio_productos,
    producto_mas_caro,
    producto_con_mayor_stock,
    cantidad_sin_stock,
    cantidad_stock_bajo,
    cantidad_por_categoria,
    porcentaje_stock_bajo
)


def mostrar_menu_principal() -> None:
    """ 
    Muestra en pantalla el menu principal con todas las opciones disponibles.

    args:
        None

    returns:
        None
    """
    print("\n========================================")
    print(" SISTEMA DE GESTION INVENTARIO UTN ")
    print(" =========================================")
    print("1. Registrar producto (Alta)")
    print("2. Listar todos los productos")
    print("3. Buscar producto por codigo")
    print("4. Filtrar productos por categoria")
    print("5. Modificar producto")
    print("6. Eliminar producto (Baja)")
    print("7. Ver panel de metricas e informes")
    print("8. Salir del sistema.")
    print("========================================")


def mostrar_submenu_estadisticas(inventario: dict) -> None:
    """ 
    Muestra el panel secundario de metricas calculadas en tiempo real.

    args:
        inventario (dict): El diccionario general del inventario.

    returns:
        None
    """
    print("\n--- PANEL DE METRICAS E INFORMES --- ")
    print(f"a. Cantidad total de productos distintos: {total_productos(inventario)}")
    print(f"b. Valor total del inventario: ${valor_total_inventario(inventario):.2f}")
    print(f"c. Precio promedio de los productos: ${precio_promedio_productos(inventario):.2f}")
    print(f"d. Producto mas caro: {producto_mas_caro(inventario)}")
    print(f"e. Producto con mayor stock: {producto_con_mayor_stock(inventario)}")
    print(f"f. Cantidad de productos SIN STOCK: {cantidad_sin_stock(inventario)}")
    print(f"g. Cantidad de productos con STOCK BAJO: {cantidad_stock_bajo(inventario)}")

    cat = input("h. Ingrese categoria para contar sus productos: ")
    print(f" -> Cantidad en '{cat}': {cantidad_por_categoria(inventario, cat)} ")

    print(f"i. Porcentaje de productos con stock bajo: {porcentaje_stock_bajo(inventario):.2f}%")
    input("\nPresione ENTER para regresar al menu principal...")


def ejecutar_sistema(inventario: dict) -> None:
    """ 
    Controla el bucle principal de la aplicacion, direccionando el flujo 
    segun la opcion que elija el usuario.

    args:
        inventario (dict): El diccionario de datos cargado desde el archivo JSON.

    returns:
        None
    """
    interrumpir = False

    while not interrumpir:
        mostrar_menu_principal()
        
        entrada = input("Seleccione una opcion (1-8): ")
        
        if es_numero_entero(entrada):
            opcion = int(entrada)
        else:
            opcion = -1

        if opcion == 1:
            registrar_producto(inventario)
        elif opcion == 2:
            listar_productos(inventario)
        elif opcion == 3:
            buscar_producto(inventario)
        elif opcion == 4:
            buscar_por_categoria(inventario)
        elif opcion == 5:
            modificar_producto(inventario)
        elif opcion == 6:
            eliminar_producto(inventario)
        elif opcion == 7:
            if len(inventario) == 0:
                print("No hay metricas disponibles porque el inventario esta vacio.")
            else:
                mostrar_submenu_estadisticas(inventario)
        elif opcion == 8:
            print("\nMuchas gracias por utilizar el sistema! Guardando y cerrando...")
            interrumpir = True
        else:
            print("Error: Opcion invalida. Elija un numero del 1 al 8 porfavor.")
        

def iniciar_sistema() -> None:
    """ 
    Punto de arranque delegado por main.py. Inicializa la carga de datos de 
    persistencia y arranca el bucle del menu.

    args:
        None

    returns:
        None
    """
    from archivos import cargar_datos

    inventario = cargar_datos()
    ejecutar_sistema(inventario)