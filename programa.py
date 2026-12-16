import json


def fn_leer_datos_list():
    pass


def fn_guardar_datos_bool(piezas):
    pass


def fn_buscar_id_dict(piezas, id_pieza):
    pass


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