from validaciones import pedir_nombre, pedir_precio, pedir_stock
from archivos import guardar_datos

def registrar_producto(inventario: dict) -> None:
    """ 
    Registra un nuevo producto en el inventario solicitando los datos al usuario, 
    validandolos y asegurando que el codigo sea unico. Al finalizar guarda los cambios.

    args:
        inventario (dict): El diccionario general del inventario donde se agregará el producto.

    returns:
        None
    """
    print("\n--- Registrar Producto ---")
    codigo = input("Ingrese el codigo unico del producto: ")

    while codigo in inventario:
        print("Error: El codigo ya existe en el inventario. Porfavor intente con otro. ")
        codigo = input("Ingrese el codigo unico del producto: ")

    nombre = pedir_nombre()
    categoria = input("Ingrese la categoria: ")
    precio = pedir_precio()
    stock = pedir_stock("Ingrese el stock disponible: ")
    stock_minimo = pedir_stock("Ingrese el stock minimo: ")
    proveedor = input("Ingrese el nombre del proveedor: ")

    nuevo_producto = {
        "nombre": nombre,
        "categoria": categoria,
        "precio": precio,
        "stock": stock,
        "stock_minimo": stock_minimo,
        "proveedor": proveedor
    }

    inventario[codigo] = nuevo_producto
    guardar_datos(inventario)
    print("Producto registrado con exito y guardado!")


def listar_productos(inventario: dict) -> None:
    """ 
    Muestra en la pantalla la totalidad de los productos registrados con su 
    formato correspondiente y su estado de stock calculado dinamicamente.

    args:
        inventario (dict): El diccionario general del inventario a recorrer y listar.

    returns:
        None
    """
    print("\n--- Listado de productos ---")

    if len(inventario) == 0:
        print("No hay productos registrados. ")
        return
    
    for codigo in inventario:
        prod = inventario[codigo]
        stock = prod["stock"]
        stock_min = prod["stock_minimo"]

        if stock == 0:
            estado = "Sin stock."
        elif stock <= stock_min:
            estado = "Stock bajo."
        else:
            estado = "Stock normal."

        print(f"Codigo: {codigo}")
        print(f"Nombre: {prod['nombre']}")
        print(f"Categoria: {prod['categoria']}")
        print(f"Precio: ${prod['precio']}")
        print(f"Stock: {stock}")
        print(f"Stock minimo: {stock_min}")
        print(f"Proveedor: {prod['proveedor']}")
        print(f"Estado: {estado}")
        print("-" * 30)


def buscar_producto(inventario: dict) -> None:
    """ 
    Busca un producto especifico mediante su codigo unico y muestra su informacion.

    args:
        inventario (dict): El diccionario general del inventario donde se realizará la búsqueda.

    returns:
        None
    """
    print("\n--- Buscar Producto ---")
    codigo = input("Ingrese el codigo del producto a buscar: ")

    if codigo in inventario:
        prod = inventario[codigo]
        print(f"\nProducto encontrado! ")
        print(f"Codigo: {codigo}")
        print(f"Nombre: {prod['nombre']}")
        print(f"Categoria: {prod['categoria']}")
        print(f"Precio: ${prod['precio']}")
        print(f"Stock: {prod['stock']}")
        print(f"Stock minimo: {prod['stock_minimo']}")
        print(f"Proveedor: {prod['proveedor']}")
    else:
        print("Error: El producto no fue encontrado.")


def buscar_por_categoria(inventario: dict) -> None:
    """ 
    Filtra y muestra todos los productos que pertenezcan a una categoria ingresada.

    args:
        inventario (dict): El diccionario general del inventario a filtrar.

    returns:
        None
    """
    print("\n--- Buscar por categoria ---")
    categoria_buscada = input("Ingrese la categoria a filtrar: ")
    encontrados = 0

    for codigo in inventario:
        if inventario[codigo]["categoria"] == categoria_buscada:
            prod = inventario[codigo]
            print(f"Codigo: {codigo} | Nombre: {prod['nombre']} | Stock: {prod['stock']}")
            encontrados += 1
    
    if encontrados == 0:
        print(f"No existen productos registrados para la categoria: '{categoria_buscada}'")


def modificar_producto(inventario: dict) -> None:
    """ 
    Permite modificar los atributos (texto y numericos) de un producto existente.

    args:
        inventario (dict): El diccionario general del inventario que contiene el producto a modificar.

    returns:
        None
    """
    print("\n--- Modificar producto ---")
    codigo = input("Ingrese el codigo del producto a modificar: ")

    if codigo not in inventario:
        print("Error: El producto no existe. ")
        return
    
    print("Para texto: deje vacio y presione ENTER si no desea modificar el campo.")
    prod = inventario[codigo]

    nuevo_nombre = input(f"Nombre actual ({prod['nombre']}): ")
    if len(nuevo_nombre) > 0:
        prod["nombre"] = nuevo_nombre

    nueva_cat = input(f"Categoria actual ({prod['categoria']}): ")
    if len(nueva_cat) > 0:
        prod["categoria"] = nueva_cat

    nuevo_prov = input(f"Proveedor actual ({prod['proveedor']}): ")
    if len(nuevo_prov) > 0:
        prod["proveedor"] = nuevo_prov

    cambiar_precio = input("¿Desea modificar el precio? (s/n): ")
    if cambiar_precio == "s" or cambiar_precio == "S":
        prod["precio"] = pedir_precio()

    cambiar_stock = input("¿Desea modificar el stock disponible? (s/n): ")
    if cambiar_stock == "s" or cambiar_stock == "S":
        prod["stock"] = pedir_stock("Ingrese el nuevo stock disponible: ")

    cambiar_min = input("¿Desea modificar el stock minimo? (s/n): ")
    if cambiar_min == "s" or cambiar_min == "S":
        prod["stock_minimo"] = pedir_stock("Ingrese el nuevo stock minimo: ")

    guardar_datos(inventario)
    print("Producto modificado y guardado con exito!")


def eliminar_producto(inventario: dict) -> None:
    """ 
    Elimina el producto del inventario mediante su codigo previa confirmacion explicita.

    args:
        inventario (dict): El diccionario general del inventario del cual se removerá el producto.

    returns:
        None
    """
    print("\n--- Eliminar producto ---")
    codigo = input("Ingrese el codigo del producto a eliminar: ")

    if codigo not in inventario:
        print("Error: El producto no fue encontrado. ")
        return
    
    confirmacion = input(f"Esta seguro de que desea eliminar '{inventario[codigo]['nombre']}'? (s/n): ")
    if confirmacion == "s" or confirmacion == "S":
        del inventario[codigo]
        guardar_datos(inventario)
        print("Producto eliminado correctamente. ")
    else:
        print("Operacion cancelada. ")