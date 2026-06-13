"""
Semaforo Kairo Simulator
-------------------------
Proyecto final - Code in Place 2026

Prototipo educativo del motor de decision usado en Kairo,
consultora de Business Intelligence y automatizacion para PYMEs
de la Region del Maule (Chile).

Filosofia operativa: "El puntaje es anecdotico, el semaforo manda."
El score promedio entrega una vision general, pero un solo
indicador critico en zona roja activa la alerta general,
sin importar que tan bueno sea el promedio.

Modulos del curso utilizados:
- Dictionaries & Lists (Week 6)
- While / If statements (Week 4)
- Functions (Week 5)
- Graphics with graphics.py (Week 5)
"""

from graphics import *


# ---------------------------------------------------------------
# DATOS: Caso ficticio "Constructora Maule SpA"
# Cada mes tiene 4 indicadores operativos clave.
# Rangos de referencia (ejemplo simplificado):
#   - rotacion_personal (%):      verde <5   amarillo 5-10   rojo >10
#   - ausentismo (%):              verde <3   amarillo 3-6    rojo >6
#   - cumplimiento_plazos (%):     verde >90  amarillo 75-90  rojo <75
#   - costo_sobre_presupuesto (%): verde <5   amarillo 5-15   rojo >15
# ---------------------------------------------------------------

DATOS_MENSUALES = [
    {
        "mes": "Marzo",
        "rotacion_personal": 4.5,
        "ausentismo": 2.8,
        "cumplimiento_plazos": 94,
        "costo_sobre_presupuesto": 3.0,
    },
    {
        "mes": "Abril",
        "rotacion_personal": 7.0,
        "ausentismo": 4.5,
        "cumplimiento_plazos": 80,
        "costo_sobre_presupuesto": 9.0,
    },
    {
        "mes": "Mayo",
        "rotacion_personal": 6.0,
        "ausentismo": 3.5,
        "cumplimiento_plazos": 91,
        "costo_sobre_presupuesto": 18.0,  # disparador critico (costo)
    },
]


# ---------------------------------------------------------------
# FUNCIONES DE EVALUACION
# ---------------------------------------------------------------

def semaforo_indicador(nombre, valor):
    """
    Devuelve el color (string) de un indicador segun sus rangos.
    'invertido' significa que valores ALTOS son buenos (ej. cumplimiento).
    """
    if nombre == "rotacion_personal":
        if valor < 5:
            return "verde"
        elif valor <= 10:
            return "amarillo"
        else:
            return "rojo"

    if nombre == "ausentismo":
        if valor < 3:
            return "verde"
        elif valor <= 6:
            return "amarillo"
        else:
            return "rojo"

    if nombre == "cumplimiento_plazos":
        if valor > 90:
            return "verde"
        elif valor >= 75:
            return "amarillo"
        else:
            return "rojo"

    if nombre == "costo_sobre_presupuesto":
        if valor < 5:
            return "verde"
        elif valor <= 15:
            return "amarillo"
        else:
            return "rojo"

    return "amarillo"  # valor por defecto si el indicador no existe


def color_a_puntos(color):
    """Convierte un color de semaforo a puntaje numerico para el promedio."""
    if color == "verde":
        return 100
    elif color == "amarillo":
        return 60
    else:
        return 20


def calcular_score_promedio(datos_mes):
    """
    Calcula el score promedio (0-100) del mes en base a
    los 4 indicadores operativos.
    """
    indicadores = ["rotacion_personal", "ausentismo",
                   "cumplimiento_plazos", "costo_sobre_presupuesto"]

    total = 0
    for ind in indicadores:
        color = semaforo_indicador(ind, datos_mes[ind])
        total = total + color_a_puntos(color)

    promedio = total / len(indicadores)
    return promedio


def hay_indicador_critico(datos_mes):
    """
    Revisa si existe AL MENOS UN indicador en rojo.
    Esta es la regla de oro de Kairo: un solo rojo
    contamina el resultado general, sin importar el promedio.
    """
    indicadores = ["rotacion_personal", "ausentismo",
                   "cumplimiento_plazos", "costo_sobre_presupuesto"]

    for ind in indicadores:
        color = semaforo_indicador(ind, datos_mes[ind])
        if color == "rojo":
            return True

    return False


def semaforo_general(datos_mes):
    """
    Determina el color del semaforo GENERAL del mes.

    Regla Kairo: "El puntaje es anecdotico, el semaforo manda."
    - Si hay un indicador critico (rojo) -> el general es ROJO,
      sin importar el promedio.
    - Si no hay rojos pero el promedio es bajo -> AMARILLO.
    - Si todo esta bien -> VERDE.
    """
    if hay_indicador_critico(datos_mes):
        return "rojo"

    promedio = calcular_score_promedio(datos_mes)

    if promedio >= 85:
        return "verde"
    else:
        return "amarillo"


