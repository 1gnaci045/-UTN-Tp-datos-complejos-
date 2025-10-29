import archivos_tp_ma as archivo

bandera:bool=True
while bandera:   
    print("----------------------------------------")
    print('''
            MENU DE GESTION DE PRODUCTOS
            1) Mostrar productos
            2) Agregar productos
            3) buscar productos
            4) SALIR  ''' )
    print("-----------------------------------------")
    opcion_menu:str=input("ingrese la opcion de desea realizar: ")
    match opcion_menu:
        case "1":
            archivo.mostrar_productos()
        case "2":
            archivo.agregar_producto()
        case "3":
            archivo.buscar_producto()
        case "4": 
            print("CERRANDO PROGRAMA.............")
            bandera=False
        case _:
            print("la opcion no es valida")