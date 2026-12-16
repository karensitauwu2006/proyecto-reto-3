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
    id_pieza = input("ID de la pieza: ").strip()
    for pieza in piezas:
        if str(pieza["id"]).lower() == id_pieza.lower():
            print("Ya existe una pieza con ese ID")
            return
    nombre = input("Nombre de la pieza: ").strip()
    try:
        cantidad = int(input("Cantidad: "))
        precio = float(input("Precio: "))
    except ValueError:
        print("Error: la cantidad y el precio deben ser numeros")
        return
    nueva_pieza = {
        "id": id_pieza,
        "nombre": nombre,
        "cantidad": cantidad,
        "precio": precio,
    }
    piezas.append(nueva_pieza)
    print("Pieza añadida correctamente")

def fn_mostrar_pieza_none(pieza):
    if not pieza:
        print("No hay datos de la pieza")
        return

    print("------------------------")
    print(f"ID: {pieza['id']}")
    print(f"Nombre: {pieza['nombre']}")
    print(f"Cantidad: {pieza['cantidad']}")
    print(f"Precio: {pieza['precio']} €")
    print("------------------------")

def fn_buscar_pieza_none(piezas):
    if not piezas:
        print("No hay piezas registradas")
        return

    buscar = input("Introduce el ID o nombre a buscar: ").strip().lower()
    encontrada = False

    for pieza in piezas:
        if str(pieza["id"]).lower() == buscar or buscar in pieza["nombre"].lower():
            fn_mostrar_pieza_none(pieza)
            encontrada = True

    if not encontrada:
        print("No se ha encontrado ninguna pieza")

def fn_mostrar_piezas_none(piezas):
    """
    Muestra por pantalla todas las piezas registradas.

    Si no hay piezas registradas, muestra un mensaje informativo.

    Args:
        piezas (list): Lista de piezas que se desean mostrar.

    Returns:
        None
    """
    if not piezas:
        print("No hay piezas registradas.")

    for pieza in piezas:
        fn_mostrar_pieza_none(pieza)



def fn_borrar_pieza_none(piezas):
    """
    Elimina una pieza de la lista mediante su identificador.

    Solicita el ID de la pieza, comprueba su existencia y pide
    confirmación al usuario antes de eliminarla. Si la pieza no
    existe o el usuario cancela la operación, muestra un mensaje
    informativo.

    Args:
        piezas (list): Lista de piezas registradas.

    Returns:
        None
    """
    id_pieza = input("ID de la pieza: ").strip().upper()

    pieza = fn_buscar_id_dict(piezas, id_pieza)

    if pieza is None:
        print("La pieza no existe.")
        return

    if input("¿Eliminar " + pieza["nombre"] + "? (s/n): ").lower() == "s":
        piezas.remove(pieza)
        print("Pieza eliminada.")
    else:
        print("Operación cancelada.")


