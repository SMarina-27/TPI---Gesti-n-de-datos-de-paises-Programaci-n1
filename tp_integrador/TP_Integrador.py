#-----------------------------------------------
#        TPI - Gestión de Datos de Países 
#              Programación 1 - UTN    
# -----------------------------------------------
# importa librerias 
import csv # permite leer y escribir archivos CSV usando filas y diccionarios
import os # verifica si el archivo existe antes de intentar abrirlo

################
## CONSTANTES ##
################
ARCHIVO_CSV = "paises.csv" # ARCHIVO_CSV guarda el nombre del archivo donde se encuentrar los datos de los paises
CAMPOS = ["nombre", "poblacion", "superficie", "continente"] # define las columnas obligatorias que debe tener cada pais

# ########################
## FUNCIONES DE ARCHIVO ##
# ########################

def cargar_paises(archivo):
    # Lee el archivo .CSV y carga los datos en una lista de diccionarios.
    paises = [] # lista vacía donde se almacenarán los datos de los paises leidos desde el archivo
    if not os.path.exists(archivo):
        print(f"ERROR. No se encontró el archivo '{archivo}'.")
        return paises # devuelve la lista de paises, vacía en este caso.
    try:
        with open(archivo, newline="", encoding="utf-8-sig") as f:
            lector = csv.DictReader(f)
            # recorre el archivo fila por fila, cada fila es un diccionario con los datos de un pais
            for fila in lector:
                # Validar que la fila tenga todos los campos obligatorios y no estén vacíos
                if all(fila.get(c, "").strip() for c in CAMPOS):
                    paises.append({
                        "nombre": fila["nombre"].strip(),
                        "poblacion": int(fila["poblacion"]),
                        "superficie": int(fila["superficie"]),
                        "continente": fila["continente"].strip()
                    })
                else:
                    print(f"AVISO. Fila inválida omitida: {dict(fila)}")
    except ValueError as e:
        print(f"ERROR. Formato incorrecto en el CSV: {e}")
    return paises


def guardar_paises(archivo, paises):
    # Guarda la lista de países actualizada nuevamente en el CSV.
    try:
        with open(archivo, "w", newline="", encoding="utf-8-sig") as f:
            escritor = csv.DictWriter(f, fieldnames=CAMPOS)
            escritor.writeheader()
            escritor.writerows(paises)
        print("OK. Datos guardados correctamente.")
    except Exception as e:
        print(f"ERROR. No se pudo guardar: {e}")


# ##############################
## FUNCIONES DE VISUALIZACIÓN ##
# # ############################

def mostrar_paises(lista):
    # Muestra una lista de países en formato tabla.
    if not lista:
        print("  (Sin resultados)")
        return
    print(f"\n  {'NOMBRE':<25} {'POBLACIÓN':>15} {'SUPERFICIE (km²)':>18} {'CONTINENTE':<20}")
    print("  " + "-" * 82)
    for p in lista:
        print(f"  {p['nombre']:<25} {p['poblacion']:>15,} {p['superficie']:>18,} {p['continente']:<20}")
    print(f"\n  Total: {len(lista)} país/es\n")


# ###################################
# FUNCIONES DE ALTA Y MODIFICACIÓN ##
# ###################################

def agregar_pais(paises):
    # Solicita datos al usuario y agrega un nuevo país validando los datos.
    print("\n AGREGAR un PAÍS ")
    nombre = input("  Nombre: ").strip()
    if not nombre:
        print("ERROR. El nombre no puede estar vacío.")
        return

    # Verificar duplicado
    if any(p["nombre"].lower() == nombre.lower() for p in paises):
        print(f"ERROR. Ya existe un país con el nombre '{nombre}'.")
        return

    poblacion = pedir_entero("  Población: ")
    if poblacion is None:
        return
    superficie = pedir_entero("  Superficie (km²): ")
    if superficie is None:
        return
    continente = input("  Continente: ").strip()
    if not continente:
        print("ERROR. El continente no puede estar vacío.")
        return

    paises.append({
        "nombre": nombre,
        "poblacion": poblacion,
        "superficie": superficie,
        "continente": continente
    })
    guardar_paises(ARCHIVO_CSV, paises)
    print(f"OK. País '{nombre}' agregado correctamente.")


