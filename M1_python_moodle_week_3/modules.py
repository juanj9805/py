from services import agregar_producto,mostrar_inventario,buscar_producto,actualizar_producto,eliminar_producto, calcular_estadisticas, read_csv_file, save_csv_products
from helpers import  products_options, statistics_options, csv_options, str_input

def prodcuts_module (list_inventory):
    follow = True
    while follow:
        principal_choice = products_options()
        if principal_choice == 1:
            agregar_producto(list_inventory)
        elif principal_choice == 2:
            mostrar_inventario(list_inventory)
        elif principal_choice == 3:
            buscar_producto(list_inventory)
        elif principal_choice == 4:
            actualizar_producto(list_inventory)
        elif principal_choice == 5:
            eliminar_producto(list_inventory)
        elif principal_choice == 7:
            follow = False

def statistics_module(list_inventory):
    statistics_data = calcular_estadisticas(list_inventory)
    follow = True
    while follow:
        choice = statistics_options()
        if choice == 1:
            print(statistics_data[0])
        elif choice == 2:
            print(statistics_data[1])
        elif choice == 3:
            print(statistics_data[2])
        elif choice == 4:
            print(statistics_data[3])
        elif choice == 5:
            follow = False
        elif principal_choice == 7:
            follow = False

def csv_module (list_inventory):
    follow = True
    while follow:
        choice = csv_options()
        if choice == 1:
            save_csv_products(filename,list_inventory)
        elif choice == 2:
            path = str_input("Enter your path here: ")
            print(read_csv_file(path))
        elif choice == 3:
            follow = False

