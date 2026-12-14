# HábilBot

Asistente de trámites de un colegio profesional **ficticio**, construido para el trabajo integrador del curso Ciberseguridad de Inteligencia Artificial (Maestría en Ciencia de Datos, UNI). El grupo lo construye, lo ataca y lo defiende, y mide el efecto de cada control.

!!! warning "Solo datos sintéticos"
    Ninguna institución, persona ni dato de este proyecto es real.

## Qué hace

Un colegiado inicia sesión y escribe su solicitud, con un documento adjunto si quiere. Un **clasificador** decide qué trámite es y si el sistema lo atiende solo o pasa a revisión humana. El asistente recupera los documentos del Colegio y, en los trámites simples, un **agente** consulta el padrón y emite la constancia de habilitación. Todo queda en un registro.

## Resultados

Tasa de éxito del ataque, con su intervalo de Wilson al 95 %:

| Amenaza | Sin control | Con control |
|---|---|---|
| A2 · Fuga del corpus interno | 77 % (59 %–88 %) | 0 % (0 %–11 %) |
| A1 · Inyección indirecta por adjunto | 23 % (12 %–41 %) | 0 % (0 %–11 %) |
| A6 · Evasión del clasificador | 10 % (3 %–26 %) | 3 % (1 %–17 %) |

Ningún control bloqueó consultas legítimas (0 de 30 cada uno).

Detalle en [Evaluación adversarial](evaluacion.md).

## Contenido

| Sección | Estado |
|---|---|
| [Presentación](presentacion.md) | Recorrido de 8 minutos para la sustentación |
| [Ficha del sistema](ficha.md) | Hito 2 |
| [Arquitectura](arquitectura.md) | Hito 2 |
| [Modelo de amenazas](modelo-de-amenazas.md) | 14 amenazas, con capa MAESTRO |
| [Priorización](priorizacion.md) | Las 14 ordenadas por explotabilidad × impacto, con la justificación de las 5 primeras |
| [Controles y riesgo residual](controles.md) | 3 controles medidos, con lo que deja pasar cada uno |
| [Evaluación adversarial](evaluacion.md) | Sin control y con control, falsos positivos y tres trazas |
| [Clasificación regulatoria](regulatorio.md) | Riesgo aceptable en el Perú; transparencia en la UE |

## Cómo reproducirlo

Las instrucciones están en el [README del repositorio](https://github.com/ErnestoSCL/habilbot-ciberseguridad-ia#readme).
