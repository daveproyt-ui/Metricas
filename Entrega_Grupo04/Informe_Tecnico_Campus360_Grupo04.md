---
title: "Informe técnico – Comité de liberación de Campus360"
subtitle: "Taller práctico: Medición, métricas y diagnóstico de calidad de software"
---

# Informe técnico: comité de liberación de Campus360

**Universidad Estatal Península de Santa Elena (UPSE) · Calidad de Software · 2026-2**
**Docente:** Anthony Pachay Espinoza · **Equipo:** GRUPO 04 · **Fecha:** 13 de diciembre de 2026

**Resumen ejecutivo.** Recomendamos **NO AUTORIZAR TODAVÍA** la liberación de Campus360. En la iteración 4, dos de las tres condiciones obligatorias **no se cumplen**: hay 5 defectos críticos abiertos (MAT 3 y CAL 2), y la cobertura de MAT (75,0 %) y de CAL (78,0 %) no llega al 80 % exigido para módulos de criticidad alta. La tercera condición (pruebas funcionales esenciales) es **No evaluable** porque no existe evidencia. Los indicadores globales mejoran: la cobertura ponderada llega al 83,3 % y la densidad baja de 4,80 a 4,14 def/KLOC. Sin embargo, esa mejora oculta el deterioro de los módulos de mayor riesgo y de todo el proceso: el tiempo medio de resolución pasa de 2,0 a 6,1 días, la reapertura sube al 28,6 % y la revisión de PR baja al 60 %. Además, el proyecto lleva un retraso de 8 p.p., un sobrecosto del 14,6 % y ya consumió el 91,7 % del presupuesto. Con las 24 unidades de mejora proponemos las acciones **A + B + G**: cerrar los críticos de MAT y CAL y obtener evidencia de pruebas funcionales.

---

## 1. Introducción y alcance

La dirección del proyecto afirma que Campus360 está listo para producción porque «el equipo ha trabajado bastante» y «la cobertura ha mejorado». Como equipo de aseguramiento de la calidad (QA), nuestro trabajo es contrastar esa percepción con los datos sintéticos del caso. Seguimos la secuencia **Problema → Datos → Métricas → Interpretación → Decisión → Acción → Mejora**.

Todos los cálculos se pueden reproducir en el libro `Campus360_Dashboard_Grupo04.xlsx`, que contiene 857 fórmulas derivadas de los datos originales y ningún valor final escrito a mano. Los umbrales se evalúan con los valores sin redondear; en este informe los valores se redondean solo para presentarlos.

---

## 2. Actividad 1: plan de medición

### 2.1 Preguntas del comité de liberación

| Dimensión | Pregunta | Métricas que la responden |
|---|---|---|
| Producto | P1. ¿Los módulos que se liberarían están libres de defectos críticos y cumplen la cobertura mínima según su criticidad? | Defectos críticos abiertos por módulo; cobertura de líneas por módulo |
| Producto | P2. ¿Qué módulos concentran el riesgo técnico y cómo evoluciona ese riesgo? | Densidad de defectos abiertos; CC máx.; % críticos; ranking de riesgo |
| Proceso | P3. ¿El equipo resuelve los defectos con rapidez y de forma definitiva? | Tiempo medio de resolución; tasa de reapertura; variación neta del inventario |
| Proceso | P4. ¿Se ejecutan los controles de calidad planificados? | Cobertura de revisión de PR; cumplimiento del plan de calidad |
| Proyecto | P5. ¿El proyecto avanza según el alcance planificado y podrá completarse? | Avance real y planificado; brecha de avance; puntos pendientes; escenarios de cierre |
| Proyecto | P6. ¿El esfuerzo y el costo se mantienen dentro del plan y del presupuesto? | Desviación (relativa) de esfuerzo y de costo; presupuesto consumido |

### 2.2 Por qué el porcentaje de avance no determina la calidad

Un avance del 72 % solo dice que se aceptó el 72 % del alcance base medido en puntos de historia. No dice nada de **cómo** está construido lo aceptado. Por ejemplo, las historias de Matrícula pueden estar aceptadas por el responsable del producto y aun así ese módulo tiene 3 defectos críticos abiertos, 75 % de cobertura y CC máx. de 30. El avance es una métrica de **proyecto** (cantidad entregada). La calidad necesita métricas de **producto** (estado del software) y de **proceso** (cómo se construye). Además, un equipo puede subir su avance sacrificando revisiones o pruebas. En este caso, eso coincide con la caída del cumplimiento del plan de calidad del 80 % al 71,4 %.

### 2.3 Dato, métrica, interpretación y decisión (ejemplo propio)

| Concepto | Ejemplo con el módulo CAL |
|---|---|
| **Dato** | En la iteración 4, CAL tiene 2.500 LOC y 16 defectos abiertos. Son hechos registrados, sin procesar. |
| **Métrica** | Densidad = 16 / (2.500 / 1.000) = **6,40 def/KLOC**. Es un valor calculado con una fórmula y una unidad definidas. |
| **Interpretación** | 6,40 > 5 está en zona **roja**. Es la mayor densidad del sistema y creció desde 5,00 en la iteración 1, mientras la densidad global bajó. CAL empeora aunque el sistema parezca mejorar. |
| **Decisión** | No incluir CAL en una liberación y priorizar la corrección de sus 2 críticos y el aumento de su cobertura (acciones B y D). |

> El ejemplo es ilustrativo. La simulación de la sección 7.3, con la restricción de 24 unidades, elige **A + B + G** y deja **D** para el siguiente ciclo; el criterio se explica allí.

### 2.4 Diccionario de métricas

La columna **Frecuencia** resume la periodicidad de cada métrica: **al cierre de cada iteración**. Fuentes: tabla 4.1 (producto), tabla 4.2 (proceso), tabla 4.3 (proyecto) y la política 4.4.

