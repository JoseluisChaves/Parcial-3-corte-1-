equipos = ["Colombia", "Brasil", "Argentina", "Uruguay"]


def crear_tabla():
    tabla = {}
    for equipo in equipos:
        tabla[equipo] = {
            "PJ": 0,
            "PG": 0,
            "PE": 0,
            "PP": 0,
            "GF": 0,
            "GC": 0,
            "DG": 0,
            "PTS": 0,
        }
    return tabla


def registrar_partido(tabla, local, visitante, goles_local, goles_visitante):
    if local not in tabla or visitante not in tabla:
        print(" Uno o ambos equipos no están en el grupo.")
        return

    tabla[local]["PJ"] += 1
    tabla[visitante]["PJ"] += 1

    tabla[local]["GF"] += goles_local
    tabla[local]["GC"] += goles_visitante
    tabla[visitante]["GF"] += goles_visitante
    tabla[visitante]["GC"] += goles_local

    if goles_local > goles_visitante:
        tabla[local]["PG"] += 1
        tabla[local]["PTS"] += 3
        tabla[visitante]["PP"] += 1

    elif goles_local < goles_visitante:
        tabla[visitante]["PG"] += 1
        tabla[visitante]["PTS"] += 3
        tabla[local]["PP"] += 1

    else:
        tabla[local]["PE"] += 1
        tabla[visitante]["PE"] += 1
        tabla[local]["PTS"] += 1
        tabla[visitante]["PTS"] += 1

    tabla[local]["DG"] = tabla[local]["GF"] - tabla[local]["GC"]
    tabla[visitante]["DG"] = tabla[visitante]["GF"] - tabla[visitante]["GC"]

    print(f"\n Partido registrado: {local} {goles_local} - {goles_visitante} {visitante}")


def mostrar_tabla(tabla):
    print("\n" + "="*65)
    print("           TABLA DE POSICIONES - GRUPO A  ")
    print("="*65)
    print(f"{'Equipo':<15} {'PJ':>4} {'PG':>4} {'PE':>4} {'PP':>4} "
          f"{'GF':>4} {'GC':>4} {'DG':>5} {'PTS':>5}")
    print("-"*65)

    equipos_ordenados = sorted(
        tabla.items(),
        key=lambda x: (x[1]["PTS"], x[1]["DG"]),
        reverse=True
    )

    for equipo, stats in equipos_ordenados:
        print(f"{equipo:<15} {stats['PJ']:>4} {stats['PG']:>4} {stats['PE']:>4} "
              f"{stats['PP']:>4} {stats['GF']:>4} {stats['GC']:>4} "
              f"{stats['DG']:>5} {stats['PTS']:>5}")

    print("="*65)


def normalizar_equipo(nombre):
    nombre = nombre.strip().title()
    for equipo in equipos:
        if equipo.lower() == nombre.lower():
            return equipo
    return nombre


def pedir_partido(tabla):
    print("\n--- Registrar nuevo partido ---")
    print("Equipos disponibles:")
    for i, equipo in enumerate(equipos, 1):
        print(f"  {i}. {equipo}")

    local = normalizar_equipo(input("Equipo local: "))
    visitante = normalizar_equipo(input("Equipo visitante: "))

    if local == visitante:
        print("  El equipo local y visitante no pueden ser el mismo.")
        return

    try:
        goles_local = int(input(f"Goles de {local}: "))
        goles_visitante = int(input(f"Goles de {visitante}: "))
        if goles_local < 0 or goles_visitante < 0:
            print("  Los goles no pueden ser negativos.")
            return
    except ValueError:
        print("  Los goles deben ser números enteros.")
        return

    registrar_partido(tabla, local, visitante, goles_local, goles_visitante)


def main():
    tabla = crear_tabla()

    print("\n╔══════════════════════════════════════╗")
    print("║   GESTOR DE GRUPO - MUNDIAL FÚTBOL   ║")
    print("╚══════════════════════════════════════╝")

    while True:
        print("\n--- MENÚ ---")
        print("1. Registrar resultado de partido")
        print("2. Ver tabla de posiciones")
        print("3. Salir")

        opcion = input("\nElige una opción (1-3): ").strip()

        if opcion == "1":
            pedir_partido(tabla)

        elif opcion == "2":
            mostrar_tabla(tabla)

        elif opcion == "3":
            print("\n¡Hasta luego! \n")
            break

        else:
            print("Opción no válida. Intenta de nuevo.")


if __name__ == "__main__":
    main()