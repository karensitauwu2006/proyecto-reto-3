import json

PIEZAS_FILE_STR = "piezas.json"


def fn_LeerDatos_list():
    """lee el json y devuelve la lista de piezas (o None si algo falla)"""
    # intento leer el archivo json de las piezas
    try:
        # abro el archivo en modo lectura
        with open(PIEZAS_FILE_STR, "r", encoding="utf-8") as f:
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


def fn_GuardarDatos_bool(piezas_list):
    """guarda las piezas en el json y devuelve True si ha ido bien"""
    try:
        # abro el archivo en modo escritura (se borra lo que había y se guarda lo nuevo)
        with open(PIEZAS_FILE_STR, "w", encoding="utf-8") as f:
            # indent=4 para que quede ordenado y ensure_ascii=False para que salgan bien las tildes
            json.dump(piezas_list, f, indent=4, ensure_ascii=False)
        print("Información guardada.")
        return True
    except OSError as e:
        print("Error guardando los datos:", e)
        return False


def fn_BuscarId_dict(piezas_list, id_pieza_str):
    """busca una pieza por su id y la devuelve (o None si no está)"""
    # recorro todas las piezas una por una
    for pieza_dict in piezas_list:
        # si el id de la pieza coincide con el que busco, la devuelvo
        if pieza_dict.get("id") == id_pieza_str:
            return pieza_dict
    # si no la encuentro devuelvo None
    return None


def fn_AnadirPieza_none(piezas_list):
    """pide los datos de una nueva pieza y la guarda en la lista"""
    # pido el id de la pieza y quito espacios sobrantes
    id_pieza_str = input("ID de la pieza: ").strip()
    # recorro las piezas para comprobar que no exista ese id
    for pieza_dict in piezas_list:
        if str(pieza_dict["id"]).lower() == id_pieza_str.lower():
            print("Ya existe una pieza con ese ID")
            return
    # pido el nombre de la pieza
    nombre_str = input("Nombre de la pieza: ").strip()
     # intento convertir cantidad y precio a numeros
    try:
        cantidad_int = int(input("Cantidad: "))
        precio_float = float(input("Precio: "))
    except ValueError:
        print("Error: la cantidad y el precio deben ser numeros")
        return
    # creo el diccionario de la pieza y lo meto en la lista
    nueva_pieza_dict = {
        "id": id_pieza_str,
        "nombre": nombre_str,
        "cantidad": cantidad_int,
        "precio": precio_float,
    }
    piezas_list.append(nueva_pieza_dict)
    print("Pieza añadida correctamente")


def fn_MostrarPieza_none(pieza_dict):
    """muestra por pantalla los datos de una pieza"""
    if not pieza_dict:
        print("No hay datos de la pieza")
        return

     # imprimo los campos de la pieza de forma ordenada
    print("------------------------")
    print(f"ID: {pieza_dict['id']}")
    print(f"Nombre: {pieza_dict['nombre']}")
    print(f"Cantidad: {pieza_dict['cantidad']}")
    print(f"Precio: {pieza_dict['precio']} €")
    print("------------------------")


def fn_BuscarPieza_none(piezas_list):
    """busca piezas por id o por nombre y las muestra por pantalla"""
    # si no hay piezas en la lista aviso y salgo
    if not piezas_list:
        print("No hay piezas registradas")
        return

    # pido el texto a buscar en minusculas y preparo el indicador
    buscar_str = input("Introduce el ID o nombre a buscar: ").strip().lower()
    encontrada_bool = False

    for pieza_dict in piezas_list:
        if str(pieza_dict["id"]).lower() == buscar_str or buscar_str in pieza_dict["nombre"].lower():
            fn_MostrarPieza_none(pieza_dict)
            encontrada_bool = True
    # si no ha coincidido ninguna pieza muestro el aviso
    if not encontrada_bool:
        print("No se ha encontrado ninguna pieza")


def fn_MostrarPiezas_none(piezas_list):
    """
    Muestra por pantalla todas las piezas registradas.

    Si no hay piezas registradas, muestra un mensaje informativo.

    Args:
        piezas_list (list): Lista de piezas que se desean mostrar.

    Returns:
        None
    """
    if not piezas_list:
        print("No hay piezas registradas.")

    for pieza_dict in piezas_list:
        fn_MostrarPieza_none(pieza_dict)