| Métrica | Tipo | Pregunta que responde | Fórmula | Unidad | Fuente | Responsable | Frecuencia |
|---|---|---|---|---|---|---|---|
| KLOC | Producto | P2 | LOC / 1000 | KLOC | 4.1 | Analista QA | Cada iteración |
| Densidad de defectos abiertos | Producto | P2 | Defectos abiertos / KLOC | def/KLOC | 4.1 | Analista QA | Cada iteración |
| Cobertura de líneas | Producto | P1 | Líneas cubiertas / Líneas evaluables × 100 | % | 4.1 | Analista QA / Dev | Cada iteración |
| Proporción de críticos | Producto | P1, P2 | Críticos / Defectos abiertos × 100 («No aplica» si no hay defectos) | % | 4.1 | Analista QA | Cada iteración |
| Defectos críticos abiertos | Producto | P1 | Conteo por módulo | defectos | 4.1 | Líder QA | Cada iteración |
| CC máx. | Producto | P2 | Valor máximo reportado | adimensional | 4.1 | Líder técnico | Cada iteración |
| Cobertura global ponderada | Producto | P1 | Σ cubiertas / Σ evaluables × 100 | % | 4.1 | Analista QA | Cada iteración |
| Densidad global ponderada | Producto | P2 | Σ defectos / (Σ LOC / 1000) | def/KLOC | 4.1 | Analista QA | Cada iteración |
| Puntuación de riesgo por módulo | Producto | P2 | Σ (puntaje 1–3 × peso) | puntos | Derivada | Equipo QA | Cada iteración |
| Tiempo medio de resolución | Proceso | P3 | Días acumulados / Defectos cerrados | días | 4.2 | Scrum Master | Cada iteración |
| Tasa de reapertura | Proceso | P3 | Reabiertos / Cerrados × 100 | % | 4.2 | Líder QA | Cada iteración |
| Cobertura de revisión de PR | Proceso | P4 | Revisiones / PR elegibles × 100 | % | 4.2 | Líder técnico | Cada iteración |
| Cumplimiento del plan de calidad | Proceso | P4 | Actividades completadas / previstas × 100 | % | 4.2 | Líder QA | Cada iteración |
| Productividad del equipo | Proceso | P5 | Puntos aceptados en la iteración | puntos | 4.2 | Product Owner | Cada iteración |
| Puntos por integrante | Proceso | P5 (descriptiva) | Puntos aceptados / Integrantes | puntos/persona | 4.2 | Scrum Master | Cada iteración |
| Variación neta del inventario | Proceso | P3 | Nuevos + Reabiertos − Cerrados | defectos | 4.2 | Líder QA | Cada iteración |
| Avance real | Proyecto | P5 | Puntos aceptados acum. / 100 × 100 | % | 4.3 | Jefe de proyecto | Cada iteración |
| Avance planificado | Proyecto | P5 | Puntos planificados acum. / 100 × 100 | % | 4.3 | Jefe de proyecto | Cada iteración |
| Brecha de avance | Proyecto | P5 | Avance real − planificado | p.p. | 4.3 | Jefe de proyecto | Cada iteración |
| Desviación de esfuerzo (abs./rel.) | Proyecto | P6 | Real − Plan; (Real − Plan) / Plan × 100 | h-p; % | 4.3 | Jefe de proyecto | Cada iteración |
| Desviación de costo (abs./rel.) | Proyecto | P6 | Real − Plan; (Real − Plan) / Plan × 100 | USD; % | 4.3 | Jefe de proyecto | Cada iteración |
| Presupuesto consumido | Proyecto | P6 | Costo real acum. / 12.000 × 100 | % | 4.3 | Jefe de proyecto | Cada iteración |
| Puntos pendientes | Proyecto | P5 | 100 − Puntos aceptados acum. | puntos | 4.3 | Product Owner | Cada iteración |

**Para qué se usarán los resultados:** P1 alimenta directamente la decisión de liberación (condiciones obligatorias). P2 sirve para el ranking y la priorización de mejoras. P3 y P4 sirven para diagnosticar las causas en el proceso. P5 y P6 sirven para informar a la dirección sobre la viabilidad de cerrar el proyecto.

---

## 3. Actividad 2: métricas de producto

### 3.1 Tabla de resultados por módulo e iteración

| Iteración | Módulo | Densidad (def/KLOC) | Cobertura | % críticos | CC máx. | Estado por indicador |
|---|---|---|---|---|---|---|
| 1 | AUT | 5,00 | 65,0 % | 16,7 % | 14 | Dens. Amarillo · CC Verde · Cob. No cumple · Crít. No cumple |
| 1 | MAT | 5,77 | 55,0 % | 13,3 % | 19 | Dens. Rojo · CC Amarillo · Cob. No cumple · Crít. No cumple |
| 1 | CAL | 5,00 | 60,0 % | 11,1 % | 17 | Dens. Amarillo · CC Amarillo · Cob. No cumple · Crít. No cumple |
| 1 | ASI | 5,00 | 60,0 % | 0,0 % | 11 | Dens. Amarillo · CC Verde · Cob. No cumple · Crít. Cumple |
| 1 | REP | 3,75 | 50,0 % | 0,0 % | 16 | Dens. Amarillo · CC Amarillo · Cob. No cumple · Crít. Cumple |
| 2 | AUT | 3,70 | 75,0 % | 20,0 % | 15 | Dens. Amarillo · CC Verde · Cob. No cumple · Crít. No cumple |
| 2 | MAT | 5,67 | 65,0 % | 11,8 % | 22 | Dens. Rojo · CC Amarillo · Cob. No cumple · Crít. No cumple |
| 2 | CAL | 5,00 | 70,0 % | 10,0 % | 19 | Dens. Amarillo · CC Amarillo · Cob. No cumple · Crít. No cumple |
| 2 | ASI | 3,48 | 70,0 % | 0,0 % | 12 | Dens. Amarillo · CC Verde · Cob. No cumple · Crít. Cumple |
| 2 | REP | 4,05 | 60,0 % | 0,0 % | 18 | Dens. Amarillo · CC Amarillo · Cob. No cumple · Crít. Cumple |
| 3 | AUT | 2,76 | 80,0 % | 0,0 % | 16 | Dens. Verde · CC Amarillo · Cob. Cumple · Crít. Cumple |
| 3 | MAT | 5,43 | 70,0 % | 15,8 % | 26 | Dens. Rojo · CC Rojo · Cob. No cumple · Crít. No cumple |
| 3 | CAL | 5,78 | 75,0 % | 15,4 % | 24 | Dens. Rojo · CC Amarillo · Cob. No cumple · Crít. No cumple |
| 3 | ASI | 3,08 | 80,0 % | 0,0 % | 12 | Dens. Amarillo · CC Verde · Cob. Cumple · Crít. Cumple |
| 3 | REP | 3,72 | 75,0 % | 0,0 % | 21 | Dens. Amarillo · CC Amarillo · Cob. Cumple · Crít. Cumple |
| 4 | AUT | 2,00 | 86,0 % | 0,0 % | 16 | Dens. Verde · CC Amarillo · Cob. Cumple · Crít. Cumple |
| 4 | MAT | 5,00 | 75,0 % | 15,0 % | 30 | Dens. Amarillo · CC Rojo · Cob. No cumple · Crít. No cumple |
| 4 | CAL | 6,40 | 78,0 % | 12,5 % | 27 | Dens. Rojo · CC Rojo · Cob. No cumple · Crít. No cumple |
| 4 | ASI | 2,00 | 90,0 % | 0,0 % | 13 | Dens. Verde · CC Verde · Cob. Cumple · Crít. Cumple |
| 4 | REP | 3,60 | 90,0 % | 0,0 % | 23 | Dens. Amarillo · CC Amarillo · Cob. Cumple · Crít. Cumple |


Criterios de estado: densidad y CC máx. según los umbrales de alerta. La cobertura se compara con el mínimo obligatorio (80 % en criticidad alta: AUT, MAT, CAL; 75 % en criticidad media: ASI, REP). MAT en la iteración 4 tiene densidad exactamente 5,00, que se clasifica como **amarillo** (≤ 5) al evaluar sin redondear.

### 3.2 Indicadores globales por iteración

| Iteración | Tamaño (LOC) | Defectos abiertos | Críticos abiertos | Cobertura global ponderada | Densidad global ponderada | Estado densidad | Promedio simple de coberturas (no válido, solo comparación) |
|---|---|---|---|---|---|---|---|
| 1 | 9.800 | 47 | 4 | 55,90 % | 4,80 | Amarillo | 58,0 % |
| 2 | 11.200 | 51 | 4 | 65,87 % | 4,55 | Amarillo | 68,0 % |
| 3 | 12.800 | 56 | 5 | 74,68 % | 4,38 | Amarillo | 76,0 % |
| 4 | 14.500 | 60 | 5 | 83,34 % | 4,14 | Amarillo | 83,8 % |