def actualizar_pais(paises):
    # Actualiza población y superficie de un país existente.
    print("\n ACTUALIZAR PAÍS ")
    nombre = input("  Nombre del país a actualizar: ").strip()
    encontrado = buscar_exacto(paises, nombre)
    if encontrado is None:
        print(f" ERROR. No se encontró el país '{nombre}'.")
        return

    print(f"  País encontrado: {encontrado['nombre']}")
    print(f"  Población actual: {encontrado['poblacion']:,}")
    print(f"  Superficie actual: {encontrado['superficie']:,} km²")

    nueva_pob = pedir_entero("  Nueva población (Enter para no cambiar): ", opcional=True)
    nueva_sup = pedir_entero("  Nueva superficie (Enter para no cambiar): ", opcional=True)

    if nueva_pob is not None:
        encontrado["poblacion"] = nueva_pob
    if nueva_sup is not None:
        encontrado["superficie"] = nueva_sup

    guardar_paises(ARCHIVO_CSV, paises)
    print("OK. País actualizado.")


# #########################
## FUNCIONES DE BÚSQUEDA ##
# #########################

def buscar_exacto(paises, nombre):
    # Devuelve el diccionario del país con nombre exacto.
    for p in paises:
        if p["nombre"].lower() == nombre.lower():
            return p
    return None


def buscar_por_nombre(paises):
    # Busca países cuyo nombre contenga el texto ingresado.
    print("\n BUSCAR POR NOMBRE ")
    texto = input("  Ingrese nombre (parcial o exacto): ").strip()
    if not texto:
        print("[ERROR] Ingrese al menos un carácter.")
        return
    resultado = [p for p in paises if texto.lower() in p["nombre"].lower()]
    mostrar_paises(resultado)
    if not resultado:
        print(f"  No se encontraron países que coincidan con '{texto}'.")


# #########################
## FUNCIONES DE FILTRADO ##
# #########################

def filtrar_por_continente(paises):
    # Filtra y muestra países de un continente dado.
    print("\n FILTRAR POR CONTINENTE ")
    continentes = sorted(set(p["continente"] for p in paises))
    print("  Continentes disponibles:", ", ".join(continentes))
    continente = input("  Continente: ").strip()
    resultado = [p for p in paises if p["continente"].lower() == continente.lower()]
    mostrar_paises(resultado)
    if not resultado:
        print(f"  No se encontraron países en '{continente}'.")


def filtrar_por_rango_poblacion(paises):
    # Filtra países dentro de un rango de población.
    print("\n FILTRAR POR RANGO DE POBLACIÓN ")
    minimo = pedir_entero("  Población mínima: ")
    maximo = pedir_entero("  Población máxima: ")
    if minimo is None or maximo is None:
        return
    if minimo > maximo:
        print("ERROR. El mínimo no puede ser mayor al máximo.")
        return
    resultado = [p for p in paises if minimo <= p["poblacion"] <= maximo]
    mostrar_paises(resultado)
    if not resultado:
        print(" No se encontraron países en ese rango.")


def filtrar_por_rango_superficie(paises):
    # Filtra países dentro de un rango de superficie.
    print("\n FILTRAR POR RANGO DE SUPERFICIE ")
    minimo = pedir_entero("  Superficie mínima (km²): ")
    maximo = pedir_entero("  Superficie máxima (km²): ")
    if minimo is None or maximo is None:
        return
    if minimo > maximo:
        print("ERROR. El mínimo no puede ser mayor al máximo.")
        return
    resultado = [p for p in paises if minimo <= p["superficie"] <= maximo]
    mostrar_paises(resultado)
    if not resultado:
        print(" No se encontraron países en ese rango.")


# #############################
## FUNCIONES DE ORDENAMIENTO ##
# #############################

def ordenar_paises(paises):
    # Muestra un submenú para ordenar por nombre, población o superficie.
    print("\n ORDENAR PAÍSES ")
    print("  1. Por nombre")
    print("  2. Por población")
    print("  3. Por superficie")
    criterio = input("  Opción: ").strip()

    if criterio == "1":
        clave = "nombre"
        nombre_clave = "nombre"
    elif criterio == "2":
        clave = "poblacion"
        nombre_clave = "población"
    elif criterio == "3":
        clave = "superficie"
        nombre_clave = "superficie"
    else:
        print("ERROR. Opción inválida.")
        return

    orden = input("  ¿Orden ascendente? (s/n): ").strip().lower()
    descendente = orden == "n"

    if clave == "nombre":
        resultado = sorted(paises, key=obtener_nombre, reverse=descendente)
    elif clave == "poblacion":
        resultado = sorted(paises, key=obtener_poblacion, reverse=descendente)
    elif clave == "superficie":
        resultado = sorted(paises, key=obtener_superficie, reverse=descendente)

    direccion = "descendente" if descendente else "ascendente"
    print(f"\n  Ordenado por {nombre_clave} ({direccion}):")
    mostrar_paises(resultado)


