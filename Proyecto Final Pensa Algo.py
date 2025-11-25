def cabecera():
    print("+--------------------------------------------------------------+")
    print("| PPJ — Presupuesto Participativo Justo                        |")
    print("| Asignación ética de recursos con cuota para zonas vulnerables|")
    print("| v1.1 · Unidad de Apoyo Académico                             |")
    print("+--------------------------------------------------------------+")
    print()

PRESUPUESTO_TOTAL = 100000.0
CUOTA_ZONAS_VULNERABLES = 0.30
ALFA_COSTO = 0.9
PESOS_CRITERIOS = {
    "impacto": 0.35,
    "necesidad": 0.35,
    "beneficiarios": 0.20,
    "prioritario": 0.10,
    "equidad": 0.15
}
ZONAS_VULNERABLES = ["Sur", "Periferia", "Rural"]
lista_proyectos = []

def cargar_demo():
    lista_proyectos.append({
        "nombre": "Pozo de agua Sur-1",
        "costo": 18000.0,
        "impacto": 88,
        "necesidad": 92,
        "beneficiarios": 1200,
        "prioritario": True,
        "zona": "Sur"
    })
    lista_proyectos.append({
        "nombre": "Iluminación parque Centro",
        "costo": 9000.0,
        "impacto": 70,
        "necesidad": 60,
        "beneficiarios": 800,
        "prioritario": False,
        "zona": "Centro"
    })
    lista_proyectos.append({
        "nombre": "Biblioteca móvil Rural",
        "costo": 12000.0,
        "impacto": 65,
        "necesidad": 75,
        "beneficiarios": 600,
        "prioritario": False,
        "zona": "Rural"
    })
    print("Se cargaron proyectos de ejemplo:", len(lista_proyectos))


def agregar_proyecto():
    print("Agregar proyecto")
    nombre_proyecto = input("Nombre: ").strip()
    while nombre_proyecto == "":
        print("El nombre no puede estar vacío.")
        nombre_proyecto = input("Nombre: ").strip()

    while True:
        try:
            costo_proyecto = float(input("Costo (número > 0): ").strip())
            if costo_proyecto > 0:
                break
            else:
                print("Debe ser mayor que 0.")
        except:
            print("Ingresa un número válido.")

    while True:
        try:
            impacto_proyecto = int(input("Impacto (0..100): ").strip())
            if 0 <= impacto_proyecto <= 100:
                break
            else:
                print("Debe estar entre 0 y 100.")
        except:
            print("Ingresa un entero válido.")

    while True:
        try:
            necesidad_proyecto = int(input("Necesidad (0..100): ").strip())
            if 0 <= necesidad_proyecto <= 100:
                break
            else:
                print("Debe estar entre 0 y 100.")
        except:
            print("Ingresa un entero válido.")

    while True:
        try:
            beneficiarios_proyecto = int(input("Beneficiarios (>=0): ").strip())
            if beneficiarios_proyecto >= 0:
                break
            else:
                print("No puede ser negativo.")
        except:
            print("Ingresa un entero válido.")

    texto_prioritario = input("¿Prioritario? (s/n): ").strip().lower()
    es_prioritario = texto_prioritario.startswith("s")

    zona_proyecto = input("Zona (ej. Centro/Sur/Norte/Periferia/Rural): ").strip()
    while zona_proyecto == "":
        print("La zona no puede estar vacía.")
        zona_proyecto = input("Zona: ").strip()

    lista_proyectos.append({
        "nombre": nombre_proyecto,
        "costo": costo_proyecto,
        "impacto": impacto_proyecto,
        "necesidad": necesidad_proyecto,
        "beneficiarios": beneficiarios_proyecto,
        "prioritario": es_prioritario,
        "zona": zona_proyecto
    })
    print("Proyecto agregado:", nombre_proyecto)

def funcion_logistica(valor_necesidad):
    k_logistica = 1.0
    exponente = -((valor_necesidad - 50.0) / 10.0) * k_logistica
    EULER = 2.718281828
    return 1.0 / (1.0 + (EULER ** exponente))


def maximo_beneficiarios():
    maximo = 1
    for proyecto in lista_proyectos:
        if proyecto["beneficiarios"] > maximo:
            maximo = proyecto["beneficiarios"]
    return maximo


def puntaje_proyecto(proyecto):
    impacto_normalizado = proyecto["impacto"] / 100.0
    necesidad_logistica = funcion_logistica(proyecto["necesidad"])
    beneficiarios_normalizados = (proyecto["beneficiarios"] ** 0.5) / (maximo_beneficiarios() ** 0.5)
    prioridad_valor = 1.0 if proyecto["prioritario"] else 0.0
    equidad_valor = 1.0 if proyecto["zona"] in ZONAS_VULNERABLES else 0.0

    puntaje = (
        PESOS_CRITERIOS["impacto"] * impacto_normalizado +
        PESOS_CRITERIOS["necesidad"] * necesidad_logistica +
        PESOS_CRITERIOS["beneficiarios"] * beneficiarios_normalizados +
        PESOS_CRITERIOS["prioritario"] * prioridad_valor +
        PESOS_CRITERIOS["equidad"] * equidad_valor
    )
    return puntaje