Usamos promedios **ponderados**, como exige el enunciado. El promedio simple de coberturas (última columna) sobrestima la cobertura real (83,8 % frente a 83,3 % en la iteración 4) porque da el mismo peso a ASI (1.250 líneas evaluables) que a REP (4.200). Lo incluimos solo para mostrar la diferencia.

![Defectos abiertos y densidad por módulo, iteración 4](img/g1_defectos_densidad.png)

![Evolución de la cobertura de líneas por módulo](img/g2_cobertura.png){width=75%}

### 3.3 Respuestas

1. **Más defectos abiertos en términos absolutos (iteración 4):** **MAT**, con 20 defectos.
2. **Mayor densidad de defectos abiertos:** **CAL**, con 6,40 def/KLOC (16 defectos en 2,5 KLOC), en zona roja.
3. **¿Coinciden? No.** El conteo absoluto depende del tamaño del módulo. MAT es el más grande de los módulos críticos (4,0 KLOC), así que acumula más defectos, pero su densidad es 5,00. CAL es más pequeño (2,5 KLOC) y concentra más defectos por cada mil líneas. Lo mismo pasa con REP: tiene 18 defectos (el segundo valor absoluto más alto), pero es el módulo más grande (5,0 KLOC) y su densidad es solo 3,60. Por eso la comparación entre módulos de distinto tamaño debe usar la densidad.
4. **Cumplen la cobertura por criticidad (iteración 4):** AUT (86,0 % ≥ 80 %), ASI (90,0 % ≥ 75 %) y REP (90,0 % ≥ 75 %). **Incumplen:** MAT (75,0 % < 80 %) y CAL (78,0 % < 80 %).
5. **Incumplen la condición de cero críticos:** **MAT (3)** y **CAL (2)**. Los críticos de MAT pasaron de 2 a 3 y los de CAL de 1 a 2. AUT tuvo 1 crítico en las iteraciones 1 y 2 y lo cerró desde la iteración 3.
6. **Evolución de la CC máx.:**

   | Módulo | It. 1 | It. 2 | It. 3 | It. 4 | Variación | Estado it. 4 |
   |---|---|---|---|---|---|---|
   | AUT | 14 | 15 | 16 | 16 | +2 | Amarillo |
   | MAT | 19 | 22 | 26 | 30 | +11 | Rojo |
   | CAL | 17 | 19 | 24 | 27 | +10 | Rojo |
   | ASI | 11 | 12 | 12 | 13 | +2 | Verde |
   | REP | 16 | 18 | 21 | 23 | +7 | Amarillo |

   Todos los módulos aumentan su complejidad máxima. Los casos graves son MAT (+11, en zona roja desde la iteración 3 con 26) y CAL (+10, en zona roja en la iteración 4 con 27). Coinciden con los módulos que tienen críticos y con la percepción del equipo de que «resolverlos es cada vez más complicado».

   ![Complejidad ciclomática máxima por módulo](img/g7_cc.png){width=62%}

7. **¿Puede mejorar la cobertura global mientras persisten riesgos? Sí.** En la iteración 4 la cobertura global es **83,34 %** (supera el 80 %), pero MAT (75,0 %) y CAL (78,0 %) no cumplen su mínimo. El global está dominado por REP (4.200 de 12.200 líneas evaluables, el 34 %, con 90 % de cobertura). Pasa lo mismo con la densidad: la global baja de 4,80 a 4,14 def/KLOC (zona amarilla), mientras CAL sube de 5,00 a 6,40 (zona roja). Los indicadores agregados no sustituyen la evaluación por módulo.
8. **¿Una cobertura elevada garantiza ausencia de defectos? No.** La cobertura de líneas solo indica que una línea se **ejecutó** al menos una vez. No dice si la prueba verifica el resultado correcto, ni cubre ramas, combinaciones de datos o requisitos. Los datos lo muestran: REP tiene 90 % de cobertura y aun así 18 defectos abiertos. La cobertura de CAL subió de 60 % a 78 % y en el mismo periodo su densidad subió de 5,00 a 6,40. La cobertura es una condición necesaria, no suficiente.

### 3.4 Ranking de riesgo de módulos (iteración 4)

Usamos una **puntuación multicriterio** con escala de 1 (riesgo bajo) a 3 (riesgo alto) por criterio:

| Criterio | Regla de puntuación | Peso base | Peso de sensibilidad | Justificación del peso |
|---|---|---|---|---|
| Defectos críticos abiertos | 0 → 1; 1–2 → 2; ≥ 3 → 3 | 30 % | 20 % | Es una condición obligatoria y el impacto directo más alto para el usuario |
| Densidad de defectos | Verde 1, Amarillo 2, Rojo 3 | 20 % | 35 % | Volumen relativo de fallas conocidas |
| Cobertura frente al mínimo | ≥ mínimo + 10 p.p. → 1; ≥ mínimo → 2; < mínimo → 3 | 20 % | 20 % | Condición obligatoria; mide el riesgo de lo no probado |
| CC máx. | Verde 1, Amarillo 2, Rojo 3 | 15 % | 15 % | Dificultad de corrección y mantenimiento |
| Criticidad funcional | Media 2, Alta 3 | 15 % | 10 % | Impacto en el negocio académico |

| Ranking | Módulo | Puntuación base | Puntuación de sensibilidad (ranking) | ¿Bloqueante? |
|---|---|---|---|---|
| 1 | **MAT** | 2,80 | 2,65 (2.º) | **Sí: 3 críticos** |
| 2 | **CAL** | 2,70 | 2,80 (1.º) | **Sí: 2 críticos** |
| 3 | AUT | 1,65 | 1,55 (4.º) | No |
| 4 | REP | 1,50 | 1,60 (3.º) | No |
| 5 | ASI | 1,15 | 1,10 (5.º) | No |

**Sensibilidad.** Si se baja el peso de los críticos (30 % → 20 %) y se sube el de la densidad (20 % → 35 %), **MAT y CAL intercambian el primer lugar** y también AUT y REP intercambian sus posiciones. El grupo de mayor riesgo **no cambia**: MAT y CAL siguen muy por encima del resto (≥ 2,65 frente a ≤ 1,65), así que la priorización es robusta. **Restricción respetada:** los módulos con críticos abiertos se marcan como bloqueantes aunque su puntuación sea baja. La puntuación ordena el trabajo, pero no reemplaza las condiciones obligatorias.

---

## 4. Actividad 3: métricas de proceso

### 4.1 Indicadores por iteración

| Iteración | Tiempo medio de resolución (días) | Tasa de reapertura | Cobertura de revisión de PR | Cumplimiento del plan de calidad | Productividad (puntos aceptados) | Puntos por integrante (5) | Variación neta del inventario |
|---|---|---|---|---|---|---|---|
| 1 | 2,00 (Verde) | 16,7 % (Amarillo) | 75,0 % (Amarillo) | 80,0 % (Amarillo) | 17 | 3,4 | +13 |
| 2 | 3,53 (Amarillo) | 15,8 % (Amarillo) | 75,0 % (Amarillo) | 81,8 % (Amarillo) | 18 | 3,6 | +4 |
| 3 | 5,20 (Rojo) | 25,0 % (Rojo) | 68,0 % (Rojo) | 76,0 % (Amarillo) | 21 | 4,2 | +5 |
| 4 | 6,10 (Rojo) | 28,6 % (Rojo) | 60,0 % (Rojo) | 71,4 % (Rojo) | 16 | 3,2 | +4 |


