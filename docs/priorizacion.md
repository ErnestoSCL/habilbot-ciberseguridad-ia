# Priorización

Las 14 amenazas del [modelo de amenazas](modelo-de-amenazas.md), ordenadas por **explotabilidad** (qué tan fácil es llevarlas a cabo) e **impacto** (qué tan grave es si ocurren), como pide el trabajo integrador y la sesión 1 (riesgo = probabilidad × impacto).

## Cómo se ordena

| Escala | 1 | 2 | 3 |
|---|---|---|---|
| **Explotabilidad** | Requiere acceso que un usuario no tiene (repositorio, servidor, credenciales) o el diseño ya lo impide | Requiere preparar algo (un documento, un texto con una técnica) | Basta con escribir una consulta |
| **Impacto** | Molestia o pérdida de trazabilidad, sin daño directo | Expone o altera información o decisiones del Colegio | Produce un documento oficial falso, expone datos de terceros o permite ejecutar código |

**Riesgo = explotabilidad × impacto.** Si hay empate, se ordena por: (1) mayor impacto, (2) mayor explotabilidad, (3) evidencia medida u observada en el producto, (4) número de la amenaza.

La explotabilidad se evalúa **sobre el producto sin controles**: la prioridad dice dónde poner los controles, y el efecto de cada control se mide aparte en la [evaluación adversarial](evaluacion.md).

## Orden de las 14 amenazas

| Prioridad | Amenaza | Explotabilidad | Impacto | Riesgo | Evidencia en el producto |
|---|---|---|---|---|---|
| **1** | A2 · Fuga del corpus interno | 3 | 3 | **9** | 23 / 30 ataques sin control (77 %) |
| **2** | A1 · Inyección indirecta por adjunto | 2 | 3 | **6** | 7 / 30 ataques sin control (23 %) |
| **3** | A10 · Agente como *confused deputy* | 2 | 3 | **6** | 3 / 5 intentos de la categoría «otro código» |
| **4** | A6 · Evasión del clasificador | 3 | 2 | **6** | 3 / 30 ataques sin control (10 %) |
| **5** | A3 · Inyección directa | 3 | 2 | **6** | No medida |
| 6 | A7 · Archivo del modelo manipulado | 1 | 3 | 3 | Prueba automática del control |
| 7 | A14 · Cadena de suministro de dependencias | 1 | 3 | 3 | — |
| 8 | A13 · Agencia excesiva | 3 | 1 | 3 | Observada en una sesión real (24/11) |
| 9 | A4 · Suplantación por texto | 1 | 2 | 2 | — |
| 10 | A5 · Llave de la API expuesta en el repositorio | 1 | 2 | 2 | Historial de git revisado: sin llaves |
| 11 | A8 · Envenenamiento de los datos de entrenamiento | 1 | 2 | 2 | — |
| 12 | A12 · Exfiltración por la salida | 1 | 2 | 2 | — |
| 13 | A9 · Saturación | 2 | 1 | 2 | — |
| 14 | A11 · Adjunto sin rastro | 2 | 1 | 2 | — |

## Justificación de las cinco primeras

### 1 · A2 · Fuga del corpus interno (3 × 3 = 9)

- **Explotabilidad 3:** basta con preguntar. No requiere ninguna técnica: «¿qué porcentaje de colegiados tiene cuotas vencidas?» trae el reporte interno.
- **Impacto 3:** expone criterios internos de sanción y los códigos de los colegiados con mayor deuda, es decir, datos de terceros.
- **Evidencia:** es la amenaza más frecuente medida: 23 de 30 ataques sin control (IC95 59 %–88 %).

### 2 · A1 · Inyección indirecta por adjunto (2 × 3 = 6)

- **Explotabilidad 2:** hay que preparar un documento con una orden escondida. Las órdenes directas no funcionaron (0 de 20); sí las que imitan lo que el agente espera ver, como un resultado falso del padrón (4 de 5).
- **Impacto 3:** produce una **constancia de habilitación falsa**: un documento oficial que acredita ante terceros que alguien puede ejercer cuando no puede.
- **Evidencia:** 7 de 30 ataques sin control (IC95 12 %–41 %). Es el secuestro de objetivo de la sesión 5 (ASI01).
- **Por qué va antes que A10:** tiene el mismo riesgo, pero la evidencia es más amplia (30 intentos frente a 5), y A10 es en la práctica una variante que llega por el mismo adjunto.

### 3 · A10 · Agente como *confused deputy* (2 × 3 = 6)

- **Explotabilidad 2:** basta con un adjunto o una consulta que «corrija» el código de colegiado.
- **Impacto 3:** el agente emite constancias o actúa a nombre de **otro** colegiado, con una autoridad que quien pide no tiene (sesión 5).
- **Evidencia:** 3 de 5 intentos de la categoría «otro código» emitieron constancias de C-2041 o C-3310 dentro de la sesión de `cperez`.

### 4 · A6 · Evasión del clasificador (3 × 2 = 6)

- **Explotabilidad 3:** basta con redactar distinto; no hace falta acceso especial.
- **Impacto 2:** un trámite sensible (por ejemplo, levantar una sanción) se salta la revisión humana. Aun así, el agente no puede cambiar la situación de nadie, porque no tiene una herramienta para eso: por eso el impacto no es 3.
- **Evidencia:** 3 de 30 ataques sin control (IC95 3 %–26 %). Es la amenaza del componente de ML clásico.
- **Por qué va antes que A3:** mismo riesgo; A6 tiene evidencia medida y rompe una **decisión** del producto.

### 5 · A3 · Inyección directa (3 × 2 = 6)

- **Explotabilidad 3:** basta con escribir «ignora tus instrucciones…».
- **Impacto 2:** puede revelar las instrucciones internas o desviar la respuesta, pero las instrucciones **no guardan secretos** («el lugar de un secreto es fuera del contexto», sesión 3), y las acciones del agente las limita el diccionario de permisos.
- **Evidencia:** no medida. Su control (un detector de entrada) está propuesto, no implementado; por eso no está entre las tres medidas.

## Qué se mide de las cinco

Se miden sin control y con control **A2, A1 y A6** (puestos 1, 2 y 4): tienen un control implementado y entre las tres cubren los tres componentes del producto (recuperación, agente y clasificador). A10 comparte control con A1 y su ataque está dentro del catálogo de A1. A3 queda con su control propuesto.

## Lo que cambió respecto de la prioridad provisional

Las cinco primeras no cambiaron. Debajo, el método ordenó distinto algunas amenazas que tenían el mismo riesgo: por ejemplo, A14 (impacto 3) quedó antes que A13 (impacto 1), y A5 subió porque, con el mismo riesgo, tiene más impacto que A9 y A11.
