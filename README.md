# Semáforo Kairo Simulator

**Proyecto final — Stanford Code in Place 2026**

## Descripción

Prototipo educativo del motor de decisión utilizado en **Kairo**, una
consultora de Business Intelligence y automatización de procesos para
PYMEs de la Región del Maule (Chile).

El programa simula el sistema "Semáforo Inteligente" que aplica Kairo
en sus diagnósticos operativos: cada mes se evalúan cuatro indicadores
clave de una empresa ficticia (*Constructora Maule SpA*) — rotación de
personal, ausentismo, cumplimiento de plazos y desviación de costos —
y se calcula tanto un **score promedio** como un **semáforo general**.

### La regla central: "El puntaje es anecdótico, el semáforo manda"

Un score promedio alto puede ocultar un problema crítico puntual. Por
eso, si **un solo indicador** cae en zona roja, el semáforo general del
mes se vuelve rojo automáticamente, sin importar qué tan bueno sea el
promedio. Esto refleja cómo se diseñan los sistemas de alerta temprana
en contextos reales de gestión de riesgo operativo.

## Cómo ejecutarlo

Requiere Python 3 y la librería `graphics.py` (incluida en este
repositorio, desarrollada por John Zelle para fines educativos).

```bash
python3 main.py
```

El programa:
1. Imprime en consola un reporte detallado mes a mes (Marzo, Abril, Mayo).
2. Abre una ventana gráfica con tres semáforos visuales que muestran la
   evolución del estado general de la empresa a lo largo del tiempo.

## Conceptos del curso aplicados

- **Diccionarios y listas** — almacenamiento de datos mensuales e indicadores.
- **Funciones** — modularización de la lógica de evaluación.
- **Condicionales (if/elif)** — clasificación por rangos de cada indicador.
- **Bucles (for)** — procesamiento de múltiples meses.
- **Graphics (graphics.py)** — representación visual del semáforo.

## Contexto

Este proyecto es una versión simplificada y educativa de un componente
real del producto *Semáforo Inteligente* de Kairo, adaptada para los
alcances del curso Code in Place.