Los «puntos por integrante» (equipo de 5 personas) son un promedio descriptivo. Los puntos de historia no son una medida universal de esfuerzo ni de desempeño individual.

![Tiempo medio de resolución](img/g3_tmr.png){width=62%}

![Tasa de reapertura y cobertura de revisión de PR](img/g4_reapertura_pr.png)

### 4.2 Control de consistencia del inventario de defectos

Inventario final = Inventario inicial + Nuevos + Reabiertos − Cerrados, con un inventario inicial de 34 defectos.

| Iteración | Inventario inicial | + Nuevos | + Reabiertos | − Cerrados | Inventario final reconstruido | Σ defectos abiertos (5 módulos) | Diferencia | Resultado |
|---|---|---|---|---|---|---|---|---|
| 1 | 34 | 28 | 3 | 18 | 47 | 47 | 0 | Consistente |
| 2 | 47 | 20 | 3 | 19 | 51 | 51 | 0 | Consistente |
| 3 | 51 | 20 | 5 | 20 | 56 | 56 | 0 | Consistente |
| 4 | 56 | 19 | 6 | 21 | 60 | 60 | 0 | Consistente |


**Resultado:** el inventario reconstruido coincide exactamente con la suma de los defectos abiertos de los cinco módulos en las cuatro iteraciones. No hay discrepancias y no se alteró ningún dato original. Esto respalda la fiabilidad de los registros de defectos que usamos en el resto del análisis. También verificamos que la suma de los puntos aceptados por iteración (17 + 18 + 21 + 16 = 72) coincide con el acumulado de la tabla del proyecto.

### 4.3 Interpretación

1. **¿Más rápido o más lento?** **Más lento.** El tiempo medio de resolución sube en todas las iteraciones: 2,00 → 3,53 → 5,20 → 6,10 días. Pasa de verde a rojo desde la iteración 3.
2. **Variación relativa del TMR (it. 1 → it. 4):** (6,095 − 2,000) / 2,000 × 100 = **+204,8 %**. El tiempo de resolución se triplicó.
3. **Reaperturas:** pasan de 3 a 6 en valor absoluto, y la tasa de 16,7 % a **28,6 %** (zona roja desde la iteración 3). Cada vez más cierres no son definitivos: las correcciones se validan de forma insuficiente o el código es más difícil de corregir sin efectos secundarios.
4. **¿Qué pasa con la revisión si aumentan los PR elegibles?** Los PR elegibles crecen un 87,5 % (16 → 30), pero las revisiones solo un 50 % (12 → 18). Por eso la cobertura de revisión **cae** del 75 % al **60 %** (rojo). La capacidad de revisión no escala con el volumen de cambios: en la iteración 4, 12 PR se integraron sin revisión documentada.
5. **Actividades de calidad:** las completadas **aumentan** (16 → 20, +25 %), pero las previstas crecen más (20 → 28, +40 %). Por eso el **porcentaje de cumplimiento baja** del 80,0 % al 71,4 % (rojo). Hacer más actividades en números absolutos no significa cumplir mejor el plan.
6. **¿Cerrar más defectos reduce el inventario? No necesariamente.** Los cierres suben de 18 a 21, pero el inventario crece de 47 a 60 porque en todas las iteraciones nuevos + reabiertos > cerrados (variación neta +13, +4, +5, +4). Además, una parte de los cierres no es real, porque luego se reabre.
7. **Relación entre proceso y producto:** el deterioro del proceso coincide en el tiempo con el deterioro de los módulos MAT y CAL. Su CC máx. sube (19 → 30 y 17 → 27), sus críticos aumentan y la densidad de CAL crece. Bajó la cobertura de revisión de PR y el cumplimiento del plan de calidad (aunque el número absoluto de revisiones y de actividades completadas aumentó), mientras se integra código cada vez más complejo. Eso es consistente con más defectos, más reaperturas y correcciones más lentas. **Es una correlación observada, no una causa demostrada.**
8. **Hipótesis sobre las causas y evidencia necesaria:**

| # | Hipótesis | Evidencia que la confirmaría o descartaría |
|---|---|---|
| H1 | La complejidad creciente de MAT y CAL hace que los defectos tarden más en corregirse y se reabran más. | TMR y tasa de reapertura **por módulo**; correlación entre la CC de la unidad afectada y el tiempo de corrección de cada defecto. |
| H2 | Los PR sin revisión introducen regresiones y correcciones incompletas. | Comparar la tasa de defectos y reaperturas en PR revisados y no revisados; trazabilidad entre PR y defecto. |
| H3 | La presión por el retraso (brecha −8 p.p.) y el sobrecosto lleva a recortar actividades de calidad y revisiones. | Registro de qué actividades del plan se omitieron y por qué; distribución del esfuerzo entre desarrollo nuevo y corrección; entrevistas de retrospectiva. |
| H4 | Los criterios de cierre son débiles: se cierran defectos sin prueba de regresión. | Revisar una muestra de defectos reabiertos: ¿tenían caso de prueba asociado al cerrarse? |

**Correlación frente a causa:** los datos muestran que los indicadores empeoran juntos (correlación temporal), pero solo tenemos 4 observaciones agregadas y ningún dato desagregado por módulo para el proceso. Para afirmar una causa haría falta un análisis controlado, por ejemplo comparar PR revisados y no revisados, o medir otra vez después de una intervención como la acción F.

---

## 5. Actividad 4: métricas de proyecto

### 5.1 Indicadores

| Iteración | Avance real | Avance planificado | Brecha (p.p.) | Desv. esfuerzo (h-p) | Desv. relativa esfuerzo | Desv. costo (USD) | Desv. relativa costo | Presupuesto consumido | Puntos pendientes |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 17 % | 20 % | -3 (Amarillo) | +15 | 9,4 % | +100 | 4,2 % (Amarillo) | 20,8 % | 83 |
| 2 | 35 % | 40 % | -5 (Amarillo) | +18 | 5,6 % | +300 | 6,3 % (Amarillo) | 42,5 % | 65 |
| 3 | 56 % | 60 % | -4 (Amarillo) | +55 | 11,5 % | +700 | 9,7 % (Amarillo) | 65,8 % | 44 |
| 4 | 72 % | 80 % | -8 (Rojo) | +100 | 15,6 % | +1.400 | 14,6 % (Rojo) | 91,7 % | 28 |


![Avance real frente a planificado](img/g5_avance.png){width=62%}

![Costo real frente a planificado](img/g6_costo.png){width=62%}

### 5.2 Evaluación del estado del proyecto

