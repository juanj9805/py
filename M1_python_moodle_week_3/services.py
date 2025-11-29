from helpers import generate_ID ,str_input, int_input, float_input
import csv

# Product module

def agregar_producto (list_inventory):
    product_info = {
        "ID" : generate_ID(),
        "nombre" : str_input("Nombre del producto: "),
        "cantidad" : int_input("Cantidad del producto: "),
        "precio" : float_input("Precio del producto: "),
    }
    list_inventory.append(product_info)
    return product_info

def mostrar_inventario (list_inventory):
    return print(list_inventory)

def buscar_producto (list_inventory):
    search_product = str_input("Nombre del producto: ")
    for product in list_inventory:
        if product["nombre"] == search_product:
            print(f"Producto encontrado:\n{product}")
        return product

def actualizar_producto(list_inventory):
    product_found = buscar_producto(list_inventory)
    input_key_answer = str_input("Clave del producto: ")
    input_product_new_value = str_input("Nombre nuevo del producto: ")
    product_found[input_key_answer] = input_product_new_value   
    return product_found

def eliminar_producto (list_inventory):
    product_to_delete = str_input("Nombre del producto a eliminar")
    for product in list_inventory:    
        if product["nombre"] == product_to_delete:
            print(product_to_delete)
            list_inventory.remove(product)
    print(list_inventory)
    return product_to_delete

# Statistics module

def calcular_estadisticas (list_inventory):
    products_amount = 0
    price_all_prodcuts = 0
    product_more_expensive = 0
    product_major_stock = 0
    for product in list_inventory:
        products_amount += product["cantidad"]
        price_all_prodcuts += product["cantidad"] * product["precio"]
        if product["precio"] > product_more_expensive:
            product_more_expensive = product["precio"]        
        if product["cantidad"] > product_major_stock:
            product_major_stock = product["cantidad"] 
    return [products_amount,price_all_prodcuts,product_more_expensive,product_major_stock]

# csv

def read_csv_file(filename):
    with open(filename,"r") as file:
        lector = csv.reader(file)
        products_list = []
        for product in lector:
            product_info = {
                "ID" : product[0],
                "nombre" : product[1],
                "precio" : product[2],
                "cantidad" : product[3],
            }
            products_list.append(product_info)
    return products_list

def save_csv_products(filename, list_inventory):
    try:
        with open(filename, "w", newline="") as archivo:
            writer = csv.writer(archivo)
            writer.writerow(["ID", "nombre", "cantidad", "precio"])
            for product in list_inventory:
                writer.writerow([
                    product["ID"],
                    product["nombre"],
                    product["cantidad"],
                    product["precio"]
                ])
    except Exception:
        print("FAIL")
