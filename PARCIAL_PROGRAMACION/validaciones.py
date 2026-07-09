def es_cadena_vacia(texto: str) -> bool:
    """ 
    Valida si una cadena esta completamente vacia o si solo contiene espacios en blanco, 
    recorriendola caracter por caracter.

    args:
        texto (str): La cadena de caracteres a validar.

    returns:
        bool: True si la cadena esta vacia o solo tiene espacios, False en caso contrario.
    """
    if len(texto) == 0:
        return True
    
    cantidad_espacios = 0
    for i in range(len(texto)):
        if texto[i] == " ":
            cantidad_espacios += 1

    return cantidad_espacios == len(texto)


def es_numero_entero(cadena: str) -> bool:
    """ 
    Valida si una cadena de texto representa un numero entero positivo carácter por carácter.

    args:
        cadena (str): El string que se desea verificar.

    returns:
        bool: True si todos los caracteres son digitos, False en caso contrario.
    """
    if es_cadena_vacia(cadena):
        return False
    
    digitos_validos = "0123456789"
    for i in range(len(cadena)):
        if cadena[i] not in digitos_validos:
            return False
        
    return True


def es_numero_flotante(cadena: str) -> bool:
    """
    Valida si una cadena de texto representa un numero flotante positivo 
    permitiendo un unico punto decimal.

    args:
        cadena (str): El string que se desea verificar.

    returns:
        bool: True si representa un flotante valido y positivo, False en caso contrario.
    """
    if es_cadena_vacia(cadena):
        return False
    
    digitos_validos = "0123456789"
    puntos = 0

    for i in range(len(cadena)):
        caracter = cadena[i]
        if caracter == ".":
            puntos += 1
        elif caracter not in digitos_validos:
            return False
        
    return puntos <= 1


def validar_precio(precio: float) -> bool:
    """ 
    Valida que el precio sea mayor a 0.

    args:
        precio (float): El precio numérico a validar.

    returns:
        bool: True si el precio es mayor a 0, False si no.
    """
    return precio > 0


def pedir_precio() -> float:
    """ 
    Pide un precio resguardando la conversion de tipos mediante filtros previos.

    args:
        None

    returns:
        float: El precio valido ingresado por el usuario.
    """
    precio_valido = False
    entrada = ""

    while not precio_valido:
        entrada = input("Ingrese el precio del producto: ")
        
        if es_numero_flotante(entrada):
            precio_transformado = float(entrada)
            precio_valido = validar_precio(precio_transformado)
        else:
            precio_valido = False

        if not precio_valido:
            print("Error: El precio debe ser un número mayor a 0. Intente de nuevo.")

    return float(entrada)


def validar_stock(stock: int) -> bool:
    """ 
    Valida que el stock sea mayor o igual a 0.

    args:
        stock (int): Cantidad de unidades del producto.

    returns:
        bool: True si el stock es valido, False en caso contrario.
    """
    return stock >= 0


def pedir_stock(mensaje: str) -> int:
    """ 
    Pide un stock usando el mensaje recibido por argumento y filtrando el input.

    args:
        mensaje (str): El texto informativo que se le muestra al usuario por consola.

    returns:
        int: El numero de stock entero y valido.
    """
    stock_valido = False
    entrada = ""

    while not stock_valido:
        entrada = input(mensaje)
        
        if es_numero_entero(entrada):
            stock_transformado = int(entrada)
            stock_valido = validar_stock(stock_transformado)
        else:
            stock_valido = False

        if not stock_valido:
            print("Error: El stock no puede ser negativo ni contener letras. Intente de nuevo.")

    return int(entrada)


def pedir_nombre() -> str:
    """ 
    Solicita el nombre garantizando de forma iterativa que no este vacio.

    args:
        None

    returns:
        str: El nombre del producto validado.
    """
    nombre = input("Ingrese el nombre de un producto: ")
    
    while es_cadena_vacia(nombre):
        print("Error: El nombre no puede estar vacio. Intente de nuevo.")
        nombre = input("Ingrese el nombre del producto: ")
        
    return nombre