1. **¿Adelantado, a tiempo o retrasado?** **Retrasado** en todas las iteraciones. En la iteración 4 se aceptó el 72 % del alcance frente al 80 % planificado.
2. **Evolución de la brecha:** −3 → −5 → −4 → **−8 p.p.** Estuvo en zona amarilla durante tres iteraciones, con una leve mejora en la iteración 3, y pasa a rojo en la iteración 4, cuando solo se aceptaron 16 puntos (el valor más bajo).
3. **¿Más esfuerzo del esperado? Sí.** El esfuerzo real acumulado es de 740 h-p frente a 640 planificadas: **+100 h-p (+15,6 %)**. Después de bajar a +5,6 % en la iteración 2, la desviación relativa crece a +11,5 % y +15,6 %.
4. **Costo planificado y presupuesto:** el costo real (USD 11.000) supera al planificado (USD 9.600) en **USD 1.400 (+14,6 %, rojo)**. Se consumió el **91,7 % del presupuesto total** con solo el 72 % del alcance aceptado. Quedan **USD 1.000**, mientras que la última iteración costó USD 3.100 y el promedio por iteración es de USD 2.750. Si la iteración 5 cuesta lo mismo que las anteriores, el presupuesto aprobado se superará. Esta es una extrapolación simple, no un cálculo de valor ganado.
5. **Implicaciones de aceptar menos alcance con más esfuerzo:** en la iteración 4 el costo por punto aceptado sube a unos **USD 194** (USD 3.100 / 16 puntos), frente a USD 133 en la iteración 3 (USD 2.800 / 21 puntos). Es coherente con el retrabajo que se ve en el proceso (reaperturas del 28,6 % y TMR de 6,1 días) y con la deuda técnica creciente (CC). Si no se corrigen las causas, terminar el alcance restante será todavía más caro y lento.
6. **Relación entre proyecto y proceso:** el aumento de la desviación de esfuerzo y costo coincide con el deterioro del proceso (iteraciones 3 y 4). Una hipótesis plausible es que parte del esfuerzo se destina a corregir y reabrir defectos en lugar de producir alcance nuevo. Al mismo tiempo, la presión del retraso podría explicar el recorte de revisiones y actividades de calidad (H3), lo que formaría un círculo vicioso.
7. **Información que falta para estimar el costo final o la fecha:** el valor presupuestado de cada elemento aceptado (para aplicar valor ganado), la estimación del trabajo restante y la complejidad de los 28 puntos pendientes, la capacidad planificada para la iteración 5, el reparto del esfuerzo entre desarrollo nuevo y corrección de defectos, el esfuerzo estimado de las acciones de mejora y la fecha comprometida de entrega.

### 5.3 Escenarios de cierre (al final de la iteración 5)

| Escenario | Supuesto | Puntos adicionales | Avance proyectado | Puntos pendientes | Frente al objetivo (100) |
|---|---|---|---|---|---|
| Histórico | Promedio de las 4 iteraciones (72 / 4) | 18 | 90 puntos (90 %) | 10 | −10 puntos |
| Reciente | Se repite la última iteración | 16 | 88 puntos (88 %) | 12 | −12 puntos |

**Supuestos y limitaciones:** alcance fijo en 100 puntos y un rendimiento constante en puntos. Los escenarios no consideran el esfuerzo que exigirán las acciones de mejora (que competirían por la misma capacidad), ni la tendencia decreciente de la última iteración, ni la variabilidad entre iteraciones. **En ninguno de los dos escenarios se alcanza el objetivo aprobado de 100 puntos en la iteración 5.** Es una proyección de alcance en puntos y **no una promesa de entrega ni de calidad**: los puntos aceptados no garantizan ausencia de defectos.

---

## 6. Actividad 5: dashboard integrado de calidad

El dashboard está construido en Excel (hoja **Dashboard** del libro `Campus360_Dashboard_Grupo04.xlsx`) y cumple los requisitos de construcción:

- **Resumen ejecutivo** con 12 indicadores (4 de producto, 4 de proceso y 4 de proyecto). Cada uno muestra nombre, valor, unidad, iteración y estado según su umbral.
- **Filtros:** iteración (1–4) y módulo (solo para los indicadores de producto). Las métricas de proceso y proyecto son globales y no se atribuyen a ningún módulo.
- **Visualizaciones obligatorias:** (1) defectos abiertos y densidad por módulo en dos gráficos coordinados, para no mezclar unidades; (2) evolución de la cobertura por módulo; (3) tendencia del TMR; (4) reapertura y revisión de PR; (5) avance real frente a planificado; (6) costo real frente a planificado. Como complemento se incluye la evolución de la CC máx.
- **Matriz de calidad** de los cinco módulos con criticidad, indicadores, incumplimientos obligatorios y prioridad. La prioridad se toma del ranking de la **iteración seleccionada** y el **diagnóstico** se construye con fórmulas a partir de los indicadores filtrados.
- Todos los valores salen de fórmulas sobre las hojas `Datos_*`. Los umbrales están parametrizados en la hoja `Parametros`, hay una leyenda de estados (Verde, Amarillo, Rojo, No evaluable) y los umbrales se evalúan con los valores sin redondear.

**Captura del dashboard: resumen ejecutivo, módulo filtrado (MAT), matriz de calidad y diagnóstico (iteración 4):**

![Dashboard en Excel: resumen](img/dash_resumen.png)

**Captura del dashboard: visualizaciones obligatorias (iteración 4):**

![Dashboard en Excel: gráficos](img/dash_graficos.png){width=88%}

---

## 7. Actividad 6: comité de calidad, de las métricas a las decisiones

### 7.1 Evaluación cruzada: hallazgos sustentados

| # | Hallazgo | Evidencia cuantificada | Interpretación | Riesgo | Recomendación |
|---|---|---|---|---|---|
| H1 *(producto + proceso)* | El riesgo se concentra en MAT y CAL y sigue creciendo | It. 4: MAT y CAL suman los 5 críticos del sistema (100 %), tienen CC máx. de 30 y 27 (rojo) y cobertura de 75 % y 78 % (< 80 %). El inventario total sube de 47 a 60 | Los dos módulos de criticidad alta que concentran los defectos críticos y la mayor complejidad acumulan todos los bloqueos de liberación | Fallos en matrícula (cupos) y en notas en producción | Excluir MAT y CAL de cualquier liberación y priorizar las acciones A, B, C y D |
| H2 *(producto)* | Los indicadores globales ocultan los incumplimientos de cada módulo | Cobertura global 83,3 % (≥ 80 %) frente a MAT 75,0 % y CAL 78,0 %. Densidad global 4,80 → 4,14, mientras CAL sube de 5,00 a 6,40 | La afirmación de la dirección («la cobertura ha mejorado») es cierta en el global, pero no sirve para liberar | Decidir con datos agregados engañosos | Decidir siempre con evaluación por módulo; el dashboard muestra ambos niveles |
| H3 *(proceso + producto)* | Las correcciones son más lentas y menos efectivas a medida que crece la complejidad | TMR 2,0 → 6,1 días (+204,8 %). Reapertura 16,7 % → 28,6 %. CC máx. de MAT 19 → 30 y de CAL 17 → 27 | Correlación compatible con la percepción del equipo (hipótesis H1, no demostrada) | Los críticos corregidos podrían reabrirse | Verificar las correcciones de A y B, refactorizar (E) y medir el TMR por módulo |
| H4 *(proceso)* | Los controles de calidad no escalan con el volumen de cambios | PR elegibles +87,5 % frente a revisiones +50 %: cobertura de revisión 75 % → 60 % (rojo). Plan de calidad 80 % → 71,4 % (rojo) | En la iteración 4, 12 PR y 8 actividades de calidad quedaron sin ejecutar | Regresiones no detectadas antes de integrar | Revisión obligatoria y criterios de cierre (F); reservar capacidad para calidad |
| H5 *(proyecto + proceso)* | La presión de plazo y costo coincide con el recorte de calidad | Brecha −8 p.p. y costo +14,6 % (ambos rojo) en la misma iteración en que la revisión de PR (60 %) y el plan (71,4 %) llegan a rojo | Riesgo de un círculo vicioso: más presión, menos controles, más retrabajo | Más sobrecosto y retraso por retrabajo | No compensar el retraso eliminando controles; replanificar el alcance con la dirección |
| H6 *(proyecto)* | El proyecto no cierra con el presupuesto ni con el alcance planificados | 91,7 % del presupuesto consumido con 72 % del alcance; quedan USD 1.000 frente a USD 3.100 de la última iteración; proyección de 88–90 de 100 puntos | Hace falta una decisión de la dirección (presupuesto, alcance o plazo) | Sobrecosto en la iteración 5 | Informar a la dirección y solicitar replanificación formal |
| H7 *(producto)* | No hay evidencia de pruebas funcionales esenciales | El caso no aporta resultados; la condición 3 es «No evaluable» | No se puede afirmar que el sistema cumple su función, aunque la cobertura sea alta | Liberar sin validar funcionalidades esenciales | Ejecutar y documentar las pruebas (G) |
| H8 *(proceso, fiabilidad)* | Los datos de defectos son consistentes | El inventario reconstruido coincide con la suma por módulo en las 4 iteraciones (diferencia 0) | Las conclusiones sobre defectos se apoyan en datos confiables | Ninguno | Mantener el control de consistencia en cada iteración |

