import json


def fn_leer_datos_list():
    pass


def fn_guardar_datos_bool(piezas):
    pass


def fn_buscar_id_dict(piezas, id_pieza):
    pass


def fn_anadir_pieza_none(piezas):
    pass


def fn_mostrar_pieza_none(pieza):
    pass


def fn_buscar_pieza_none(piezas):
    pass


def fn_mostrar_piezas_none(piezas):
    pass


def fn_borrar_pieza_none(piezas):
    pass


def fn_editar_pieza_none(piezas):
    pass


def fn_resumen_produccion_none(piezas):
    pass


def fn_exportar_informe_none(piezas):
    pass


def fn_cuestionario_none():
    pass


archivo_leido_list = fn_leer_datos_list()

while archivo_leido_list is not None:
    print("\nKBYTE SL - CONTROL DE PIEZAS")
    print("1. Añadir pieza")
    print("2. Borrar pieza")
    print("3. Buscar pieza")
    print("4. Editar pieza")
    print("5. Mostrar todas las piezas")
    print("6. Guardar y salir")
    print("7. Resumen de producción")
    print("8. Exportar informe")
    print("9. Cuestionario")

    opcion = input("Introduce una opción: ")

    match opcion:
        case "1":
            fn_anadir_pieza_none(archivo_leido_list)
        case "2":
            fn_borrar_pieza_none(archivo_leido_list)
        case "3":
            fn_buscar_pieza_none(archivo_leido_list)
        case "4":
            fn_editar_pieza_none(archivo_leido_list)
        case "5":
            fn_mostrar_piezas_none(archivo_leido_list)
        case "6":
            if fn_guardar_datos_bool(archivo_leido_list):
                print("Hasta luego.")
                break
        case "7":
            fn_resumen_produccion_none(archivo_leido_list)
        case "8":
            fn_exportar_informe_none(archivo_leido_list)
        case "9":
            fn_cuestionario_none()
        case _:
            print("Esa no es una opción válida.")