# ############################
## FUNCIONES DE ESTADÍSTICAS ##
# ############################

def mostrar_estadisticas(paises):
    # Calcula y muestra estadísticas generales del dataset.
    if not paises:
        print("ERROR. No hay datos cargados.")
        return

    print("\n ESTADÍSTICAS ")

    # Mayor y menor población
    mayor_pob = max(paises, key=obtener_poblacion)
    menor_pob = min(paises, key=obtener_poblacion)
    promedio_pob = sum(p["poblacion"] for p in paises) // len(paises)

    mayor_sup = max(paises, key=obtener_superficie)
    menor_sup = min(paises, key=obtener_superficie)
    promedio_sup = sum(p["superficie"] for p in paises) // len(paises)

    print(f"\n  POBLACIÓN")
    print(f"    Mayor población : {mayor_pob['nombre']} ({mayor_pob['poblacion']:,})")
    print(f"    Menor población : {menor_pob['nombre']} ({menor_pob['poblacion']:,})")
    print(f"    Promedio        : {promedio_pob:,}")

    print(f"\n  SUPERFICIE")
    print(f"    Mayor superficie: {mayor_sup['nombre']} ({mayor_sup['superficie']:,} km²)")
    print(f"    Menor superficie: {menor_sup['nombre']} ({menor_sup['superficie']:,} km²)")
    print(f"    Promedio        : {promedio_sup:,} km²")

    # Cantidad de países por continente
    print(f"\n  PAÍSES POR CONTINENTE")
    conteo = {}
    for p in paises:
        cont = p["continente"]
        conteo[cont] = conteo.get(cont, 0) + 1
    for cont, cantidad in sorted(conteo.items()):
        print(f"    {cont:<20}: {cantidad}")

    print(f"\n  Total de países en el sistema: {len(paises)}\n")

# ####################
## FUNCIÓN AUXILIAR ##
# ####################
def obtener_nombre(p):
    return p["nombre"]

def obtener_poblacion(p):
    return p["poblacion"]

def obtener_superficie(p):
    return p["superficie"]

def pedir_entero(mensaje, opcional=False):
    # Solicita un número entero al usuario con validación.
    while True:
        entrada = input(mensaje).strip()
        if opcional and entrada == "":
            return None
        if not entrada:
            print(" ERROR. El valor no puede estar vacío.")
            continue
        try:
            valor = int(entrada)
            if valor < 0:
                print(" ERROR. Ingrese un número positivo.")
                continue
            return valor
        except ValueError:
            print(" ERROR. Ingrese solo números enteros.")

# ###################################
# -------- MENÚ PRINCIPAL --------
# ###################################

def mostrar_menu():
    # Muestra el menú principal pero no realiza ninguna acción
    print("\n" + "=" * 45)
    print("   GESTIÓN DE DATOS DE PAÍSES")
    print("=" * 45)
    print("  1. Agregar país")
    print("  2. Actualizar país (población/superficie)")
    print("  3. Buscar país por nombre")
    print("  4. Filtrar por continente")
    print("  5. Filtrar por rango de población")
    print("  6. Filtrar por rango de superficie")
    print("  7. Ordenar países")
    print("  8. Mostrar estadísticas")
    print("  9. Mostrar todos los países")
    print("  0. Salir")
    print("=" * 45)


def main():
    # Función principal: carga datos y ejecuta el menú.
    paises = cargar_paises(ARCHIVO_CSV)
    if paises:
        print(f"OK, {len(paises)} países cargados desde '{ARCHIVO_CSV}'.")
    else:
        print("AVISO. No se cargaron países. Puede agregar nuevos manualmente.")

    while True:
            mostrar_menu()
            opcion = input("  Seleccione una opción: ").strip()

            if opcion == "0":
                print("\n  ¡Hasta la próxima!\n")
                break
            elif opcion == "1":
                agregar_pais(paises)
            elif opcion == "2":
                actualizar_pais(paises)
            elif opcion == "3":
                buscar_por_nombre(paises)
            elif opcion == "4":
                filtrar_por_continente(paises)
            elif opcion == "5":
                filtrar_por_rango_poblacion(paises)
            elif opcion == "6":
                filtrar_por_rango_superficie(paises)
            elif opcion == "7":
                ordenar_paises(paises)
            elif opcion == "8":
                mostrar_estadisticas(paises)
            elif opcion == "9":
                mostrar_paises(paises)
            else:
                print(" ERROR. Opción inválida. Ingrese un número del 0 al 9.")

# ----------------------------------
# ejecuta el programa solo si este archivo es ejecutado directamente
if __name__ == "__main__":
    main()