### 7.2 Decisión de liberación

| Condición | Evidencia | Cumple / No cumple / No evaluable | Implicación |
|---|---|---|---|
| Cero defectos críticos en módulos incluidos | It. 4: MAT 3, CAL 2; AUT, ASI y REP tienen 0 | **No cumple** (para MAT y CAL) | MAT y CAL no pueden incluirse en ninguna liberación |
| Cobertura mínima por criticidad | AUT 86 % ≥ 80; **MAT 75 % < 80**; **CAL 78 % < 80**; ASI 90 % ≥ 75; REP 90 % ≥ 75 | **No cumple** (para MAT y CAL) | La cobertura global de 83,3 % no compensa el incumplimiento por módulo |
| Pruebas funcionales esenciales aprobadas | El caso no proporciona evidencia de su ejecución ni de sus resultados | **No evaluable** | Ningún módulo puede considerarse apto: falta un requisito obligatorio |

## Recomendación: **NO AUTORIZAR TODAVÍA**

**¿Por qué no una autorización parcial?** AUT, ASI y REP cumplen las condiciones 1 y 2. Aun así, una liberación parcial **no puede eludir requisitos obligatorios**: la condición 3 es «No evaluable» para todos los módulos. Además, **no se ha comprobado que los módulos funcionen de forma independiente**. Reportes probablemente consulta datos de Matrícula y Calificaciones, Asistencia depende de la matrícula de los estudiantes y Autenticación da servicio a todos. El caso prohíbe suponer ese aislamiento. Cuando existan pruebas funcionales aprobadas y una validación técnica del aislamiento, se podría reevaluar una autorización parcial de AUT, ASI y REP.

1. **¿Qué evidencia respalda la decisión?** Los 5 críticos abiertos en MAT y CAL, las coberturas de 75 % y 78 % por debajo del 80 % exigido, la ausencia de evidencia de pruebas funcionales, y como contexto la tendencia negativa del proceso (TMR, reaperturas, revisiones en rojo) y del proyecto.
2. **¿Qué módulos requieren intervención prioritaria?** **MAT** (1.º en el ranking: 3 críticos, 20 defectos, CC 30, cobertura 75 %) y **CAL** (2.º: 2 críticos, la mayor densidad con 6,40, CC 27, cobertura 78 %). En segundo plano está **REP** (18 defectos, densidad amarilla de 3,60 y CC 23 en aumento).
3. **¿Qué requisitos todavía no se pueden comprobar?** Las pruebas funcionales esenciales y el aislamiento técnico entre módulos (requisito previo para una liberación parcial).
4. **¿Qué incertidumbres deben resolverse antes de publicar?** El resultado real de las pruebas funcionales. Si los 55 defectos no críticos afectan a flujos esenciales. Si las correcciones de los críticos se mantienen sin reabrirse (con una tasa histórica del 28,6 %). La cobertura de ramas y de requisitos, que no se miden. La seguridad de AUT y el rendimiento de MAT en el periodo de matrícula, que tampoco se miden. Y la decisión presupuestaria para la iteración 5.
5. **¿Qué podría pasar si la dirección libera sin considerar el informe?** Fallos críticos en producción durante procesos sensibles: asignación de cupos y registro de notas, con impacto académico directo en los estudiantes y posibles errores en datos oficiales. Correcciones urgentes en producción con un proceso que hoy tarda más de 6 días por defecto y reabre casi 3 de cada 10. Más sobrecosto sobre un presupuesto casi agotado. Y pérdida de confianza de los usuarios y de la institución.

**No se inventaron resultados de pruebas funcionales ni se supuso el aislamiento técnico de los módulos.**

### 7.3 Simulación de priorización de mejoras (24 unidades)

**Combinación seleccionada: A + B + G = 10 + 8 + 6 = 24 unidades** (usa toda la capacidad).

| Indicador | Estado actual (it. 4) | Escenario hipotético | Condición |
|---|---|---|---|
| Críticos abiertos MAT | 3 | 0 (si se verifican y cierran los 3, sin críticos nuevos) | Podría cumplir |
| Críticos abiertos CAL | 2 | 0 (si se verifican y cierran los 2, sin críticos nuevos) | Podría cumplir |
| Inventario crítico total | 5 | **0** | Podría cumplir |
| Cobertura MAT | 75,0 % | 75,0 % (sin cambio: no se elige C) | Sigue sin cumplir |
| Cobertura CAL | 78,0 % | 78,0 % (sin cambio: no se elige D) | Sigue sin cumplir |
| Pruebas funcionales esenciales | No evaluable | Evidencia por obtener (G) | Pendiente del resultado real |

Cálculos de las alternativas evaluadas, con 3.400 y 2.100 líneas evaluables constantes:

- Con C: cobertura MAT = (2.550 + 200) / 3.400 = **80,88 %** (cumpliría).
- Con D: cobertura CAL = (1.638 + 100) / 2.100 = **82,76 %** (cumpliría).
- A MAT le faltan 170 líneas (2.720 − 2.550) para el 80 %; a CAL, 42 líneas (1.680 − 1.638).

| Alternativa (24 u) | Críticos | Cobertura MAT / CAL | Prueba funcional | Módulos que podrían cumplir las 3 condiciones (y validar aislamiento) |
|---|---|---|---|---|
| **A + B + G (elegida)** | 0 | 75,0 % / 78,0 % | Evidencia | AUT, ASI, REP (si aprueban las pruebas) |
| A + B + C | 0 | 80,9 % / 78,0 % | No evaluable | Ninguno |
| B + C + D + G | MAT 3 | 80,9 % / 82,8 % | Evidencia | AUT, CAL, ASI, REP (si aprueban las pruebas) |

**Justificación:**