def fn_BorrarPieza_none(piezas_list):
    """
    Elimina una pieza de la lista mediante su identificador.

    Solicita el ID de la pieza, comprueba su existencia y pide
    confirmación al usuario antes de eliminarla. Si la pieza no
    existe o el usuario cancela la operación, muestra un mensaje
    informativo.

    Args:
        piezas_list (list): Lista de piezas registradas.

    Returns:
        None
    """
    id_pieza_str = input("ID de la pieza: ").strip().upper()

    pieza_dict = fn_BuscarId_dict(piezas_list, id_pieza_str)

    if pieza_dict is None:
        print("La pieza no existe.")
        return

    if input("¿Eliminar " + pieza_dict["nombre"] + "? (s/n): ").lower() == "s":
        piezas_list.remove(pieza_dict)
        print("Pieza eliminada.")
    else:
        print("Operación cancelada.")


def fn_EditarPieza_none(piezas_list):
    """
    Elimina una pieza de la lista mediante su identificador.

    Solicita el ID de la pieza, comprueba su existencia y pide
    confirmación al usuario antes de eliminarla. Si la pieza no
    existe o el usuario cancela la operación, muestra un mensaje
    informativo.

    Args:
        piezas_list (list): Lista de piezas registradas.

    Returns:
        None
    """
    id_pieza_str = input("ID de la pieza: ").strip().upper()
    pieza_dict = fn_BuscarId_dict(piezas_list, id_pieza_str)

    if pieza_dict is None:
        print("La pieza no existe.")
        return

    fn_MostrarPieza_none(pieza_dict)

    print("1. Nombre y proceso")
    print("2. Calidad")
    print("3. Producción")
    print("4. Estación")

    opcion_str = input("¿Qué deseas editar?: ")

    match opcion_str:
        case "1":
            nombre_str = input("Nuevo nombre: ").strip()
            proceso_str = input("Nuevo proceso: ").strip()

            if "" in [nombre_str, proceso_str]:
                print("No puede haber campos vacíos.")
                return

            pieza_dict["nombre"] = nombre_str
            pieza_dict["proceso"] = proceso_str

        case "2":
            try:
                peso_int = int(input("Nuevo peso en gramos: "))
            except ValueError:
                print("Introduce un número entero.")
                return

            aptitud_str = input("Aptitud (apta/no apta): ").lower()
            marcaje_str = input("Marcaje (correcto/incorrecto): ").lower()

            if (
                peso_int <= 0
                or aptitud_str not in ["apta", "no apta"]
                or marcaje_str not in ["correcto", "incorrecto"]
            ):
                print("Datos de calidad incorrectos.")
                return

            pieza_dict["calidad"] = {
                "peso_g": peso_int,
                "aptitud": aptitud_str,
                "marcaje": marcaje_str
            }

        case "3":
            fecha_str = input("Nueva fecha: ").strip()
            hora_str = input("Nueva hora: ").strip()
            operador_str = input("Nuevo operador: ").strip()

            if "" in [fecha_str, hora_str, operador_str]:
                print("No puede haber campos vacíos.")
                return

            pieza_dict["produccion"] = {
                "fecha": fecha_str,
                "hora": hora_str,
                "operador": operador_str
            }

        case "4":
            nombre_str = input("Nueva estación: ").strip()
            estado_str = input("Estado (operativa/precaria/fuera de línea): ").lower()

            if nombre_str == "" or estado_str not in [
                "operativa",
                "precaria",
                "fuera de línea",
            ]:
                print("Datos de estación incorrectos.")
                return

            pieza_dict["estacion"] = {
                "nombre": nombre_str,
                "estado": estado_str
            }

        case _:
            print("Opción incorrecta.")
            return

    print("Pieza modificada correctamente.")


