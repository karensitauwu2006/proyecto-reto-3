import json

PIEZAS_FILE = "piezas.json"


def fn_leer_datos_list():
    """lee el json y devuelve la lista de piezas (o None si algo falla)"""
    # intento leer el archivo json de las piezas
    try:
        # abro el archivo en modo lectura
        with open(PIEZAS_FILE, "r", encoding="utf-8") as f:
            datos = json.load(f)
            # compruebo que lo que hay dentro es una lista
            if isinstance(datos, list):
                return datos
            print("El JSON debe contener una lista.")

    # si no existe el archivo, devuelvo una lista vacía para empezar de cero
    except FileNotFoundError:
        print("El archivo no existe. Se creará uno nuevo.")
        return []
    # si el json está mal escrito
    except json.JSONDecodeError:
        print("El archivo JSON está corrupto.")
    # cualquier otro error al leer el archivo
    except OSError as e:
        print("Error leyendo el archivo:", e)

    # si algo ha fallado devuelvo None
    return None


def fn_guardar_datos_bool(piezas):
    """guarda las piezas en el json y devuelve True si ha ido bien"""
    try:
        # abro el archivo en modo escritura (se borra lo que había y se guarda lo nuevo)
        with open(PIEZAS_FILE, "w", encoding="utf-8") as f:
            # indent=4 para que quede ordenado y ensure_ascii=False para que salgan bien las tildes
            json.dump(piezas, f, indent=4, ensure_ascii=False)
        print("Información guardada.")
        return True
    except OSError as e:
        print("Error guardando los datos:", e)
        return False


def fn_buscar_id_dict(piezas, id_pieza):
    """busca una pieza por su id y la devuelve (o None si no está)"""
    # recorro todas las piezas una por una
    for pieza in piezas:
        # si el id de la pieza coincide con el que busco, la devuelvo
        if pieza.get("id") == id_pieza:
            return pieza
    # si no la encuentro devuelvo None
    return None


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