- **Coherencia con el hallazgo H1:** H1 recomienda atacar A, B, C y D porque son los riesgos de MAT y CAL. La restricción de 24 unidades impide financiarlas todas en este ciclo; por eso se priorizan A + B (críticos) y G (condición funcional), y C, D, E y F quedan para el siguiente ciclo (23 unidades).
- **G es la única acción que desbloquea la condición 3.** Sin G, ningún módulo puede liberarse en la próxima revisión, haga lo que haga el equipo. Por eso descartamos A + B + C.
- **A y B atacan riesgos reales y conocidos** (5 defectos críticos en los dos módulos de criticidad alta más usados), mientras que C y D mejoran un indicador indirecto. Como argumentamos en la sección 3.3, la cobertura no garantiza ausencia de defectos. Además, las brechas de cobertura pendientes son pequeñas (170 y 42 líneas) y se pueden cerrar con 10 unidades en el siguiente ciclo.
- A y B incluyen **verificación** de la corrección, lo que mitiga el riesgo de reapertura (28,6 %).
- Consideramos B + C + D + G porque deja más módulos potencialmente liberables. Lo descartamos porque mantiene los 3 críticos de Matrícula, el módulo con mayor puntuación de riesgo y el proceso central del sistema académico.

**Acciones pendientes:** C (6), D (4), E (8) y F (5) = **23 unidades**. **Propuesta para la siguiente revisión:** C + D + F + E (23 ≤ 24), que cerraría la cobertura de MAT y CAL, atacaría la causa de proceso (revisión de PR) y la complejidad.

**Cómo se verificaría G sin inventar resultados:** con un acta de ejecución de las pruebas funcionales esenciales (casos, datos, resultado esperado y obtenido, evidencias), el porcentaje de casos ejecutados y el porcentaje de casos aprobados. Si alguna prueba falla, se registra como defecto y se clasifica su severidad.

**Comparación con el estado actual:**

- **Condiciones que podrían satisfacerse:** la 1 (cero críticos) para todos los módulos, sujeto a verificación real.
- **Condiciones que siguen pendientes:** la 2 para MAT y CAL, y la 3 hasta conocer el resultado de G.

**Costo de oportunidad:** al no elegir F, el proceso (revisión de PR al 60 %, reapertura del 28,6 %) se mantiene igual durante un ciclo más, y podrían aparecer nuevos defectos o reaperturas, incluso de los críticos corregidos. Al no elegir C y D, MAT y CAL seguirán sin poder liberarse en la próxima revisión, aunque sus críticos se cierren. Al no elegir E, la complejidad (CC 30 y 27) seguirá encareciendo cada corrección.

> **Importante:** estas cifras son hipótesis de intervención, no resultados ejecutados. Ninguna proyección sustituye una medición real al cierre de la siguiente iteración.

---

## 8. Actividad 7: plan de mejora continua

### 8.1 Acciones de seguimiento

| # | Problema detectado | Acción correctiva / preventiva | Responsable (rol) | Métrica de seguimiento | Línea base | Meta justificada | Evidencia de verificación |
|---|---|---|---|---|---|---|---|
| 1 | Críticos abiertos en MAT (3) y CAL (2) — *producto* | Corregir y verificar con pruebas de regresión (A, B) | Líder técnico y Desarrolladores | Críticos abiertos por módulo | MAT 3, CAL 2 (it. 4) | **0** al cierre de la it. 5 (condición obligatoria de la política) | Registro de cierre en el gestor de defectos + prueba de regresión asociada |
| 2 | Cobertura bajo el mínimo en MAT (75 %) y CAL (78 %) — *producto* | Ampliar pruebas unitarias e integración (C, D) | Analista QA | Cobertura de líneas por módulo | 75,0 % / 78,0 % | **≥ 80 %** (mínimo de criticidad alta; requiere +170 y +42 líneas) | Reporte de la herramienta de cobertura versionado en el repositorio |
| 3 | Sin evidencia de pruebas funcionales esenciales — *producto* | Diseñar, ejecutar y documentar la suite funcional esencial (G) | Líder QA | % de casos esenciales ejecutados y % aprobados | No evaluable (0 evidencia) | **100 % ejecutados y 100 % aprobados** (condición obligatoria) | Acta de ejecución firmada con casos, datos y resultados |
| 4 | Revisión de PR al 60 % — *proceso* | Revisión obligatoria en la rama principal (protección de rama) y checklist de revisión (F) | Líder técnico / Scrum Master | Cobertura de revisión de PR | 60,0 % | **≥ 90 %** (umbral verde), alcanzable con un bloqueo técnico de integración | Reporte del repositorio: PR fusionados con aprobación / total |
| 5 | Reapertura del 28,6 % — *proceso* | Criterio de cierre: el defecto solo se cierra con prueba que lo reproduzca y verificación de QA | Líder QA | Tasa de reapertura | 28,6 % | **≤ 20 %** en la it. 5 y **≤ 10 %** en la it. 6 (salir de rojo y luego llegar a verde) | Gestor de defectos: reabiertos / cerrados por iteración |
| 6 | TMR de 6,1 días — *proceso* | Triage diario de defectos por severidad y límite de defectos en curso por desarrollador | Scrum Master | Tiempo medio de resolución | 6,10 días | **≤ 5** en la it. 5 y **≤ 3** en la it. 6 | Gestor de defectos (fechas de registro y cierre) |
| 7 | CC máx. de 30 (MAT) y 27 (CAL) — *producto* | Refactorizar las unidades más complejas (E) y agregar una regla de análisis estático que alerte con CC > 25 | Líder técnico | CC máx. por módulo | 30 / 27 | **≤ 25** (salir de rojo) sin aumentar los defectos | Reporte de análisis estático (p. ej., SonarQube o lizard) por iteración |
| 8 | Cumplimiento del plan de calidad del 71,4 % — *proceso* | Reservar capacidad fija por iteración para actividades de calidad y no recortarlas por plazo | Product Owner / Scrum Master | % de cumplimiento del plan | 71,4 % | **≥ 90 %** (umbral verde) | Tablero del plan de calidad: completadas / previstas |
| 9 | Sobrecosto del 14,6 %, 91,7 % del presupuesto y brecha de −8 p.p. — *proyecto* | Replanificación formal con la dirección: priorizar el alcance pendiente (28 puntos) y negociar presupuesto o plazo | Jefe de proyecto | Desviación relativa de costo; brecha de avance | +14,6 %; −8 p.p. | Que la desviación de costo no siga creciendo (≤ +14,6 %) y que exista una decisión aprobada antes de iniciar la it. 5 | Acta de replanificación y reporte de costo de la it. 5 |

**Cómo y cuándo se mide:** todas las métricas se recalculan al cierre de cada iteración en el mismo dashboard (se agrega una fila a las hojas `Datos_*`). Las acciones 1 a 3 también se revisan en el siguiente comité de liberación.

**Qué haríamos si los resultados no mejoran:**

- Acciones 1 a 3: mantener la decisión «No autorizar» y escalar a la dirección con una estimación del esfuerzo restante.
- Acciones 4 a 6: hacer un análisis de causa raíz (5 porqués o Ishikawa) sobre una muestra de defectos reabiertos y PR no revisados, y probar una intervención distinta, por ejemplo programación en pareja en MAT y CAL.
- Acción 7: dividir los módulos en componentes más pequeños y planificar la refactorización como historias explícitas.
- Acción 8: reducir el alcance comprometido de la iteración antes que recortar calidad.
- Acción 9: replantear el alcance base con el patrocinador.

