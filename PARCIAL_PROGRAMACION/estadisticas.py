def total_productos(inventario: dict) -> int:
    """
    Calcula la cantidad total de productos distintos registrados.

    args:
        inventario (dict): El diccionario general del inventario.

    returns:
        int: Cantidad de productos.
    """

    contador = 0
    
    for codigo in inventario:
        contador += 1
    return contador


def valor_total_inventario(inventario: dict) -> float:
    """
    Calcula el valor monetario total sumando el precio por el stock de cada producto.

    args:
        inventario (dict): El diccionario general del inventario

    returns:
        float: Valor total acumulado del inventario.
    """

    total = 0.0

    for codigo in inventario:
        prod = inventario[codigo]
        total += (prod["precio"] * prod["stock"])
    return total


def precio_promedio_productos(inventario: dict) -> float:
    """
    Calcula el precio promedio de todos los productos del catalogo.

    args:
        inventario (dict): El diccionario general del inventario.

    returns:
        float: Precio promedio o 0.0 si esta vacio.
    """

    cantidad = total_productos(inventario)

    if cantidad == 0:
        return 0.0
    
    suma_precios = 0.0
    for codigo in inventario:
        suma_precios += inventario[codigo]["precio"]

    return suma_precios / cantidad


def producto_mas_caro(inventario: dict) -> str:
    """ 
    Busca de forma manual el nombre del producto con el precio mas alto.

    args:
        inventario (dict): El diccionario general del inventario.

    returns:
        str: Nombre del producto mas caro o un aviso si esta vacio."
    """

    if len(inventario) == 0:
        return "No hay productos."
    
    precio_maximo = -1.0
    nombre_mas_caro = ""

    for codigo in inventario:
        prod = inventario[codigo]
        if prod["precio"] > precio_maximo:
            precio_maximo = prod["precio"]
            nombre_mas_caro = prod["nombre"]

    return nombre_mas_caro


def producto_con_mayor_stock(inventario: dict) -> str:
    """
    Determina que producto posee el volumen de unidades fisicas mas alto en el almacen.

    args:
        inventario (dict): El diccionario general del inventario.

    returns:
        str: Nombre del producto con mayor stock.
    """

    if len(inventario) == 0:
        return "No hay productos. "
    
    stock_maximo = -1
    nombre_mayor_stock = ""

    for codigo in inventario:
        prod = inventario[codigo]
        if prod["stock"] > stock_maximo:
            stock_maximo = prod["stock"]
            nombre_mayor_stock = prod["nombre"]

    return nombre_mayor_stock


def cantidad_sin_stock(inventario: dict) -> int:
    """
    Cuenta cuantos productos tienen actualmente stock igual a 0.

    args:
        inventario (dict): El diccionario general del inventario.

    returns:
        int: Cantidad de productos sin unidades.
    """

    contador = 0
    
    for codigo in inventario:
        if inventario[codigo]["stock"] == 0:
            contador += 1
    return contador


def cantidad_stock_bajo(inventario: dict) -> int:
    """
    Cuenta cuantos productos estasn en estado critico de stock (menor o igual al minimo).

    args:
        inventario (dict): El diccionario general del inventario.
    
    returns:
        int: Cantidad de productos sin unidades.
    """

    contador = 0
    for codigo in inventario:
        prod = inventario[codigo]
        if prod["stock"] <= prod["stock_minimo"]:
            contador += 1
    return contador


def cantidad_por_categoria(inventario: dict, categoria: str) -> int:
    """ 
    Cuenta cuantos productos pertenecen a una categoria especifica pasada por parametro.

    args:
        inventario(dict): El diccionario general del inventario.
        categoria (str): La categoria a contar.
        
    returns:
        int: Cantidad de productos en esa categoria.
    """

    contador = 0
    for codigo in inventario:
        if inventario[codigo]["categoria"] == categoria:
            contador += 1
    return contador


def porcentaje_stock_bajo(inventario: dict) -> float:
    """
    Calcula que porcentaje representan los productos con stock bajo sobre el total general.

    args:
        inventario (dict): El diccionario general del inventario.

    returns:
        float: El porcentaje calculado (de 0.0 a 100.0)
    """

    total = total_productos(inventario)
    if total == 0:
        return 0.0
    
    bajos = cantidad_stock_bajo(inventario)
    return (bajos / total) * 100.0


