# ── Configuración del sistema ────────────────────────────────
ZONA_MAX    = 60   # Puntos máximos de zona
EXAMEN_MAX  = 40   # Puntos máximos de examen
APROBADO    = 60   # Mínimo para aprobar
NOTA_MIN    = 0
NOTA_MAX    = 100


# ── Utilidades ───────────────────────────────────────────────

def limpiar_pantalla():
    print("\n" + "=" * 60)

def pedir_numero(mensaje, minimo=0, maximo=100):
    """Solicita un número validado al usuario."""
    while True:
        try:
            valor = float(input(mensaje))
            if minimo <= valor <= maximo:
                return valor
            print(f"  ⚠ Ingresa un valor entre {minimo} y {maximo}.")
        except ValueError:
            print("  ⚠ Ingresa un número válido.")

def pedir_texto(mensaje):
    """Solicita un texto no vacío."""
    while True:
        valor = input(mensaje).strip()
        if valor:
            return valor
        print("  ⚠ El campo no puede estar vacío.")

def clasificar(nota):
    """Devuelve la clasificación según la nota final."""
    if nota >= 90: return "Excelente  ⭐"
    if nota >= 80: return "Muy Bueno"
    if nota >= 70: return "Bueno"
    if nota >= APROBADO: return "Suficiente"
    return "Reprobado  ✗"


# ── Módulo de estudiantes ────────────────────────────────────

estudiantes = []   # Lista global de estudiantes

def agregar_estudiante():
    limpiar_pantalla()
    print("  AGREGAR ESTUDIANTE")
    print("  " + "-" * 40)
    nombre = pedir_texto("  Nombre completo : ")
    carnet = pedir_texto("  Carné / código  : ")

    # Verificar que el carné no esté repetido
    if any(e["carnet"] == carnet for e in estudiantes):
        print(f"\n  ⚠ El carné '{carnet}' ya está registrado.")
        input("  Presiona Enter para continuar...")
        return

    zona   = pedir_numero(f"  Zona   (0–{ZONA_MAX})   : ", 0, ZONA_MAX)
    examen = pedir_numero(f"  Examen (0–{EXAMEN_MAX})   : ", 0, EXAMEN_MAX)
    nota_final = zona + examen

    estudiante = {
        "nombre": nombre,
        "carnet": carnet,
        "zona":   zona,
        "examen": examen,
        "final":  nota_final,
    }
    estudiantes.append(estudiante)
    print(f"\n  ✓ {nombre} registrado. Nota final: {nota_final:.2f} — {clasificar(nota_final)}")
    input("  Presiona Enter para continuar...")


def ver_estudiantes():
    limpiar_pantalla()
    print("  LISTA DE ESTUDIANTES")
    print("  " + "-" * 60)

    if not estudiantes:
        print("  No hay estudiantes registrados.")
        input("\n  Presiona Enter para continuar...")
        return

    encabezado = f"  {'#':<4} {'Nombre':<22} {'Carné':<12} {'Zona':>6} {'Examen':>7} {'Final':>7}  Estado"
    print(encabezado)
    print("  " + "-" * 60)

    for i, e in enumerate(estudiantes, 1):
        estado = "APROBADO" if e["final"] >= APROBADO else "REPROBADO"
        print(f"  {i:<4} {e['nombre']:<22} {e['carnet']:<12} "
              f"{e['zona']:>6.1f} {e['examen']:>7.1f} {e['final']:>7.1f}  {estado}")

    input("\n  Presiona Enter para continuar...")


def reporte_general():
    limpiar_pantalla()
    print("  REPORTE GENERAL")
    print("  " + "=" * 60)

    if not estudiantes:
        print("  No hay datos para generar reporte.")
        input("\n  Presiona Enter para continuar...")
        return

    notas = [e["final"] for e in estudiantes]
    aprobados   = [e for e in estudiantes if e["final"] >= APROBADO]
    reprobados  = [e for e in estudiantes if e["final"] < APROBADO]
    promedio    = sum(notas) / len(notas)
    nota_max    = max(notas)
    nota_min    = min(notas)
    mejor       = next(e for e in estudiantes if e["final"] == nota_max)
    peor        = next(e for e in estudiantes if e["final"] == nota_min)

    print(f"\n  Total de estudiantes : {len(estudiantes)}")
    print(f"  Aprobados            : {len(aprobados)} ({len(aprobados)/len(estudiantes)*100:.1f}%)")
    print(f"  Reprobados           : {len(reprobados)} ({len(reprobados)/len(estudiantes)*100:.1f}%)")
    print(f"\n  Promedio del grupo   : {promedio:.2f}")
    print(f"  Nota más alta        : {nota_max:.2f}  — {mejor['nombre']}")
    print(f"  Nota más baja        : {nota_min:.2f}  — {peor['nombre']}")

    print("\n  Distribución por rango:")
    rangos = [
        ("90–100  Excelente ", lambda n: 90 <= n <= 100),
        ("80–89   Muy Bueno ", lambda n: 80 <= n < 90),
        ("70–79   Bueno     ", lambda n: 70 <= n < 80),
        ("60–69   Suficiente", lambda n: 60 <= n < 70),
        ("00–59   Reprobado ", lambda n: n < 60),
    ]
    for etiqueta, condicion in rangos:
        cantidad = sum(1 for n in notas if condicion(n))
        barra = "█" * cantidad
        print(f"    {etiqueta}  {barra} ({cantidad})")

    input("\n  Presiona Enter para continuar...")