def fn_ResumenProduccion_none(piezas_list):
    """muestra un resumen de producción y control de calidad de las piezas"""
    aptas_set = set()
    marcadas_set = set()
    todas_set = set()
    operadores_dict = {}

    for pieza_dict in piezas_list:
        todas_set.add(pieza_dict["id"])

        if pieza_dict["calidad"]["aptitud"] == "apta":
            aptas_set.add(pieza_dict["id"])

        if pieza_dict["calidad"]["marcaje"] == "correcto":
            marcadas_set.add(pieza_dict["id"])

        operador_str = pieza_dict["produccion"]["operador"]
        operadores_dict[operador_str] = operadores_dict.get(operador_str, 0) + 1

    correctas_set = aptas_set.intersection(marcadas_set)
    pendientes_set = todas_set.difference(correctas_set)

    print("Total de piezas:", len(todas_set))
    print("Piezas que superan ambos controles:", len(correctas_set))
    print("Piezas que no superan ambos controles:", len(pendientes_set))

    for operador_str, cantidad_int in operadores_dict.items():
        print(operador_str, ":", cantidad_int, "piezas")


def fn_ExportarInforme_none(piezas_list):
    """exporta un informe detallado de las piezas al archivo informe.txt"""
    try:
        with open("informe.txt", "w", encoding="utf-8") as f:
            f.write("KBYTE SL - INFORME DE PRODUCCIÓN\n")
            f.write(f"Total de piezas: {len(piezas_list)}\n")

            for pieza_dict in piezas_list:
                f.write("--------------------------------\n")
                f.write(f"ID: {pieza_dict['id']}\n")
                f.write(f"Nombre: {pieza_dict['nombre']}\n")
                f.write(f"Proceso: {pieza_dict['proceso']}\n")
                f.write("Calidad:\n")

                for clave_str, valor in pieza_dict["calidad"].items():
                    f.write(f"  {clave_str}: {valor}\n")

                f.write("Producción:\n")

                for clave_str, valor in pieza_dict["produccion"].items():
                    f.write(f"  {clave_str}: {valor}\n")

                f.write("Estación:\n")

                for clave_str, valor in pieza_dict["estacion"].items():
                    f.write(f"  {clave_str}: {valor}\n")

            f.write("--------------------------------\n")

        print("Informe guardado en informe.txt.")

    except OSError as e:
        print("Error al exportar el informe:", e)


def fn_Cuestionario_none():
    """ejecuta un cuestionario sobre el control de piezas y muestra la nota final"""
    preguntas_list = [
        {
            "pregunta": "¿Debe ser único el ID de una pieza?",
            "respuesta": "s",
            "explicacion": "El ID identifica una pieza concreta.",
        },
        {
            "pregunta": "¿Puede estar operativa una estación fuera de línea?",
            "respuesta": "n",
            "explicacion": "Una estación fuera de línea no está operativa.",
        },
        {
            "pregunta": "¿Se debe registrar el operador?",
            "respuesta": "s",
            "explicacion": "Sirve para conocer quién realizó el registro.",
        },
    ]

    aciertos_int = 0

    for pregunta_dict in preguntas_list:
        print(pregunta_dict["pregunta"])
        respuesta_str = input("(s/n): ").lower()

        while respuesta_str not in ["s", "n"]:
            respuesta_str = input("Introduce s o n: ").lower()

        if respuesta_str == pregunta_dict["respuesta"]:
            print("Correcto.")
            aciertos_int += 1
        else:
            print("Incorrecto.", pregunta_dict["explicacion"])

    nota_float = aciertos_int * 10 / len(preguntas_list)
    print("Nota final:", round(nota_float, 2))


archivo_leido_list = fn_LeerDatos_list()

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

    opcion_str = input("Introduce una opción: ")

    match opcion_str:
        case "1":
            fn_AnadirPieza_none(archivo_leido_list)
        case "2":
            fn_BorrarPieza_none(archivo_leido_list)
        case "3":
            fn_BuscarPieza_none(archivo_leido_list)
        case "4":
            fn_EditarPieza_none(archivo_leido_list)
        case "5":
            fn_MostrarPiezas_none(archivo_leido_list)
        case "6":
            if fn_GuardarDatos_bool(archivo_leido_list):
                print("Hasta luego.")
                break
        case "7":
            fn_ResumenProduccion_none(archivo_leido_list)
        case "8":
            fn_ExportarInforme_none(archivo_leido_list)
        case "9":
            fn_Cuestionario_none()
        case _:
            print("Esa no es una opción válida.")