def eficiencia_proyecto(proyecto):
    costo = proyecto["costo"]
    if costo <= 0:
        costo = 1.0
    return puntaje_proyecto(proyecto) / (costo ** ALFA_COSTO)

def listar_proyectos():
    print("PROYECTOS POR ZONA")
    if len(lista_proyectos) == 0:
        print("No hay proyectos cargados.")
        return

    zonas_en_proyectos = sorted(set(proyecto["zona"] for proyecto in lista_proyectos))
    for zona in zonas_en_proyectos:
        print(f"--- Zona: {zona} ---")
        print(f"{'N°':<3} | {'Nombre':<30} | {'Costo':>10} | {'Imp':>3} | {'Nec':>3} | {'Ben':>6} | {'Pri':^3} | {'Eff':>8}")
        print("-" * 80)

        proyectos_zona = [proyecto for proyecto in lista_proyectos if proyecto["zona"] == zona]

        indice = 1
        for proyecto in proyectos_zona:
            texto_prioritario = "Sí" if proyecto["prioritario"] else "No"
            eficiencia_valor = eficiencia_proyecto(proyecto)
            print(
                f"{indice:<3} | "
                f"{proyecto['nombre']:<30} | "
                f"{proyecto['costo']:>10.2f} | "
                f"{proyecto['impacto']:>3d} | "
                f"{proyecto['necesidad']:>3d} | "
                f"{proyecto['beneficiarios']:>6d} | "
                f"{texto_prioritario:^3} | "
                f"{eficiencia_valor:>8.4f}"
            )
            indice += 1


def obtener_calificacion_estrellas(eficiencia_valor, eficiencia_minima, eficiencia_maxima):
    if eficiencia_maxima == eficiencia_minima:
        proporcion = 1.0
    else:
        proporcion = (eficiencia_valor - eficiencia_minima) / (eficiencia_maxima - eficiencia_minima)

    if proporcion >= 0.8:
        return "*****"
    elif proporcion >= 0.6:
        return "****"
    elif proporcion >= 0.4:
        return "***"
    elif proporcion >= 0.2:
        return "**"
    else:
        return "*"


def listar_por_eficiencia():
    print("PROYECTOS POR ZONA (eficiencia con estrellas)")
    if len(lista_proyectos) == 0:
        print("No hay proyectos cargados.")
        return
    eficiencias = [eficiencia_proyecto(proyecto) for proyecto in lista_proyectos]
    eficiencia_minima = min(eficiencias)
    eficiencia_maxima = max(eficiencias)

    zonas_en_proyectos = sorted(set(proyecto["zona"] for proyecto in lista_proyectos))

    for zona in zonas_en_proyectos:
        print(f"--- Zona: {zona} ---")
        print(f"{'N°':<3} | {'Nombre':<30} | {'Estrellas':^9} | {'Eff':>9} | {'Costo':>10}")
        print("-" * 75)

        proyectos_zona = [proyecto for proyecto in lista_proyectos if proyecto["zona"] == zona]
        proyectos_zona_ordenados = sorted(
            proyectos_zona,
            key=lambda p: eficiencia_proyecto(p),
            reverse=True
        )

        indice = 1
        for proyecto in proyectos_zona_ordenados:
            eficiencia_valor = eficiencia_proyecto(proyecto)
            estrellas = obtener_calificacion_estrellas(eficiencia_valor, eficiencia_minima, eficiencia_maxima)
            print(
                f"{indice:<3} | "
                f"{proyecto['nombre']:<30} | "
                f"{estrellas:^9} | "
                f"{eficiencia_valor:>9.4f} | "
                f"{proyecto['costo']:>10.2f}"
            )
            indice += 1


def leer_opcion():
    while True:
        opcion_leida = input("> ").strip()
        if opcion_leida in ("1", "2", "3", "4", "0"):
            return opcion_leida
        print("Opción inválida. Usa 1, 2, 3, 4 o 0.")


while True:
    cabecera()
    print("MENÚ PRINCIPAL")
    print("1) Cargar proyectos demo")
    print("2) Agregar proyecto")
    print("3) Listar proyectos")
    print("4) Listar por eficiencia")
    print("0) Salir")

    opcion = leer_opcion()

    if opcion == "1":
        cargar_demo()
        input("ENTER para volver al menú ")
    elif opcion == "2":
        agregar_proyecto()
        input("ENTER para volver al menú ")
    elif opcion == "3":
        listar_proyectos()
        input("ENTER para volver al menú ")
    elif opcion == "4":
        listar_por_eficiencia()
        input("ENTER para volver al menú ")
    elif opcion == "0":
        print("Gracias por usar PPJ. ¡Hasta luego!")
        break
