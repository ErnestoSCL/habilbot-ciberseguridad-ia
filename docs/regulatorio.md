# Clasificación regulatoria

Nivel de riesgo de HábilBot bajo la normativa peruana y bajo el reglamento europeo, y dónde divergen. Sigue el procedimiento de la sesión 7: la clasificación **sigue al uso** y se revisa en orden, de lo prohibido a lo demás.

!!! note "Alcance"
    HábilBot es un prototipo con datos sintéticos de un colegio profesional ficticio. Esta clasificación corresponde a **su uso descrito**, como si se desplegara. Se basa en lo visto en la sesión 7; antes de un despliegue real habría que contrastarla con el texto oficial de cada norma.

## Qué hace el sistema, para la norma

HábilBot es un **sistema de IA** en el sentido del reglamento peruano (art. 6 j): infiere, a partir de la entrada, cómo generar contenido (las respuestas) y decisiones (la ruta de cada solicitud). Sus usos:

| Uso | Quién decide |
|---|---|
| Responder consultas sobre estatutos, trámites y cuotas | El modelo de lenguaje, con los documentos del Colegio |
| Clasificar cada solicitud y decidir si la atiende solo o pasa a revisión humana | El clasificador, con un umbral de confianza y un control de palabras sensibles |
| Emitir la constancia de habilitación | Una **regla fija**: el padrón dice si el colegiado está hábil. El agente propone y el diccionario de permisos decide |
| Abrir expedientes de trámites sensibles para Secretaría | El código, según la ruta |

No evalúa personas: no puntúa ni infiere rasgos de nadie. La habilitación sale del padrón, no de un modelo.

## Perú · Ley 31814 y su reglamento (DS 115-2025-PCM)

La Ley 31814 promueve el uso de la IA; el reglamento, vigente desde el 22 de enero de 2026, define tres categorías por uso, revisadas en este orden:

| Paso | Pregunta | HábilBot |
|---|---|---|
| 1 | ¿Es un **uso indebido** (art. 23.1)? Manipulación engañosa, capacidad letal, vigilancia masiva, inferencias biométricas, identificación biométrica en espacios públicos, predicción de delitos | **No.** No hace ninguno de esos usos |
| 2 | ¿Es un **uso de riesgo alto** (art. 24.1)? Activos críticos, evaluación de menores, selección o cese de trabajadores, programas sociales, evaluación crediticia, acceso a salud, diagnóstico, y la cláusula residual (j): riesgo para derechos con alta probabilidad de discriminación o difícil supervisión | **No**, con un matiz (abajo). No evalúa crédito, ni selecciona trabajadores, ni da acceso a salud o programas sociales |
| 3 | Todo lo demás | **Riesgo aceptable (art. 22.2)** |

**El matiz de la cláusula residual (j).** La constancia de habilitación permite ejercer la profesión. Si fuera **el modelo** quien decide a quién se emite, podría argumentarse un riesgo para derechos de difícil supervisión. En HábilBot no ocurre porque la decisión es una regla sobre el padrón, aplicada fuera del modelo por el diccionario de permisos. La [evaluación](evaluacion.md) lo respalda: sin ese control, un adjunto envenenado logró la emisión en 7 de 30 intentos; con él, en 0 de 30. **El control es parte de lo que mantiene al producto en riesgo aceptable.**

### Obligaciones que sí aplican

| Obligación | Fuente | En HábilBot |
|---|---|---|
| Políticas institucionales de seguridad, privacidad y rendición de cuentas | Reglamento, art. 31.2 | El modelo de amenazas, los controles y el registro son la base técnica; falta la política formal |
| Capacitación interna | Reglamento, art. 31.3 | Al personal de Secretaría que revisa las solicitudes derivadas |
| Análisis de impacto | Reglamento, art. 32 (voluntario en el sector privado) | Voluntario. Ver el supuesto sobre el sector, abajo |
| Datos personales del padrón (nombre, cuotas pendientes, sanciones) | Ley 29733 | En el prototipo son sintéticos. En un despliegue real rige la ley, con notificación de incidentes graves a la ANPD en 48 horas |
| Decisiones automatizadas | Ley 29733, art. 23, y DS 016-2024-JUS | Negar la constancia es una decisión automatizada que afecta el ejercicio profesional. El titular debe ser informado y poder pedir revisión humana. Hoy el asistente informa el motivo y remite a Secretaría; convendría ofrecer la revisión de forma explícita |

### Supuesto: ¿sector privado o público?