# ---------------------------------------------------------------
# FUNCIONES DE REPORTE EN CONSOLA
# ---------------------------------------------------------------

def imprimir_reporte_mes(datos_mes):
    """Imprime un resumen legible del mes en consola."""
    print("=" * 50)
    print(f"  MES: {datos_mes['mes']}")
    print("=" * 50)

    indicadores = ["rotacion_personal", "ausentismo",
                   "cumplimiento_plazos", "costo_sobre_presupuesto"]

    for ind in indicadores:
        valor = datos_mes[ind]
        color = semaforo_indicador(ind, valor)
        nombre_legible = ind.replace("_", " ").title()
        print(f"  {nombre_legible:28s} {valor:6.1f}  -> {color.upper()}")

    promedio = calcular_score_promedio(datos_mes)
    general = semaforo_general(datos_mes)

    print("-" * 50)
    print(f"  Score promedio: {promedio:.1f} / 100")
    print(f"  SEMAFORO GENERAL: {general.upper()}")

    if general == "rojo" and promedio >= 85:
        print("  *** Alerta critica detectada pese al buen promedio. ***")
        print("  *** El semaforo manda sobre el puntaje. ***")

    print()


# ---------------------------------------------------------------
# GRAFICOS: dibujar el semaforo visual
# ---------------------------------------------------------------

COLOR_MAP = {
    "verde": "green",
    "amarillo": "yellow",
    "rojo": "red",
}

APAGADO = "gray"


def dibujar_semaforo(window, x, color_activo, etiqueta):
    """
    Dibuja un semaforo vertical (3 circulos) en la posicion x.
    Solo el circulo correspondiente a 'color_activo' se enciende;
    los otros quedan apagados (gris).
    """
    radio = 20
    espacio = 55
    y_inicial = 60

    # Marco del semaforo (rectangulo de fondo)
    marco = Rectangle(Point(x - 35, y_inicial - 30),
                       Point(x + 35, y_inicial + 2 * espacio + 30))
    marco.setFill("black")
    marco.draw(window)

    colores_orden = ["rojo", "amarillo", "verde"]

    for i, color_nombre in enumerate(colores_orden):
        centro = Point(x, y_inicial + i * espacio)
        circulo = Circle(centro, radio)

        if color_nombre == color_activo:
            circulo.setFill(COLOR_MAP[color_nombre])
        else:
            circulo.setFill(APAGADO)

        circulo.draw(window)

    # Etiqueta con el nombre del mes
    texto = Text(Point(x, y_inicial + 3 * espacio + 10), etiqueta)
    texto.setSize(14)
    texto.setStyle("bold")
    texto.draw(window)


def mostrar_semaforos_graficos(resultados):
    """
    Abre una ventana grafica y dibuja un semaforo por cada mes,
    en fila horizontal, mostrando la evolucion.
    """
    ancho_por_mes = 150
    ancho_total = ancho_por_mes * len(resultados)
    alto = 320

    window = GraphWin("Kairo - Semaforo Inteligente (Resumen mensual)",
                       ancho_total, alto)
    window.setBackground("white")

    # Titulo
    titulo = Text(Point(ancho_total / 2, 25),
                   "Kairo | Semaforo Inteligente - Constructora Maule SpA")
    titulo.setSize(14)
    titulo.setStyle("bold")
    titulo.draw(window)

    x = ancho_por_mes / 2
    for mes, color in resultados:
        dibujar_semaforo(window, x, color, mes)
        x = x + ancho_por_mes

    pie = Text(Point(ancho_total / 2, alto - 15),
               "Click en la ventana para cerrar")
    pie.setSize(10)
    pie.draw(window)

    window.getMouse()
    window.close()


# ---------------------------------------------------------------
# PROGRAMA PRINCIPAL
# ---------------------------------------------------------------

def main():
    print()
    print("##################################################")
    print("#   KAIRO - SEMAFORO INTELIGENTE (Simulador)    #")
    print("#   Caso: Constructora Maule SpA                #")
    print("##################################################")
    print()
    print("Este programa simula el motor de decision usado")
    print("en el sistema 'Semaforo Inteligente' de Kairo:")
    print('  -> "El puntaje es anecdotico, el semaforo manda."')
    print()

    resultados = []  # lista de tuplas (mes, color_general)

    for datos_mes in DATOS_MENSUALES:
        imprimir_reporte_mes(datos_mes)
        color_general = semaforo_general(datos_mes)
        resultados.append((datos_mes["mes"], color_general))

    print("Abriendo resumen grafico...")
    mostrar_semaforos_graficos(resultados)

    print()
    print("Fin del programa. Gracias por usar Kairo Semaforo Inteligente.")


if __name__ == "__main__":
    main()