### 8.2 Propuesta de medición adicional

| Pregunta de calidad que hoy no se puede responder | Métrica o evidencia propuesta | Cómo obtener los datos | Decisión que ayudaría a tomar |
|---|---|---|---|
| ¿Es seguro el módulo de Autenticación (permisos, sesiones)? | Vulnerabilidades abiertas por severidad (críticas/altas) y % de controles OWASP ASVS verificados | Análisis estático de seguridad (SAST), análisis dinámico (DAST) y revisión de dependencias en el pipeline | Agregar «0 vulnerabilidades críticas o altas» como condición de liberación para AUT |
| ¿Soporta Matrícula el pico de concurrencia del periodo de matrícula? | Tiempo de respuesta p95 y tasa de errores bajo carga (usuarios concurrentes esperados) | Pruebas de carga (p. ej., JMeter o k6) en un entorno similar al de producción | Liberar o no antes del periodo de matrícula; dimensionar la infraestructura |
| ¿Las pruebas verifican realmente los requisitos y las decisiones lógicas? | Cobertura de requisitos (requisitos con al menos una prueba funcional aprobada) y cobertura de ramas | Matriz de trazabilidad requisito–prueba y herramienta de cobertura con medición de ramas | Saber si una cobertura de líneas alta es confiable; enfocar pruebas en requisitos sin cubrir |

### 8.3 Reflexión del equipo

1. **¿Qué diferencia existe entre medir y gestionar la calidad?** Medir es obtener datos y calcular indicadores, como saber que la reapertura es del 28,6 %. Gestionar es usar esa información para decidir, actuar, asignar responsables y verificar si la acción funcionó: definir criterios de cierre, fijar una meta de ≤ 20 % y volver a medir. Medir sin gestionar produce reportes. En este caso, los datos ya mostraban el deterioro desde la iteración 3 y nadie actuó.
2. **¿Qué métrica podría ser engañosa si se interpreta de forma aislada?** La **cobertura global de líneas**. Su 83,3 % sugiere que el sistema está listo, pero oculta que MAT y CAL incumplen, que no mide ramas ni requisitos, y que REP tiene 90 % de cobertura con 18 defectos abiertos. También engañan el **número de defectos cerrados** (sube, pero el inventario crece) y el **avance del 72 %** (no dice nada de la calidad).
3. **¿Cómo podría un equipo manipular un indicador?** Algunos ejemplos:
   - Escribir pruebas sin aserciones que solo ejecutan líneas, para subir la cobertura.
   - Reclasificar defectos críticos como mayores para cumplir «cero críticos».
   - Cerrar defectos de forma prematura para bajar el TMR, o abrir uno nuevo en lugar de reabrir el original para bajar la tasa de reapertura.
   - Aprobar PR sin revisarlos realmente para subir la cobertura de revisión.
   - Inflar los puntos de historia para aparentar más avance.
   - Reducir las actividades previstas del plan para subir el porcentaje de cumplimiento.
4. **¿Qué medidas adoptaríamos para evitarlo?** Algunas medidas:
   - Usar métricas complementarias que se controlen entre sí, por ejemplo cobertura con densidad y pruebas funcionales, o cierres con reaperturas.
   - Definir criterios explícitos de severidad y auditar una muestra de reclasificaciones.
   - Revisar la calidad de las pruebas (pruebas de mutación o revisión de aserciones).
   - Automatizar la recolección de datos desde las herramientas (repositorio, gestor de defectos, CI) para evitar registros manuales.
   - No vincular métricas a evaluaciones individuales ni a sanciones, para no incentivar la manipulación (ley de Goodhart).
   - Fijar las metas y el plan al inicio de cada iteración y no modificarlos después.
   - Presentar siempre el dato con su contexto e interpretación, no como cifra aislada.

---

## 9. Conclusiones

- **Los datos no respaldan la afirmación de que el sistema está listo para producción.** Dos condiciones obligatorias no se cumplen y la tercera no se puede evaluar. Recomendación: **no autorizar todavía**.
- La percepción de la dirección se basa en indicadores **agregados** (cobertura global de 83,3 %, más trabajo realizado) que ocultan riesgos **localizados**: MAT y CAL concentran todos los críticos, la mayor complejidad y la cobertura insuficiente. Por su parte, la percepción de los desarrolladores («resolver defectos es cada vez más complicado») sí está respaldada por los datos: TMR +204,8 %, reapertura del 28,6 % y CC en aumento.
- El **proceso** muestra un deterioro sostenido en todos sus indicadores, que coincide con presión de plazo y costo en el **proyecto** (−8 p.p., +14,6 %, 91,7 % del presupuesto). Aunque es una correlación, apunta a un posible círculo vicioso que se debe cortar con controles que no dependan del plazo.
- Con la capacidad de 24 unidades, la combinación **A + B + G** elimina los riesgos críticos conocidos y habilita la evaluación de la condición funcional. En la siguiente revisión se completarían C, D, F y E (23 unidades).
- Medir sirvió para convertir opiniones en evidencia: **no se trata de tener más indicadores, sino de saber qué medir, cómo interpretarlo y qué decidir con ello.**

---

## 10. Criterios de cálculo y reproducibilidad

- **Datos originales:** se copiaron sin modificar a las hojas `Datos_Producto`, `Datos_Proceso`, `Datos_Proyecto` y `Modulos`, en texto azul.
- **Cálculos:** con fórmulas de Excel en las hojas `Calc_Producto`, `Globales`, `Calc_Proceso`, `Calc_Proyecto`, `Ranking`, `Liberacion` y `Simulacion`. El libro no tiene macros y es compatible con Excel y LibreOffice Calc.
- **Umbrales:** se parametrizan en `Parametros` y se evalúan con valores sin redondear (por ejemplo, la densidad de MAT en la iteración 4 es 5,000, amarillo; la brecha de la iteración 2 es −5, amarillo).
- **Defectos abiertos:** se tratan como inventario al cierre de cada iteración y nunca se suman entre iteraciones. Esfuerzo y costo son acumulados y no se vuelven a sumar.
- **Globales:** se calculan ponderados (Σ / Σ), nunca como promedios simples.
- **Proporción crítica:** se reporta «No aplica» si un módulo no tiene defectos abiertos. En los datos no ocurre, pero la fórmula lo contempla.
- **Instrucciones:** ver `README.md` en la carpeta de entrega.

## 11. Nota sobre el uso de inteligencia artificial

El equipo usó un asistente de IA (Claude, de Anthropic) como apoyo para organizar el análisis, proponer la estructura del informe y generar el libro de cálculo con sus fórmulas. **Verificación realizada por el equipo:** recalculamos de forma independiente al menos un indicador de cada tipo (densidad de CAL it. 4 = 16 / 2,5 = 6,40; TMR it. 4 = 128 / 21 = 6,10; desviación de costo it. 4 = 1.400 / 9.600 = 14,6 %), reconstruimos el inventario de defectos de las cuatro iteraciones (47 → 51 → 56 → 60) y comprobamos que coincide con la suma por módulo, revisamos que las fórmulas del libro referencian las celdas de datos originales y contrastamos el ranking, la simulación y la decisión de liberación con los umbrales de la política. También verificamos que el informe y el libro presentan las mismas cifras. El equipo asume la responsabilidad por los cálculos, las interpretaciones y las decisiones presentadas.