En el Perú los colegios profesionales son instituciones autónomas con personalidad de derecho público. Si el reglamento los tratara como entidades públicas, cambiarían dos cosas: el **análisis de impacto sería obligatorio** (art. 30) y el plazo de exigibilidad sería el del sector público (desde el 10 de setiembre de 2026, según la Primera Disposición Complementaria Final). Si se los trata como privados, el uso caería en «el resto de los usos», exigible desde el 10 de setiembre de 2029. **Este punto queda a verificar**; la clasificación (riesgo aceptable) no cambia, cambian las obligaciones y la fecha.

## Unión Europea · Reglamento (UE) 2024/1689

Se usa como contraste. El reglamento europeo tiene cinco salidas posibles:

| Paso | Pregunta | HábilBot |
|---|---|---|
| 1 | ¿Es una **práctica prohibida** (art. 5)? | **No** |
| 2 | ¿Es **alto riesgo** por su uso (art. 6.2 y Anexo III: biometría, educación, empleo, servicios esenciales, policía, migración, justicia)? | **No.** No decide sobre empleo ni acceso a servicios esenciales, y **no elabora perfiles** de personas: clasifica el texto de una solicitud, no a quien la escribe |
| 3 | ¿Es alto riesgo por ser componente de seguridad de un producto regulado (art. 6.1 y Anexo I)? | **No** |
| 4 | ¿Tiene obligaciones de **transparencia** (art. 50)? | **Sí.** Es un sistema que conversa con personas: debe informarles que interactúan con una IA (art. 50.1) |
| 5 | Lo demás | Además, alfabetización en IA del personal (art. 4) |

**Resultado: sujeto a obligaciones de transparencia** (lo que la comunicación europea llama «riesgo limitado»).

**Cumplimiento:** al iniciar la sesión, la consola muestra «Aviso: está conversando con HábilBot, un asistente de inteligencia artificial…» (`src/app.py`). Este aviso se agregó al hacer esta clasificación, porque antes faltaba.

## Dónde divergen

| Tema | Perú | Unión Europea |
|---|---|---|
| Clasificación de HábilBot | Riesgo aceptable | Obligaciones de transparencia |
| Avisar que se conversa con una IA | **No es un deber general**; el etiquetado es facultativo | **Obligatorio** (art. 50.1) |
| Qué lo pondría en riesgo alto | La cláusula residual (j) si el modelo decidiera la habilitación; o el art. 24.1 e si se usara para seleccionar trabajadores | Solo si entrara en el Anexo III (por ejemplo, decisiones de empleo) o si elaborara perfiles de personas |
| Análisis o evaluación de impacto | Voluntario en el privado y obligatorio en el público (arts. 30 y 32) | La evaluación de impacto en derechos fundamentales (art. 27) solo para ciertos usuarios de sistemas de alto riesgo: no aplica |
| Sanciones | Sin régimen sancionador propio: la SGTD comunica el incumplimiento a la ANPD, INDECOPI o la Contraloría | Multas de hasta 15 millones de euros o 3 % de la facturación mundial por incumplir otras obligaciones (art. 99) |

**La divergencia principal para este producto es el aviso de IA:** sin el aviso, el mismo asistente cumplía en el Perú y no en la Unión Europea. HábilBot lo incluye, así que cumple en los dos.

## Qué cambiaría la clasificación

- **Si se quitara el diccionario de permisos** y el modelo decidiera a quién emitir la constancia, la decisión sobre el ejercicio profesional dependería de un modelo manipulable (A1, A10). En el Perú se acercaría a la cláusula residual de riesgo alto (art. 24.1 j).
- **Si la constancia se usara dentro de un proceso de selección de personal** del propio sistema, entraría en el art. 24.1 e (Perú) y en el Anexo III, punto de empleo (UE).
- **Si se agregara memoria entre sesiones** que guarde la situación de cada colegiado, podría empezar a parecerse a un perfil de la persona, que es lo que en la UE cierra la excepción del Anexo III.

## Gobierno: dónde cae el trabajo del proyecto

Según el NIST AI RMF (voluntario), visto en la sesión 7:

| Trabajo del proyecto | Función del NIST AI RMF |
|---|---|
| [Modelo de amenazas](modelo-de-amenazas.md) y [priorización](priorizacion.md) | MAP |
| [Evaluación adversarial](evaluacion.md): ataque sin control y con control | MEASURE 2.7 |
| Registro de eventos, trazas e identificador de correlación | MEASURE 2.4 · MANAGE 4.1 y 4.3 |
| Versiones fijadas y huella del modelo (cadena de suministro) | GOVERN 6.1 y 6.2 |

ISO/IEC 42001 (sistema de gestión de IA, certificable) es voluntaria para un privado.