def buscar_estudiante():
    limpiar_pantalla()
    print("  BUSCAR ESTUDIANTE")
    print("  " + "-" * 40)
    termino = pedir_texto("  Nombre o carné   : ").lower()

    resultados = [
        e for e in estudiantes
        if termino in e["nombre"].lower() or termino in e["carnet"].lower()
    ]

    if not resultados:
        print("  ⚠ No se encontraron coincidencias.")
    else:
        for e in resultados:
            print(f"\n  Nombre  : {e['nombre']}")
            print(f"  Carné   : {e['carnet']}")
            print(f"  Zona    : {e['zona']:.2f} / {ZONA_MAX}")
            print(f"  Examen  : {e['examen']:.2f} / {EXAMEN_MAX}")
            print(f"  Final   : {e['final']:.2f} / 100")
            print(f"  Estado  : {clasificar(e['final'])}")
            print("  " + "-" * 30)

    input("\n  Presiona Enter para continuar...")


def eliminar_estudiante():
    limpiar_pantalla()
    print("  ELIMINAR ESTUDIANTE")
    print("  " + "-" * 40)

    if not estudiantes:
        print("  No hay estudiantes registrados.")
        input("  Presiona Enter para continuar...")
        return

    carnet = pedir_texto("  Carné a eliminar : ")
    idx = next((i for i, e in enumerate(estudiantes) if e["carnet"] == carnet), None)

    if idx is None:
        print(f"  ⚠ Carné '{carnet}' no encontrado.")
    else:
        nombre = estudiantes[idx]["nombre"]
        confirmacion = input(f"  ¿Eliminar a {nombre}? (s/n): ").strip().lower()
        if confirmacion == "s":
            estudiantes.pop(idx)
            print(f"  ✓ {nombre} eliminado correctamente.")
        else:
            print("  Operación cancelada.")

    input("  Presiona Enter para continuar...")


# ── Menú principal ───────────────────────────────────────────

def menu():
    while True:
        limpiar_pantalla()
        print("  CALCULADORA DE NOTAS ESTUDIANTILES")
        print("  Universidad Mariano Gálvez — Sistemas")
        print("  " + "=" * 60)
        print("  [1]  Agregar estudiante")
        print("  [2]  Ver todos los estudiantes")
        print("  [3]  Reporte general")
        print("  [4]  Buscar estudiante")
        print("  [5]  Eliminar estudiante")
        print("  [0]  Salir")
        print("  " + "-" * 60)

        opcion = input("  Opción: ").strip()

        if opcion == "1": agregar_estudiante()
        elif opcion == "2": ver_estudiantes()
        elif opcion == "3": reporte_general()
        elif opcion == "4": buscar_estudiante()
        elif opcion == "5": eliminar_estudiante()
        elif opcion == "0":
            print("\n  Hasta luego.\n")
            break
        else:
            print("  ⚠ Opción inválida.")
            input("  Presiona Enter para continuar...")


# ── Demo automática (sin input del usuario) ──────────────────

def demo():
    """Ejecuta una demostración con datos de prueba sin requerir input."""
    print("=" * 60)
    print("  CALCULADORA DE NOTAS — MODO DEMO")
    print("=" * 60)

    datos_demo = [
        ("Carlos Méndez",    "2024-001", 52, 35),
        ("Ana López",        "2024-002", 38, 20),
        ("Luis García",      "2024-003", 47, 30),
        ("María Pérez",      "2024-004", 58, 39),
        ("Pedro Xitumul",    "2024-005", 30, 18),
        ("Sofía Chávez",     "2024-006", 55, 32),
    ]

    for nombre, carnet, zona, examen in datos_demo:
        final = zona + examen
        estudiantes.append({
            "nombre": nombre, "carnet": carnet,
            "zona": zona, "examen": examen, "final": final,
        })

    # Mostrar lista
    print(f"\n  {'#':<4} {'Nombre':<20} {'Zona':>6} {'Examen':>7} {'Final':>7}  Clasificación")
    print("  " + "-" * 62)
    for i, e in enumerate(estudiantes, 1):
        print(f"  {i:<4} {e['nombre']:<20} {e['zona']:>6.1f} "
              f"{e['examen']:>7.1f} {e['final']:>7.1f}  {clasificar(e['final'])}")

    # Reporte rápido
    notas = [e["final"] for e in estudiantes]
    aprobados = sum(1 for n in notas if n >= APROBADO)
    print(f"\n  Promedio del grupo : {sum(notas)/len(notas):.2f}")
    print(f"  Aprobados          : {aprobados}/{len(estudiantes)}")
    print(f"  Nota más alta      : {max(notas):.2f}")
    print(f"  Nota más baja      : {min(notas):.2f}")
    print("\n  Para el menú interactivo ejecuta: python calculadora.py --menu")


# ── Punto de entrada ─────────────────────────────────────────

if __name__ == "__main__":
    import sys
    if "--menu" in sys.argv:
        menu()
    else:
        demo()
