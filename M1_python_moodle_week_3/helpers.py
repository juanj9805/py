import uuid

def principal_menu_input () :
    answer_principal_menu = int(input(
    "Elige un modulo: \n"
    "1- Modulo de productos: \n"
    "2- Modulo de estadisticas: \n"
    "3- Modulo CSV: \n"
    "4- Salir: \n"
    ))
    return answer_principal_menu

def products_options () :
    user_choice = int(input(
        "Elige una opcion: \n"
        f"1- agregar producto: \n"
        f"2- mostrar inventario de los productos: \n"
        f"3- buscar producto: \n"
        f"4- actualizar producto stock: \n"
        f"5- eliminar productoSalir: \n"
        f"6- Salir: \n"
        ))
    return user_choice

def statistics_options () :
    user_choice = int(input(
        "Elige una opcion: \n"
        f"1- Mostrar unidades totales: \n"
        f"2- Mostrar valor total de los productos: \n"
        f"3- Mostrar el producto mas caro : \n"
        f"4- Mostrar producto con mayor stock: \n"
        f"5- Salir: \n"
        ))
    return user_choice

def csv_options () :
    user_choice = int(input(
        "Elige una opcion: \n"
        f"1- Guardar CSV: \n"
        f"2- Cargar CSV: \n"
        f"3- Salir: \n"
        ))
    return user_choice


def str_input(msg):
    text = input(msg).strip()
    return text.lower()

def int_input(msg):
    while True:
            value = input(msg)
            if value.isdigit():
                return int(value)
            else:
                print("Please enter a valid number.")

def float_input(msg):
    while True:
        try:
            return float(input(msg))
        except ValueError:
            print("Please enter a valid number.")

def generate_ID () : 
    return str(uuid.uuid4())
