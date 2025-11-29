from data import list_inventory
from helpers import  principal_menu_input
from modules import prodcuts_module, statistics_module, csv_module

follow = True
while follow:
    principal_choice = principal_menu_input()
    if principal_choice == 1:
        prodcuts_module(list_inventory)
    elif principal_choice == 2:
        statistics_module(list_inventory)
    elif principal_choice == 3:
        csv_module(list_inventory)