def fn_editar_pieza_none(piezas):
    """
    Elimina una pieza de la lista mediante su identificador.

    Solicita el ID de la pieza, comprueba su existencia y pide
    confirmación al usuario antes de eliminarla. Si la pieza no
    existe o el usuario cancela la operación, muestra un mensaje
    informativo.

    Args:
        piezas (list): Lista de piezas registradas.

    Returns:
        None
    """
    id_pieza = input("ID de la pieza: ").strip().upper()
    pieza = fn_buscar_id_dict(piezas, id_pieza)

    if pieza is None:
        print("La pieza no existe.")
        return

    fn_mostrar_pieza_none(pieza)

    print("1. Nombre y proceso")
    print("2. Calidad")
    print("3. Producción")
    print("4. Estación")

    opcion = input("¿Qué deseas editar?: ")

    match opcion:
        case "1":
            nombre = input("Nuevo nombre: ").strip()
            proceso = input("Nuevo proceso: ").strip()

            if "" in [nombre, proceso]:
                print("No puede haber campos vacíos.")
                return

            pieza["nombre"] = nombre
            pieza["proceso"] = proceso

        case "2":
            try:
                peso = int(input("Nuevo peso en gramos: "))
            except ValueError:
                print("Introduce un número entero.")
                return

            aptitud = input("Aptitud (apta/no apta): ").lower()
            marcaje = input("Marcaje (correcto/incorrecto): ").lower()

            if (
                peso <= 0
                or aptitud not in ["apta", "no apta"]
                or marcaje not in ["correcto", "incorrecto"]
            ):
                print("Datos de calidad incorrectos.")
                return

            pieza["calidad"] = {
                "peso_g": peso,
                "aptitud": aptitud,
                "marcaje": marcaje
            }

        case "3":
            fecha = input("Nueva fecha: ").strip()
            hora = input("Nueva hora: ").strip()
            operador = input("Nuevo operador: ").strip()

            if "" in [fecha, hora, operador]:
                print("No puede haber campos vacíos.")
                return

            pieza["produccion"] = {
                "fecha": fecha,
                "hora": hora,
                "operador": operador
            }

        case "4":
            nombre = input("Nueva estación: ").strip()
            estado = input("Estado (operativa/precaria/fuera de línea): ").lower()

            if nombre == "" or estado not in [
                "operativa",
                "precaria",
                "fuera de línea",
            ]:
                print("Datos de estación incorrectos.")
                return

            pieza["estacion"] = {
                "nombre": nombre,
                "estado": estado
            }

        case _:
            print("Opción incorrecta.")
            return

    print("Pieza modificada correctamente.")



def fn_resumen_produccion_none(piezas):
    """muestra un resumen de producción y control de calidad de las piezas"""
    aptas = set()
    marcadas = set()
    todas = set()
    operadores = {}

    for pieza in piezas:
        todas.add(pieza["id"])

        if pieza["calidad"]["aptitud"] == "apta":
            aptas.add(pieza["id"])

        if pieza["calidad"]["marcaje"] == "correcto":
            marcadas.add(pieza["id"])

        operador = pieza["produccion"]["operador"]
        operadores[operador] = operadores.get(operador, 0) + 1

    correctas = aptas.intersection(marcadas)
    pendientes = todas.difference(correctas)

    print("Total de piezas:", len(todas))
    print("Piezas que superan ambos controles:", len(correctas))
    print("Piezas que no superan ambos controles:", len(pendientes))

    for operador, cantidad in operadores.items():
        print(operador, ":", cantidad, "piezas")



def fn_exportar_informe_none(piezas):
    """exporta un informe detallado de las piezas al archivo informe.txt"""
    try:
        with open("informe.txt", "w", encoding="utf-8") as f:
            f.write("KBYTE SL - INFORME DE PRODUCCIÓN\n")
            f.write(f"Total de piezas: {len(piezas)}\n")

            for pieza in piezas:
                f.write("--------------------------------\n")
                f.write(f"ID: {pieza['id']}\n")
                f.write(f"Nombre: {pieza['nombre']}\n")
                f.write(f"Proceso: {pieza['proceso']}\n")
                f.write("Calidad:\n")

                for clave, valor in pieza["calidad"].items():
                    f.write(f"  {clave}: {valor}\n")

                f.write("Producción:\n")

                for clave, valor in pieza["produccion"].items():
                    f.write(f"  {clave}: {valor}\n")

                f.write("Estación:\n")

                for clave, valor in pieza["estacion"].items():
                    f.write(f"  {clave}: {valor}\n")

            f.write("--------------------------------\n")

        print("Informe guardado en informe.txt.")

    except OSError as e:
        print("Error al exportar el informe:", e)



def fn_cuestionario_none():
    """ejecuta un cuestionario sobre el control de piezas y muestra la nota final"""
    preguntas = [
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

    aciertos = 0

    for pregunta in preguntas:
        print(pregunta["pregunta"])
        respuesta = input("(s/n): ").lower()

        while respuesta not in ["s", "n"]:
            respuesta = input("Introduce s o n: ").lower()

        if respuesta == pregunta["respuesta"]:
            print("Correcto.")
            aciertos += 1
        else:
            print("Incorrecto.", pregunta["explicacion"])

    nota = aciertos * 10 / len(preguntas)
    print("Nota final:", round(nota, 2))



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