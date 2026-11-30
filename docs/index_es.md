<div align="center">


# Evaluación de Impacto de IA en un Caso Hipotético: AgroClima AI
**Pedro Trujillo Vargas**
pe.trujillo@uniandes.edu.co 
**Maestría en Inteligencia Artificial**
**Universidad de Los Andes**
**Ética de la IA**

</div>

**Sistema evaluado:** AgroClima AI — sistema de recomendaciones agrícolas
**Solicitante:** Ministerio de Agricultura (área jurídica, comité de ética y equipo técnico), en alianza con una universidad pública, una federación agrícola y una empresa tecnológica
**Evaluación:** Evaluación de Impacto de IA (evaluación independiente, pre-deploy y pre-expansión)
**Jurisdicción:** República de Colombia
**Fecha:** 25 de noviembre de 2026 · **Versión:** 1.2
**Metodología:** AI Impact Assessment (AIIA) v2.0, complementada con el Impact Assessment Fundamental Rights and Algorithms (FRAIA) y el Toolkit Ético-Legal, adaptadas al marco legal colombiano vigente
**Estado del sistema evaluado:** plan piloto en operación; se solicita evaluación previa a la expansión nacional y al uso como insumo de priorización de créditos, subsidios, seguros agropecuarios y asistencia técnica

> **Aviso de confidencialidad y uso.** Este documento contiene información relevante para la gobernanza del sistema. La versión íntegra está sujeta al derecho de acceso a la información pública (Ley 1712 de 2014) con las excepciones legales aplicables. La publicación del resumen y de los hallazgos principales es obligatoria para los usos que la Directiva Conjunta 007 de 2025 exige.


---

## Resumen

AgroClima AI es un sistema de IA del Ministerio de Agricultura de Colombia, en alianza con una universidad pública, una federación agrícola y una empresa tecnológica, que recomienda fechas de siembra, cantidades de fertilizante y alertas climáticas y fitosanitarias a pequeños y medianos productores, y predice rendimientos; el Ministerio planea escalarlo a nivel nacional y usarlo para priorizar créditos, subsidios, seguros y asistencia técnica. Se aplica la metodología AIIA v2.0, complementada con FRAIA y un toolkit ético-legal, adaptada al marco colombiano (Ley 1581/2012, Circular 002/2024, T-067/2025, Directiva 007/2025). Riesgos principales: datos escasos o no representativos, exclusión de productores sin conectividad, discriminación algorítmica en la asignación de beneficios, protección insuficiente de datos personales y ausencia documentada de explicabilidad y de mecanismos de objeción. Beneficios principales: alertas tempranas oportunas y fertilización optimizada. **Decisión: aprobar solo un piloto limitado de la función de recomendación; diferir la priorización hasta cumplir condiciones y reevaluar.**

## Marco teórico

El marco teórico no es una revisión de literatura aislada: cada concepto se vincula con una dimensión concreta de la evaluación de AgroClima AI.

### 1.1 Inteligencia artificial responsable

La IA responsable es un enfoque que exige alinear el diseño, la implementación y el uso de sistemas de IA con derechos humanos, dignidad y bienestar social, verificables a lo largo del ciclo de vida (OECD, 2019; UNESCO, 2021). Para AgroClima AI implica que la afirmación del Ministerio de "beneficio social" no es suficiente: el beneficio debe documentarse, medirse y distribuirse de manera no discriminatoria. El enfoque sociotécnico (Dignum y Dignum, 2018) exige además analizar los efectos del sistema junto con su contexto institucional y cultural, no solo su desempeño técnico. La Política Nacional de IA de Colombia (CONPES 4144 de 2025) adopta explícitamente los ejes de ética, gobernanza y mitigación de riesgos, y orienta este informe.

### 1.2 Ética aplicada de la IA: dignidad, autonomía y no maleficencia

La ética aplicada de la IA examina cómo las decisiones tecnológicas concretas afectan a personas concretas (Floridi et al., 2018). La dignidad de las personas y la búsqueda de la justicia son fines del Estado colombiano (art. 1 y 2 de la Constitución). El criterio de no maleficencia exige preguntarse no solo si el sistema "funciona", sino si puede causar daño incluso operando según diseño: un modelo preciso en promedio puede ser sistemáticamente poco confiable para productores de zonas sin cobertura de datos. El enfoque de integridad moral (Kaptein y Wempe) añade que las decisiones éticas deben ser consistentes entre sí y entre el discurso institucional y la práctica: las preocupaciones expresadas por las organizaciones campesinas no pueden ser archivadas sin respuesta verificable.

### 1.3 Responsabilidad algorítmica (accountability)

La accountability algorítmica exige que cada resultado de un sistema automatizado sea atribuible a personas e instituciones con capacidad de responder por él (Mittelstadt et al., 2016). En un consorcio de cuatro entidades (Ministerio, universidad, federación, empresa tecnológica), la atribución difusa es un riesgo de gobernanza en sí mismo. La sentencia T-067 de 2025 y la Directiva Conjunta 007 de 2025 materializan este principio al ordenar al Estado transparencia activa y pasiva sobre sus sistemas algorítmicos, y la Circular 002 de 2024 de la SIC exige "responsabilidad demostrada" en el tratamiento de datos con IA.

### 1.4 Transparencia algorítmica y acceso a la información

La Corte Constitucional (T-067 de 2025) definió la transparencia algorítmica como "la disponibilidad de información sobre sistemas de algoritmos que permite conocer su operación y valorar su rendimiento", con dos facetas: activa (publicación periódica de información sobre diseño y funcionamiento) y pasiva (respuesta comprensible a solicitudes). La Directiva Conjunta 007 de 2025 fija el contenido mínimo de divulgación y, para los sistemas que asignan beneficios o subsidios o afectan a poblaciones vulnerables (art. 13), exige además publicar criterios de decisión, explicación del uso, análisis de impacto algorítmico previo al despliegue, medidas de mitigación y procedimientos de objeción (art. 14). Esta es la base normativa colombiana directa de la presente evaluación y de la Sección F.

### 1.5 XAI y el derecho a la explicación

La literatura de XAI distingue explicaciones pre-hoc (diseño interpretable), post-hoc (métodos sobre modelos opacos) y a nivel de instancia (¿por qué esta salida, para este predio?) (Doshi et al., 2020). Crabtree et al. (2018) advierten que un "derecho a la explicación" formulado en abstracto puede ser contraproducente si no se vincula con intervenciones humanas efectivas y con rendición de cuentas. La Directiva 007 de 2025 (art. 17) reconoce que, cuando no es viable publicar el código fuente, debe existir una "explicación significativa" en lenguaje claro. Para AgroClima AI se requieren explicaciones diferenciadas por audiencia: el productor, el extensionista, el auditor y la entidad de control (Sección F.2).

### 1.6 Sesgo algorítmico, justicia y discriminación

El sesgo puede ser preexistente (heredado de los datos y de la sociedad), técnico (diseño) o emergente (contexto de uso) (Friedman y Nissenbaum, 1996). La investigación sobre discriminación por impacto dispar muestra que un sistema puede ser discriminatorio por efecto sobre un grupo aunque no lo sea por intención ni por variables explícitas (Barocas y Selbst, 2016; ProPublica, 2016). Las métricas de justicia (equidad demográfica, igualdad de oportunidades, calibración) son incompatibles entre sí en condiciones generales, por lo que elegir métricas es una decisión política que debe documentarse (Calders y Verwer, 2010; Chouldechova, 2017; Hardt, Price y Srebro, 2016; Kleinberg, Mullainathan y Raghavan, 2017). En AgroClima AI, el riesgo relevante es estructural: si los datos históricos provienen mayoritariamente de predios tecnificados y conectados, el modelo puede "desconocer" a comunidades rurales, indígenas y afrodescendientes y, en la priorización de subsidios, reproducir o agravar exclusiones (Secciones D y E.2). El escándalo de los beneficios de cuidado infantil en Países Bajos (Amnesty International, 2021) documenta las consecuencias cuando un sistema algorítmico usa factores proxy (la nacionalidad como factor de riesgo de fraude) contra familias de origen antillano y de bajos ingresos, sin canal efectivo de objeción: acusaciones infundadas durante años, deudas, desalojos y la caída del gabinete en 2021. Es el precedente más claro de que la discriminación por impacto y la opacidad son riesgos reales, no hipotéticos.

### 1.7 Privacidad y protección de datos personales

El tratamiento de datos personales en Colombia rige por la Ley 1581 de 2012 y el Decreto 1377 de 2013, con la SIC como autoridad de vigilancia. La Circular Externa 002 de 2024 de la SIC extiende estos principios a los sistemas de IA: ponderación por idoneidad, necesidad, razonabilidad y proporcionalidad; estudio de impacto de privacidad documentado cuando el riesgo es alto; veracidad y calidad de los datos; y derecho de los titulares a informarse sobre el tratamiento "en cualquier momento y sin restricciones". Las Recomendaciones de la Red Iberoamericana de Protección de Datos (2019) para IA suman: limitación de finalidad y prohibición de reutilización comercial sin nueva base jurídica, punto central ante el temor documentado de las organizaciones campesinas a que los datos sean usados por aseguradoras, bancos y compradores.

### 1.8 Derechos fundamentales, igualdad y protección especial

El FRAIA (Ministerio de Interior y Reino de las Relaciones, Países Bajos, 2022) organiza el análisis en cuatro clusters de derechos: derechos relativos a la persona, derechos de libertad, derechos de igualdad y derechos procedimentales. A los derechos de igualdad (art. 13 CP) y al debido proceso (art. 29 CP) se suman, para AgroClima AI, la protección constitucional de comunidades indígenas (art. 330 CP, Ley 70 de 1993, Convenio 169 de la OIT aprobado por Ley 21 de 1991) y el enfoque diferencial exigido por el PND (Ley 2294 de 2023). El derecho a la consulta previa aplica cuando una medida afecta directamente a comunidades étnicas: una política nacional de asignación de apoyos agrícolas basada en un sistema algorítmico puede entrar en ese ámbito, y debe evaluarse caso a caso con las comunidades afectadas.

### 1.9 Supervisión humana

La supervisión humana significativa exige que una persona competente pueda comprender el sistema, intervenir, corregir o sobrecribir sus resultados, y rendir cuentas (análogo al art. 14 del Reglamento (UE) 2024/1689, usado aquí como referencia analítica y no como ley aplicable). En Colombia, la sentencia T-323 de 2024 fijó doce criterios para el uso de IA en la rama judicial, entre ellos la "no sustitución de la racionalidad humana", la transparencia y el control humano, y ordenó expedir las guías correspondientes; el Acuerdo PCSJA24-12243 de 2024 las operativizó y atribuye al funcionario judicial toda decisión tomada con apoyo de IA. Este estándar se aplica a las decisiones de priorización del Ministerio: el score del sistema es insumo, no decisión.

### 1.10 Gobernanza de la IA y gestión del riesgo

La gobernanza de la IA distribuye responsabilidades entre desarrolladores, proveedores, implementadores y supervisores a lo largo del ciclo de vida (CONPES 4144 de 2025; NIST, 2023; ISO/IEC, 2023). El método de gestión del riesgo de este informe sigue el AIIA v2.0: clasificación por nivel (aplicable como referencia; en Colombia rige la Directiva 007 de 2025), evaluación inherente y residual, y tratamiento por reducción, evitación o aceptación documentada (Secciones D y registro de riesgos). El análisis de riesgos de la AIIA v2.0, al igual que el FRAIA, se realiza con equipo multidisciplinario, no solo técnico.

### 1.11 Proporcionalidad y necesidad

La AIIA v2.0 hace de la proporcionalidad la pregunta central de su Parte A: ¿es el uso de IA proporcional al problema y existen medios menos radicales para lograr el objetivo? (AIIA v2.0, cap. 3). La Circular 002 de 2024 opera un test de cuatro criterios (idoneidad, necesidad, razonabilidad, proporcionalidad estricta) que se aplica en la Sección B a cada función del sistema por separado, porque la función de recomendación y la función de priorización tienen perfiles de riesgo distintos.

### 1.12 Bien común, participación y déficit democrático

Coeckelbergh (2024) argumenta que la afirmación de que la IA debe servir al "bien común" esconde quién lo define y bajo qué procedimiento; el déficit democrático de la gobernanza actual se reduce con ciudadanía activa y deliberación, no solo con auditorías técnicas. Para AgroClima AI, esto se traduce en que las organizaciones campesinas, la federación agrícola y las comunidades étnicas no son "usuarios" sino titulares de decisiones sobre el alcance del sistema (Secciones G.4 y H).

### 1.13 Sostenibilidad ambiental

El AIIA v2.0 (cap. 2.2) exige evaluar la huella ecológica del ciclo de vida del sistema (energía, agua, materiales) y considerar modelos más simples cuando alcancen el mismo fin. Aunque las cifras de consumo no son hoy estandarizables, el principio orienta: predecir calendarios de siembra y fertilización con datos tabulares es factible con modelos compactos; la incorporación de imágenes satelitales exige documentar el costo computacional del reentrenamiento periódico (Secciones E.5 y G.1).

### 1.14 Adaptación metodológica al contexto colombiano

La AIIA v2.0 fue elaborada para el sector público neerlandés y remite al Reglamento (UE) 2024/1689 como referencia de niveles de riesgo. En Colombia no existe todavía ley integral de IA (la sentencia C-212 de 2026 lo confirma, y hay en trámite el PL 025 de 2026 Cámara y el PL 065 de 2026 Senado); la base vinculante son la Ley 1581 de 2012, el Decreto 1377 de 2013, la Ley 1712 de 2014, la Circular 002 de 2024 de la SIC, la sentencia T-067 de 2025, la Directiva Conjunta 007 de 2025, el Convenio 169 de la OIT y la jurisprudencia constitucional. Se conserva la estructura y las preguntas de la AIIA v2.0 y del FRAIA; se sustituyen las remisiones legales neerlandesas por las colombianas, y la clasificación del AI Act se usa como referencia analítica (Sección D), no como clasificación legal aplicable. El toolkit ético-legal (Flórez Rojas, s.f.) aporta la estructura de chequeo en cuatro categorías (organizacional, desarrollo, ético-legal y pruebas) que se integra en las Secciones B, C, E, G y en la matriz de trazabilidad.

## Introducción y alcance (Sección A)

AgroClima AI es un sistema de IA en plan piloto que genera recomendaciones agrícolas (siembra, fertilización, alertas, rendimiento) para pequeños y medianos productores, a partir de datos climáticos, de suelo, satelitales, de predios y de prácticas productivas. El Ministerio de Agricultura, en alianza con una universidad pública, una federación agrícola y una empresa tecnológica, solicita evaluar su impacto antes de la expansión nacional y de su uso para priorizar créditos, subsidios, seguros y asistencia técnica.

**Objetivo.** Determinar si el uso del sistema es necesario, proporcional, jurídicamente admisible y éticamente aceptable, y fijar las condiciones y salvaguardas de cada fase.

**Poblaciones afectadas.** Directamente: productores titulares y extensionistas y técnicos agrícolas. Indirectamente: comunidades campesinas, indígenas y afrodescendientes con menor conectividad; aseguradoras, bancos y compradores en un uso secundario de los datos; la entidad que asigna recursos.

**Alcance.** Incluye el ciclo piloto hasta la producción nacional y ambas funciones (recomendación y priorización). Excluye la gestión financiera interna de cada predio y los sistemas de terceros que consuman las salidas.

**Limitaciones.** No consta documentación técnica del modelo, métricas de validación, consentimientos, controles de seguridad ni definición de responsabilidades; los vacíos se listan en el Anexo B y condicionan la decisión.

## Finalidad, necesidad y justificación del uso de IA (Sección B)

**Problema.** La variabilidad climática afecta a los pequeños y medianos productores, y el acceso a asesoría técnica es irregular: hay zonas con estación meteorológica cercana y datos ricos, y zonas de baja cobertura donde la información llega tarde o no llega. El equipo técnico reconoce que el modelo funciona mejor donde hay suficientes datos.

**Objetivo principal.** Entregar recomendaciones agrícolas localizadas y oportunas. **Objetivos secundarios:** reducir pérdidas por clima y plagas, optimizar fertilizantes, predecir rendimiento y, en la fase de expansión, priorizar productores para asistencia técnica, créditos, subsidios y seguros.

**¿Por qué IA?** El problema combina muchas variables (clima, suelo, cultivo, historial, hídrica) con patrones temporales que exceden el análisis manual homogéneo en todo el territorio; el aprendizaje automático generaliza de datos históricos y se actualiza. Una alternativa no-IA es viable: normas agropecuarias zonales, boletines climáticos y visita técnica. La IA aporta escala y personalización, pero no reemplaza la extensión rural.

**Necesidad y proporcionalidad (test de la Circular 002 de 2024).** *Recomendación:* idónea y proporcional si queda como apoyo al productor y al extensionista, con supervisión humana y canales no digitales; el beneficio esperado supera razonablemente los riesgos, mitigables. *Priorización de beneficios públicos:* la necesidad aún no está demostrada. Asignar créditos y subsidios con base en un score algorítmico afecta el acceso a servicios públicos esenciales y el debido proceso (art. 29 CP); la eficiencia en la asignación no justifica, por sí sola, una decisión automatizada sobre personas. El beneficio alegado es compatible con el PND (Ley 2294 de 2023), pero la proporcionalidad solo se alcanza con criterios públicos, revisión humana y garantías de no discriminación, hoy ausentes. **Conclusión:** la función de recomendación es necesaria y proporcional bajo condiciones; la de priorización, no, en el estado actual de evidencia.

## Descripción del sistema y su contexto de uso (Sección C)

**Tipo de tecnología.** Sistema de aprendizaje automático con cinco familias de salida: predicción de rendimiento (regresión), alertas tempranas (clasificación/detección de anomalías), fecha de siembra y cantidad de fertilizante (optimización condicionada), y priorización de productores (scoring). La arquitectura específica, el proveedor y los modelos no están documentados; se asume un sistema híbrido de modelos tabulares y, eventualmente, de imágenes satelitales.

**Fuentes de datos.** Estaciones meteorológicas e imágenes satelitales (terceros), registros de suelos y predios, historial de cosechas y rendimientos, prácticas de fertilización, fechas de siembra, disponibilidad hídrica, reportes de plagas, registros de técnicos agrícolas y formularios diligenciados por productores o extensionistas.

**Datos personales y sensibles.** Identidad de los productores, ubicación geográfica del predio (georreferenciación), datos productivos y económicos (cosechas, rendimientos), que permiten inferir información patrimonial. Podría inferirse, además, condición étnica por territorio (dato sensible bajo la Ley 1581 de 2012) y perfil de riesgo de crédito si se habilita la priorización.

**Recolección y almacenamiento.** Formularios y registros transmitidos a la plataforma; hosting, retención y seguridad no documentados (Anexo B).

**Actores y responsabilidades.** Ministerio de Agricultura: responsable del tratamiento y de las decisiones. Empresa tecnológica: desarrolladora; su rol como encargado del tratamiento no está documentado contractualmente. Universidad pública: investigación y, propuesto, evaluación independiente. Federación agrícola: representación y canal con comunidades. Extensionistas: recolectores. Reguladores: SIC (datos), Procuraduría y Defensoría (Directiva 007), Contraloría (recursos públicos).

**Participación de afectados.** El caso documenta preocupación expresada por organizaciones campesinas y asociaciones de productores; no documenta proceso de consulta ni diseño participativo (Anexo B).

### C.1 Mapa conceptual de datos y responsabilidades

La figura 1 identifica a los titulares de la información, al responsable y al encargado del tratamiento, las fuentes externas, la capa de datos y modelo, y el flujo de uso secundario potencial (no documentado, sin base legal) hacia aseguradoras, bancos y compradores.

![Figura 1. Mapa conceptual de datos y responsabilidades — AgroClima AI](diagrams/conceptual-data-map.svg)

Fuente: elaboración propia.

### C.2 Análisis del flujo de datos personales

La figura 2 representa el ciclo de los datos personales en diez etapas, con el límite organizacional del Ministerio, los servicios externos (clima, satélites, cómputo) y las etapas no documentadas (hosting, bitácoras) señaladas en rojo. Ningún flujo se representa como implementado salvo que lo evidencie el caso de estudio.

![Figura 2. Flujo del ciclo de vida de datos personales — AgroClima AI](diagrams/personal-data-flow.svg)

Fuente: elaboración propia.

## Clasificación del nivel de riesgo (Sección D)

**Método.** Se aplica el procedimiento de la AIIA v2.0 (Anexo 1), que replica los niveles del Reglamento (UE) 2024/1689 como referencia, y los clusters de derechos del FRAIA. En Colombia este nivel no es una clasificación legal: no hay ley de IA (C-212/2026); la obligación vinculante es la Directiva 007 de 2025: su art. 13 somete a divulgación reforzada al sistema que "evalúe, priorice y determine la asignación o denegación de beneficios, subsidios, apoyos o servicios" o afecte poblaciones vulnerables; su art. 14 exige análisis de impacto previo al despliegue.

**Preguntas clave (AIIA Anexo 1).** *Riesgo inaceptable:* no hay manipulación subliminal, social scoring en sentido del art. 5 del AI Act ni biometría prohibida → descartado. *Alto riesgo:* la priorización perfila personas con datos personales y condiciona el acceso a servicios públicos esenciales (subsidios, asistencia técnica, seguros) → sí, por ambas vías. La recomendación, sola, no entra en alto riesgo, pero usa datos personales y afecta decisiones económicas de los titulares → transparencia en cualquier caso.

**D.1 Riesgo inherente.** Alto en el sistema completo; muy alto para la priorización: exposición nacional, poblaciones vulnerables, datos de cobertura desigual, ausencia de salvaguardas verificadas y daño potencial irreversible en siembra y créditos.

**D.2 Riesgo residual.** Sin medidas implementadas ni verificadas, el residual es igual al inherente; las salvaguardas de la Sección G son *propuestas*. Si se implementaran y verificaran, el residuo estimado de la recomendación bajaría a medio; el de la priorización seguiría alto sin due process algorítmico completo.

**D.3 Salvaguardas.** *Legales:* marco vigente (Ley 1581 de 2012; Circular 002 de 2024; T-067/2025; Directiva 007/2025; Convenio 169). *Técnicas:* no documentadas (sesgo, explicabilidad, bitácoras, seguridad). *Organizacionales:* equipo multidisciplinario existente (jurídico, ética, técnico); responsabilidades y auditoría no documentadas.

**D.4 Decisiones de tratamiento.** Se evita la priorización automatizada hasta verificar mitigaciones (R-03); se reducen datos y exclusión con umbral de cobertura y canales no digitales (R-01, R-02); se reduce el due process con explicaciones y revisión humana (R-07); se acepta R-10 (huella ambiental, baja), con responsable y monitoreo. La tabla D-1 resume.

**Tabla D-1. Decisiones de tratamiento de riesgos significativos**

| Riesgo | Tratamiento | Justificación breve |
|---|---|---|
| R-01 Datos no representativos | Reducir | Umbral de cobertura + validación por subgrupo + advertencia en la salida |
| R-02 Exclusión por conectividad | Reducir | Canales no digitales, extensión in situ, inclusión explícita en el diseño |
| R-03 Discriminación en priorización | Evitar (diferir) | Alto riesgo sin due process algorítmico; reevaluar antes de habilitar |
| R-04 Uso secundario de datos | Reducir | Limitación de finalidad contractual y legal; consentimiento para cada uso |
| R-07 Ausencia de explicación/objeción | Reducir | Explicaciones por audiencia + canal de objeción (Directiva 007 arts. 9-14) |
| R-10 Huella ambiental | Aceptar | Riesgo bajo; responsable: Ministerio; monitoreo: medición anual de energía |

## Impactos esperados: beneficios, riesgos y derechos afectados (Sección E)

Efectos positivos y negativos para individuos, grupos, la institución y la sociedad. Doce riesgos (registro en la sección de apoyo) y tres beneficios; se indican derechos o grupos afectados, por fallo y por diseño.

### E.1 Riesgos técnicos

R-01 **Datos escasos o no representativos:** en zonas de baja cobertura el modelo es menos confiable (reconocido por el equipo técnico); si provienen de predios tecnificados, la inferencia generaliza mal (afecta: información veraz, Ley 1581/2012; no discriminación, art. 13 CP; comunidades rurales, indígenas y afrodescendientes). R-05 **Degradación:** el cambio climático altera las distribuciones de entrenamiento; sin reentrenamiento, las recomendaciones envejecen. R-08 **Seguridad:** acceso no autorizado o envenenamiento de datos de predios; afecta intimidad y seguridad.

### E.2 Riesgos éticos

R-02 **Exclusión digital:** sin internet, teléfonos ni asistencia técnica, productores quedan fuera y predios tecnificados, favorecidos (igualdad, art. 13 CP; no discriminación, Ley 1482/2011). R-03 **Discriminación en priorización:** impacto dispar sobre grupos por efecto, sin variables étnicas explícitas (Barocas y Selbst, 2016; Ramírez-Bustamante y Páez, s. f.); estigmatización territorial. R-06 **Tensión con conocimiento tradicional:** erosiona la autonomía del productor y el saber campesino.

### E.3 Riesgos legales

R-04 **Tratamiento sin base legal documentada:** no consta aviso, autorización ni limitación de finalidad; riesgo de reutilización por aseguradoras, bancos, compradores (Ley 1581/2012; Circular 002/2024; RIPD, 2019). R-07 **Due process:** una decisión basada en un score sin explicación, revisión humana ni canal de objeción vulnera el debido proceso (art. 29 CP) y la transparencia algorítmica (T-067/2025; Directiva 007/2025); brecha estructural: de 409 sistemas estatales, solo 6 tienen canal de objeción completo (Condor y Pérez, 2026). R-11 **Incumplimiento de la Directiva 007/2025:** vigente desde el 30-09-2025; reporte septiembre 2026 – febrero 2027, resultados en marzo de 2027.

### E.4 Riesgos sociales

R-12 **Pérdida de confianza:** fallos visibles o usos no declarados erosionan la confianza en la institución y la extensión rural; beneficios y daños distribuidos desigualmente reproducen brechas territoriales (Ley 2294/2023).

### E.5 Riesgos ambientales y de sostenibilidad

R-10 **Huella de computación:** el reentrenamiento con imágenes satelitales consume energía y agua; riesgo bajo con modelos compactos y consumo documentado (AIIA v2.0, cap. 2.2); co-beneficio de la fertilización: por medir.

### E.6 Beneficios potenciales

B-01 **Alertas tempranas oportunas** (zonas cubiertas; evidencia: alertas vs. eventos reales; indicadores: anticipación, % de alertas con acción, pérdida evitada). B-02 **Fertilización optimizada** (productores y ambiente; evidencia: dosis aplicadas vs. recomendadas; indicadores: kg/ha, costo/ha, rendimiento). B-03 **Asistencia técnica mejor dirigida**, condicionada a una selección independiente de la calidad de datos reportados (R-02); indicador: visitas en zonas sin conectividad. Ninguno está medido: son esperados, no logrados.

## Transparencia, explicabilidad y derecho a impugnar (Sección F)

### F.1 Transparencia del sistema

Deben publicarse, en lenguaje claro, con actualización anual (Directiva 007/2025, art. 9): nombre y propósito; función institucional y rol del sistema; estado (piloto/producción/suspensión); si usa datos personales y qué categorías; si lo desarrolló un tercero y quién; canales de objeción e información. Para priorización de beneficios (art. 13) se publican además: criterios de decisión (variables y ponderaciones generales), explicación del porqué de la automatización, resumen del análisis de impacto (este informe), medidas de mitigación, procedimientos de objeción con plazos, y tipo y origen de los datos de entrenamiento. Quedan prohibidos los usos no declarados (reventa o cesión de datos a terceros comerciales) y los no validados (zonas sin cobertura de datos).

### F.2 Explicabilidad de los resultados

Por audiencia: (i) *productor y extensionista:* factores legibles de cada recomendación ("basado en lluvias previstas, tipo de suelo y cosechas previas de la zona"), con advertencia de incertidumbre si la cobertura de datos es baja; (ii) *desarrolladores:* ficha de modelo, métricas por subgrupo, sensibilidad; (iii) *auditores y controladores:* bitácoras, snapshot de datos y versión del modelo para reconstruir cualquier salida; (iv) *Ministerio y entidades de control:* resumen de hallazgos y riesgos de esta AIIA. Exponer código o parámetros no equivale a explicar (T-067/2025; Crabtree et al., 2018): la explicación debe ser oportuna, proporcional a la audiencia y suficiente para intervenir (Directiva 007/2025, art. 17).

### F.3 Derecho a impugnar y revisión humana

Los productores deben poder: saber que su caso pasó por un sistema de IA y solicitar información del tratamiento (Ley 1581/2012; Circular 002/2024); recibir la explicación de la recomendación o del score; rectificar datos inexactos (rectificación y supresión); exigir revisión humana de cualquier decisión de priorización de crédito, subsidio o asistencia, por personal competente y facultado para apartarse del resultado del sistema (T-323/2024; Acuerdo PCSJA24-12243/2024: la decisión es del funcionario); impugnar por el canal de la Directiva 007/2025 (art. 12) con plazos públicos; y escalar a PQRS, Procuraduría y tutela (art. 86 CP) si la afectación es de derechos fundamentales.

### F.4 Responsabilidad y trazabilidad

Mecanismos: registro de decisiones con versión de modelo, entradas y resultado; control de versiones de datos y modelos; bitácoras de incidentes y objeciones con seguimiento; asignación explícita de responsabilidad (Ministerio: responsable final; empresa tecnológica: encargado bajo contrato con confidencialidad y limitación de finalidad; universidad: auditoría independiente; Defensoría/Procuraduría: vigilancia); revisión anual de la AIIA y ante cambio significativo (Anexo A, fase 5). Transparencia del sistema, explicabilidad de las salidas y accountability de las personas son tres capas distintas; todas deben existir.

## Medidas de mitigación y condiciones de uso (Sección G)

Se proponen controles preventivos, detectives y reactivos en cuatro grupos mapeados al registro. Ninguno está verificado como implementado; todos requieren responsable y plazo.

**G.1 Técnicas (preventivas/detectivas):** umbral de cobertura mínima de datos por zona para recomendar (R-01); validación de precisión por subgrupo cada ciclo (R-01–R-03); explicaciones de instancia en lenguaje claro con advertencia de incertidumbre (R-07); bitácoras y versionado (R-07, F.4); seguridad, acceso y cifrado (R-08); evaluación pre-despliegue y reentrenamiento planificado con monitoreo de deriva (R-05). *Responsable:* empresa tecnológica bajo supervisión del Ministerio; *verificación:* informes auditados por la universidad.

**G.2 Organizacionales (preventivas):** comité de gobernanza de IA con miembros jurídico, ético, técnico y de la federación (R-09); designación por escrito del responsable y del encargado del tratamiento (R-09); supervisión humana con poder real de sobreescritura en priorización (R-03, R-07); capacitación en ética y uso (R-06, R-12); procedimientos de incidentes y de retiro del modelo (R-05, R-08). *Responsable:* Ministerio; *verificación:* actas, contratos y registros.

**G.3 Legales y procedimentales (preventivas):** aviso de privacidad y autorización documentada por finalidad (R-04); limitación contractual de finalidad, sin reutilización comercial sin nuevo consentimiento (R-04, R-12); canal de objeción y rectificación con plazos (R-07); publicación del análisis de impacto y divulgación reforzada (Directiva 007/2025, R-11); evaluación de consulta previa con comunidades étnicas antes de la expansión (E.3). *Responsable:* área jurídica; *verificación:* revisión de la SIC y del Ministerio Público.

**G.4 Sociales y participativas (preventivas/reactivas):** diseño con organizaciones campesinas y federación, con canales no digitales (extensionista in situ, radio, puntos presenciales) (R-02); la recomendación puede desecharse por el productor sin consecuencia en su acceso a apoyos (R-06); piloto controlado con grupos de control y reporte de beneficios (B-01, B-02); evaluación independiente de la universidad con resultados publicados (R-12). *Responsable:* Ministerio, federación y universidad; *verificación:* actas de participación y mediciones del piloto.

**Tabla G-1. Medidas de mitigación (resumen)**

| Riesgo | Control principal | Responsable | Prioridad | Verificación |
|---|---|---|---|---|
| R-01 | Umbral de cobertura + validación por subgrupo | Empresa tecnológica / Ministerio | Alta (condición) | Auditoría universitaria |
| R-02 | Canales no digitales + diseño participativo | Ministerio / Federación | Alta (condición) | Actas + medición de acceso |
| R-03 | Diferir priorización + supervisión humana | Ministerio (área jurídica) | Crítica (condición) | Nueva AIIA |
| R-04 | Autorización + limitación de finalidad contractual | Ministerio (área jurídica) | Alta (condición) | SIC |
| R-05 | Monitoreo de deriva + reentrenamiento planificado | Empresa tecnológica | Media | Métricas trimestrales |
| R-06 | Rechazo sin consecuencias + co-diseño con saberes locales | Ministerio / Federación | Media | Actas + encuestas |
| R-07 | Explicaciones + canal de objeción + revisión humana | Ministerio | Alta (condición) | Registro de objeciones |
| R-08 | Seguridad por diseño + acceso restringido | Empresa tecnológica / Ministerio | Media | Pruebas de seguridad |
| R-09 | Designaciones por escrito + comité de gobernanza | Ministerio | Alta | Contratos + actas |
| R-10 | Medición anual de energía y modelos compactos | Ministerio | Baja | Informe anual |
| R-11 | Publicación según Directiva 007/2025 | Ministerio (comunicación) | Alta (condición) | Verificación web |
| R-12 | Piloto controlado + evaluación independiente | Universidad | Media | Informe publicado |

## Decisión final (Sección H)

**Decisión: aprobar solo un piloto limitado (opción 2 de 5), con condiciones; sin aprobar la expansión ni la priorización.**

La recomendación es necesaria y proporcional en zonas con cobertura verificada, como apoyo al productor y extensionista, con supervisión humana, explicaciones y canal de objeción. La priorización de créditos, subsidios, seguros y asistencia presenta riesgo inherente muy alto (R-03, R-07) sin salvaguardas verificadas: habilitarla carece de proporcionalidad y vulnera debido proceso y transparencia algorítmica (Directiva 007/2025).

**Condiciones (con responsable y plazo):** (1) alcance limitado a zonas con cobertura mínima; (2) no usar el score para asignar beneficios hasta verificar, con nueva AIIA, las mitigaciones de R-01, R-02, R-03 y R-07; (3) aviso de privacidad, autorización por finalidad y limitación de reutilización (R-04); (4) explicación legible y advertencia de incertidumbre de cada recomendación; (5) revisión humana con poder de sobreescritura antes de toda decisión que afecte derechos; (6) publicar el resumen de la AIIA y el canal de objeción (Directiva 007/2025); (7) consulta y diseño participativo con organizaciones campesinas y comunidades étnicas (previa donde aplique); (8) monitoreo trimestral por subgrupo y reevaluación anual; (9) designar por escrito responsable y encargado del tratamiento. El incumplimiento de cualquiera suspende la fase (figura 4).

## Apoyo: registro de riesgos

**Método de puntuación.** Método de puntuación. Se usa un modelo de probabilidad (likelihood ) × severidad (escala experta, no medida), donde $P$ y $S$ representan la probabilidad y la severidad de 1 a 5. 

Riesgo Inherente:

$$R_{\mathrm{inherente}}=P\times S,\quad P,S\in\{1,2,3,4,5\}$$

Umbrales de Clasificación de Riesgo:

$$
C(R)=\begin{cases}
\text{Bajo}, & 1\leq R\leq 4\\
\text{Medio}, & 5\leq R\leq 9\\
\text{Alto}, & 10\leq R\leq 15\\
\text{Muy alto}, & 16\leq R\leq 25
\end{cases}
$$

El Riesgo Residual:

$$R_{\mathrm{residual}}=P_r\times S_r$$

Donde $P_r$ y $S_r$ representan la probabilidad y la gravedad, aplica la misma fórmula tras considerar las salvaguardas verificadas.

Cuando no se han verificado salvaguardias:

$$R_{\mathrm{residual}}=R_{\mathrm{inherente}}$$

Como ninguna está verificada a la fecha, el residual se indica como "igual al inherente" o como estimación condicional explícita. 
Es un método de evaluación de este informe, no una fórmula prescrita por la ley. La incertidumbre de las puntuaciones (expertas, no medidas) y las hipótesis subyacentes se documentan fila por fila.’

**Naturaleza de las puntuaciones.** P es una valoración ordinal de *likelihood* (probabilidad de ocurrencia en sentido amplio, y no la probabilidad matemática de [0, 1], según la nota 2 de la definición de *likelihood* de ISO/IEC 31010:2019, que adopta la terminología de NIST): por ello **no se aplica ninguna conversión numérica** y el producto P × S es un índice semicuantitativo de riesgo, no una probabilidad. Los valores son juicios de experto apoyados en la evidencia del caso de estudio (la base de cada puntuación está en la columna "Descripción" del registro y en las justificaciones de la Sección E); por ejemplo: R-02 (P=5) porque el caso documenta que no todos los productores tienen conectividad ni medios para registrar datos; R-03 (P=4, S=5) porque la priorización es una función planificada que perfila personas y condiciona el acceso a servicios esenciales, con daño potencial irreversible por ciclo de siembra; R-05 (P=3, S=3) porque el propio equipo técnico reconoce menor confiabilidad en zonas de baja cobertura. Como el caso no aporta métricas del piloto ni inventario de datos (Anexo B, brechas 1–3), la escala no puede medirse todavía; la condición (2) de la Sección H exige validación por subgrupo antes de habilitar la priorización. Los residuales "condicionales" no son cálculos sobre datos: son la estimación experta del nivel de riesgo *si* las salvaguardas se implementaran y verificaran.

**Fuente de la técnica.** La matriz probabilidad × consecuencia con escalas ordinales es una técnica estándar de evaluación de riesgos, documentada en: NIST SP 800-30 Rev. 1 (2015), Apéndice I, págs. I-1 e I-2 (Tabla I-2, escala de combinación likelihood–impacto; Tabla I-3, niveles de riesgo; el apéndice indica que las escalas "pueden usarse como punto de partida con ajustes apropiados"), y en la regla multiplicativa del §3.7 (Step 7: Risk Determination) de la edición original de 2012; y en ISO/IEC 31010:2019, §6.3.7.1 (medidas de riesgo como combinación de consecuencia y probabilidad) y §B.10.3 (matriz consecuencia/probabilidad, págs. 113–117, ejemplo en Figura B.17, p. 115). Las advertencias de la ISO/IEC 31010 sobre las operaciones con escalas ordinales justifican que este informe presente el producto como estimación experta no medida, con umbrales propios documentados como criterio de la evaluación.

**Tabla R-1. Registro de riesgos — AgroClima AI (expansión nacional + priorización)**

| ID | Categoría | Descripción | Afectados | P | S | Inherente | Salvaguarda (propuesta) | Residual estimado | Tratamiento | Responsable |
|---|---|---|---|---|---|---|---|---|---|---|
| R-01 | Técnica | Datos históricos escasos o no representativos en zonas de baja cobertura; recomendaciones poco confiables | Productores de zonas rurales, indígenas, afrodescendientes | 4 | 4 | 16 Muy alto | Umbral de cobertura de datos; validación por subgrupo; advertencia de incertidumbre | Medio (condicional) | Reducir | Empresa tecnológica / Ministerio |
| R-02 | Social/Ética | Exclusión de productores sin conectividad ni medios para registrar datos; ventaja para predios tecnificados | Comunidades rurales, campesinas, indígenas, afrodescendientes | 5 | 4 | 20 Muy alto | Canales no digitales; diseño participativo; métrica de acceso por subgrupo | Medio (condicional) | Reducir | Ministerio / Federación |
| R-03 | Ética/Legal | Discriminación por impacto dispar en la priorización de créditos y subsidios; estigmatización territorial | Titulares priorizados en contra; comunidades con menos datos | 4 | 5 | 20 Muy alto | Diferir uso; supervisión humana con sobreescritura; criterios públicos; nueva AIIA (precedentes: casos de focalización de subsidios sin canal de objeción, T-312/2021 y Condor y Pérez, 2026) | Alto (sin habilitar) | Evitar/diferir | Ministerio (área jurídica) |
| R-04 | Legal/Privacidad | Datos personales y sensibles tratados sin autorización documentada; reutilización secundaria por aseguradoras, bancos, compradores | Todos los productores titulares | 3 | 4 | 12 Alto | Aviso y autorización por finalidad; limitación contractual; prohibición de cesión comercial | Medio (condicional) | Reducir | Ministerio (área jurídica) |
| R-05 | Técnica | Degradación del modelo por cambio climático (deriva de distribución); recomendaciones desactualizadas | Productores de zonas climáticamente variables | 3 | 3 | 9 Medio | Monitoreo de deriva; reentrenamiento planificado; criterios de parada | Bajo-Medio (condicional) | Reducir | Empresa tecnológica |
| R-06 | Ética | Conflictos con conocimiento tradicional y prácticas locales; erosión de la autonomía del productor | Productores con prácticas propias; comunidades étnicas | 3 | 3 | 9 Medio | Co-diseño; derecho a rechazar sin consecuencia; registro de conflictos | Bajo (condicional) | Reducir | Ministerio / Federación |
| R-07 | Legal/Procedimental | Decisiones de asignación sin explicación, revisión humana ni canal de objeción (due process); brecha estructural documentada en 409 sistemas estatales (Condor y Pérez, 2026) | Titulares sujetos a priorización | 4 | 4 | 16 Muy alto | Explicación por audiencia; revisión humana obligatoria; canal de objeción (Directiva 007, arts. 9.h y 12) | Medio (condicional) | Reducir | Ministerio |
| R-08 | Seguridad | Acceso no autorizado, manipulación o envenenamiento de datos de predios y prácticas | Titulares; integridad del sistema | 2 | 4 | 8 Medio | Seguridad por diseño; control de acceso; pruebas de intrusión; plan de incidentes | Bajo (condicional) | Reducir | Empresa tecnológica / Ministerio |
| R-09 | Organizacional | Responsabilidad difusa en el consorcio (Ministerio, universidad, federación, empresa) sin designaciones documentadas | Institución y titulares (imputabilidad de daños) | 3 | 4 | 12 Alto | Designaciones por escrito; comité de gobernanza; contrato de encargado | Bajo-Medio (condicional) | Reducir | Ministerio |
| R-10 | Ambiental | Consumo energético y hídrico de cómputo y reentrenamiento a escala nacional | Sociedad (externidad); presupuesto público | 2 | 2 | 4 Bajo | Modelos compactos; medición anual; justificación de reentrenamientos | Bajo | Aceptar (monitoreo) | Ministerio |
| R-11 | Legal | Incumplimiento de la Directiva 007/2025 (divulgación, análisis de impacto, canal) | Estado (sanción/disciplina); confianza ciudadana | 4 | 3 | 12 Alto | Publicación del resumen AIIA; portal de divulgación; actualización anual | Bajo (condicional) | Reducir | Ministerio (comunicación) |
| R-12 | Social | Pérdida de confianza institucional por fallos visibles o usos no declarados de los datos | Productores; extensión rural; legitimidad del programa | 3 | 3 | 9 Medio | Piloto controlado; evaluación independiente publicada; comunicación de riesgos | Bajo (condicional) | Reducir | Universidad / Ministerio |

**Lectura.** El riesgo global del proyecto de expansión con priorización es **muy alto** antes de medidas; con las condiciones de la Sección H verificadas, el proyecto de recomendación limitada descendería a **medio**. Los riesgos R-03 y R-07 son los determinantes de la decisión de diferir la priorización.

## Apoyo: matriz de trazabilidad metodológica

La matriz conecta cada criterio de los documentos obligatorios con la sección del informe, la evidencia y la brecha identificada.

**Tabla T-1. Trazabilidad AIIA v2.0 → informe**

| Fuente | Criterio | Sección | Evidencia | Brecha |
|---|---|---|---|---|
| AIIA v2.0 cap. 1.1-1.3 | Propósito, solución y alternativas | B | Caso de estudio (finalidades declaradas) | Alternativas reales no documentadas |
| AIIA v2.0 cap. 1.3-1.4 | Roles, contratos, mantenimiento | C, D.3, G.2 | Caso (consorcio) | Contratos y designaciones ausentes |
| AIIA v2.0 cap. 2.1 | Derechos fundamentales | E, F | FRAIA; T-067/2025; CP arts. 13, 15, 29 | Clusters por función no evaluados cuantitativamente |
| AIIA v2.0 cap. 2.2 | Sostenibilidad | E.5, G-1 (R-10) | AIIA v2.0; caso | Consumo energético no medido |
| AIIA v2.0 cap. 3 | Proporcionalidad y subsidiariedad | B, H | Circular 002/2024 (test de 4 criterios) | Métricas de beneficio no medidas |
| AIIA v2.0 cap. 4.1 | Sesgo (entrada/modelo/salida) | D, E.2, G.1 | Caso (reconocimiento de cobertura desigual) | Datos y ponderaciones no accesibles |
| AIIA v2.0 cap. 4.2-4.3 | Precisión y fiabilidad | E.1, G-1 | N/D | Métricas de desempeño inexistentes |
| AIIA v2.0 cap. 4.5-4.6 | Reproducibilidad y explicabilidad | F.2, F.4 | N/D | Bitácoras y versionado no documentados |
| AIIA v2.0 cap. 5.1-5.2 | Calidad de datos y privacidad | C, E.3, G.3 | Caso (fuentes de datos) | Consentimientos y retención no documentados |
| AIIA v2.0 cap. 6 | Prevención, procedimiento alternativo, seguridad | G, H | N/D | Procedimiento alternativo no definido |
| AIIA v2.0 cap. 7 | Accountability, transparencia, archivo | F, G.2 | Directiva 007/2025 | Archivos y registro de decisiones ausentes |
| AIIA v2.0 Anexo 1 | Niveles de riesgo (ref. AI Act) | D | D.4, tabla D-1 | Clasificación legal colombiana futura (PL 025/2026, PL 065/2026) |

**Tabla T-2. Trazabilidad toolkit ético-legal → informe**

| Fuente | Criterio | Sección | Evidencia | Brecha |
|---|---|---|---|---|
| Toolkit cat. Organizacional (preg. 1-9) | Diversidad del equipo, auditoría de sesgo, capacitación, proceso de decisión grupal | B, G.2 | Caso (área jurídica, comité de ética, equipo técnico) | Composición y manuales no documentados |
| Toolkit cat. Desarrollo (preg. 13-39) | Tarea del sistema, limpieza de datos, representatividad, bitácoras, modelo propio vs. externo, revisión periódica | C, E.1, G.1 | Caso (fuentes y tareas declaradas) | Limpieza, representatividad y revisión no documentadas |
| Toolkit cat. Ético y Legal (preg. 40-51) | Origen de datos, autorización, datos sensibles, PIA, auditoría de datos, poblaciones representadas | C, E.3, G.3 | Circular 002/2024; Ley 1581/2012 | Autorización, PIA y auditoría no documentadas |
| Toolkit cat. Pruebas (preg. 52-56) | Piloto contra subconjunto, discusión con público diverso, pre-post uso, seguimiento de rendimiento | E.6, G.4 | Caso (piloto en operación) | Resultados del piloto no publicados |

**Tabla T-3. Trazabilidad literatura → informe**

| Fuente | Principio que aporta | Sección | Evidencia | Incertidumbre restante |
|---|---|---|---|---|
| FRAIA (2022) | Clusters de derechos; proceso en 4 partes | E, F | Fuente citada en Referencias | Gravedad de la afectación por cluster no cuantificada |
| Flórez Rojas y Vargas Leal (2020) | Riesgos de implementación de IA en el sector público colombiano (tecno-fascinación, decisiones sombrías, evidencia inconclusa, automatización sin auditoría) | B, D, G | Fuente citada en Referencias | Casos colombianos precedentes no incluyen agricultura |
| Coeckelbergh (2024) | Bien común y déficit democrático; ciudadanía activa | Marco 1.12, H | Fuente citada en Referencias | Procedimiento de deliberación no diseñado |
| Mittelstadt et al. (2016) | Accountability y trazabilidad | F.4 | Fuente citada en Referencias | Cadena de imputación en consorcios no estandarizada |
| Doshi et al. (2020) | Taxonomía XAI; explicación por instancia | F.2 | Fuente citada en Referencias | Método de explicación del modelo no elegido |
| Crabtree et al. (2018) | Explicación como medio, no fin; intervención humana | F.2, F.3 | Fuente citada en Referencias | N/D |
| Friedman y Nissenbaum (1996); Barocas y Selbst (2016); ProPublica (2016) | Tipos de sesgo; impacto dispar; evidencia de sesgo | D, E.2, G.1 | Fuentes citadas en Referencias | Métrica de justicia no elegida |
| RIPD (2019) | Limitación de finalidad; estudios de impacto; derechos de titulares | E.3, G.3 | Fuente citada en Referencias | N/D |
| Bellamy (2020) | Accountability práctica en IA y protección de datos; uso limitado y especificación de finalidades | F, G | Fuente citada en Referencias | N/D |
| Dignum y Dignum (2018) | Enfoque sociotécnico: el sistema es más que la suma de sus componentes | Marco 1.1 | Fuente citada en Referencias | N/D |
| Calders y Verwer (2010); Chouldechova (2017); Hardt, Price y Srebro (2016); Kleinberg, Mullainathan y Raghavan (2017) | Métricas de justicia del modelo (paridad estadística, impacto dispar, igualdad de oportunidades, calibración) y su incompatibilidad mutua (teorema de imposibilidad); sirven para medir la discriminación del modelo cuando haya datos del piloto, no para puntuar riesgos | Marco 1.6, T-1 (brecha "métrica de justicia no elegida") | Fuentes citadas en Referencias | Métrica por adoptar con la validación del piloto (Anexo B, brechas 1–3) |
| INAI (2020) | Metodología de evaluación de impacto en privacidad para tratamientos de alto riesgo | G.3, Anexo B | Fuente citada en Referencias | Norma mexicana; la adaptación a Colombia corresponde a la SIC |
| Amnesty International (2021) | Precedente de discriminación por factores proxy (nacionalidad) y falta de contestabilidad; escándalo de beneficios de cuidado infantil en Países Bajos | D, E.2, G.4 | Informe citado en Referencias (decenas de miles de familias; caída del gabinete en 2021) | No hay cuantificación equivalente colombiana |
| Condor y Pérez (2026) | Brecha empírica de contestabilidad: de 409 SDA estatales, solo 6 con canal de objeción completo; 0 de 154 de alto riesgo publican análisis de impacto | E.3, F.3, R-07, R-11 | Estudio citado en Referencias (aplicado a la Directiva 007/2025) | Ventana de cumplimiento corta (6 meses al medir) |
| Ramírez-Bustamante y Páez (s. f.) | Régimen de impacto diferencial sistémico (EE. UU.) y vacíos jurídicos frente a la discriminación algorítmica en Colombia | E.2, G.3 | Fuente citada en Referencias | Régimen general para Colombia no propuesto como ley |
| T-323/2024; PCSJA24-12243/2024; T-067/2025; C-212/2026 | Supervisión humana (la decisión es del funcionario); transparencia algorítmica; ausencia de ley integral de IA en Colombia | Marco 1.9, 1.14, D, F.3 | Textos oficiales verificados | Interpretaciones pendientes de confirmación por asesoría legal |
| CONPES 4144/2025; Directiva 007/2025; Circular 002/2024 | Marco normativo colombiano aplicable | D, F, G, H | Textos oficiales verificados | Trámite de PL 025/2026 y PL 065/2026 en curso |
| NIST SP 800-30 Rev. 1 (2015); ISO/IEC 31010 (2019) | Técnica de matriz probabilidad × consecuencia con escalas ordinales; limitaciones del producto documentadas | Registro de riesgos (método de puntuación) | Textos estándar verificados el 26-11-2026 (Ap. I, págs. I-1–I-2; §6.3.7.1, B.10.3) | Las bandas de umbrales son criterio propio del informe ("tailoring" permitido por NIST) |

## Referencias

Los documentos citados sin URL o DOI (material de referencia del proyecto: metodología, literatura y toolkit) están disponibles en el repositorio documental del estudio (carpetas `literature/` y `context_literature/`).

Amnesty International. (2021). *Xenophobic machines: Discrimination through unregulated use of algorithms in the Dutch childcare benefits scandal* [informe].

Barocas, S., y Selbst, A. D. (2016). Big data's disparate impact. *California Law Review, 104*(3), 671–736.

Bellamy, B. (2020, febrero). *Artificial intelligence and data protection: Delivering sustainable AI accountability in practice — Second report: Hard issues and practical solutions*. Centre for Information Policy Leadership.

Calders, T., y Verwer, S. (2010). Three naive Bayes approaches for discrimination-free classification. *Data Mining and Knowledge Discovery, 21*, 277–292.

Chouldechova, A. (2017). Fair prediction with disparate impact: A study of bias in recidivism prediction instruments. *Big Data, 5*(2), 153–163.

Cámara de Representantes de Colombia. (2026, julio 21). *Proyecto de Ley 025 de 2026 Cámara: por medio de la cual se regula la inteligencia artificial en Colombia para garantizar su desarrollo ético y responsable y se dictan otras disposiciones* [en trámite, en comisión]. https://www.camara.gov.co/inteligencia-artificial-2/ (consultado el 20 de noviembre de 2026).

Congreso de Colombia. (1991). *Ley 21 de 1991, por la cual se ratifica el Convenio 169 de la OIT sobre pueblos indígenas y tribales en países independientes*. (consultado el 20 de noviembre de 2026).

Congreso de Colombia. (1993). *Ley 70 de 1993, para el beneficio de las comunidades negras*. (consultado el 20 de noviembre de 2026).

Congreso de Colombia. (2008). *Ley 1266 de 2008, ley estatutaria del derecho a la privacidad*. (consultado el 20 de noviembre de 2026).

Congreso de Colombia. (2011, noviembre 30). *Ley 1482 de 2011, por medio de la cual se modifica el Código Penal, se establecen otras disposiciones [protección contra actos de racismo y discriminación] y se dictan otras disposiciones*. (consultado el 20 de noviembre de 2026).

Congreso de Colombia. (2012, enero 8). *Ley 1581 de 2012, por la cual se establecen las normas básicas para la protección de las personas por el tratamiento de sus datos personales y se dictan otras disposiciones*. Diario Oficial 47.980. (consultado el 20 de noviembre de 2026).

Congreso de Colombia. (2014, marzo 6). *Ley 1712 de 2014, por medio de la cual se crea la ley de transparencia y del derecho de acceso a la información pública nacional*. Diario Oficial 48.582. (consultado el 20 de noviembre de 2026).

Congreso de Colombia. (2023). *Ley 2294 de 2023, por la cual se expide el Plan Nacional de Desarrollo 2022–2026 "Colombia, potencia mundial de la vida"*. (consultado el 20 de noviembre de 2026).

Consejo Nacional de Política Económica y Social [CONPES]. (2025, febrero 14). *Documento CONPES 4144: Política Nacional de Inteligencia Artificial*. Departamento Nacional de Planeación, MinTIC, MinCiencias, DAPRE y entidades participantes. https://colaboracion.dnp.gov.co/CDT/Conpes/Econ%C3%B3micos/4144.pdf (consultado el 20 de noviembre de 2026).

Consejo Superior de la Judicatura. (2024, diciembre 16). *Acuerdo PCSJA24-12243, por el cual se adoptan lineamientos para el uso y aprovechamiento respetuoso, responsable, seguro y ético de la inteligencia artificial en la Rama Judicial*. https://actosadministrativos.ramajudicial.gov.co/Home/DetalleActoAdministrativo/19280 (consultado el 20 de noviembre de 2026).

Corte Constitucional de Colombia. (2024). *Sentencia T-323 de 2024* [criterios orientadores para el uso de la inteligencia artificial en la rama judicial]. https://www.corteconstitucional.gov.co/Relatoria/2024/T-323-24 (consultado el 20 de noviembre de 2026).

Corte Constitucional de Colombia. (2025, febrero 26). *Sentencia T-067 de 2025* (exp. T-8.202.533) [derecho de acceso a la información pública y transparencia algorítmica]. https://www.corteconstitucional.gov.co/relatoria/2025/t-067-25.htm (consultado el 20 de noviembre de 2026).

Corte Constitucional de Colombia. (2026, julio 15). *Sentencia C-212 de 2026* (exp. D-17052) [falsedad personal agravada por IA; ausencia de regulación integral de la IA en Colombia]. https://www.corteconstitucional.gov.co/relatoria/2026/c-212-26.htm (consultado el 20 de noviembre de 2026).

Coeckelbergh, M. (2024). Artificial intelligence, the common good, and the democratic deficit in AI governance. *AI & Ethics*. https://doi.org/10.1007/s43681-024-00492-9.

Condor, E., y Pérez, F. (2026, junio). *Contestabilidad algorítmica en el Estado colombiano: un canal de objeción asistido por IA* [trabajo de investigación, Global South AI Safety Hackathon]. (consultado el 20 de noviembre de 2026).

Crabtree, A., Urquhart, L., y Chen, J. (2018). *Right to an explanation considered harmful: What machine learning can't tell you about healthcare* [trabajo técnico, arXiv:1711.01134].

Defensoría del Pueblo, y Procuraduría General de la Nación. (2025, septiembre 30). *Directiva Conjunta No. 007: Estándares sobre transparencia algorítmica para los sistemas algorítmicos utilizados por el Estado*. https://www.procuraduria.gov.co/Documents/2025/Septiembre/DirectivaConjunta007.pdf (consultado el 20 de noviembre de 2026).

Dignum, F., y Dignum, V. (2018). *How to center AI on humans* [documento].

Doshi, V., Guttman, M., y Xue, H. (2020). Explainable artificial intelligence (XAI): Concepts, taxonomies, opportunities and challenges toward responsible AI. *Information Fusion, 51*, 62–99. https://doi.org/10.1016/j.inffus.2018.12.008.

Flórez Rojas, M. L., y Vargas Leal, J. (2020). El impacto de herramientas de inteligencia artificial: un análisis en el sector público en Colombia. En C. Aguerre (Ed.), *Inteligencia artificial en América Latina y el Caribe: ética, gobernanza y políticas*. CETyS, Universidad de San Andrés.

Flórez Rojas, M. L. (s. f.). *Registro de preguntas Toolkit Ético-Legal completo [hoja de cálculo XLSX, versión beta]*. Universidad de los Andes (proyecto Fondo para Profesores). Recuperado el 20 de noviembre de 2026.

Floridi, L., Cowls, J., Beltrametti, M., Chatila, R., Chazerand, P., Dignum, V., Luetge, C., Madelin, R., Pagallo, U., Rossi, F., Scheutz, M., y Vayena, E. (2018). Ai4People — An ethical framework for a good AI society: Opportunities, risks, principles, and recommendations. *Minds and Machines, 28*(4), 689–707. https://doi.org/10.1007/s11023-018-9421-x

Friedman, B., y Nissenbaum, H. (1996). Bias in computer systems. *ACM Transactions on Information Systems, 14*(3), 333–363.

Gobierno Nacional de Colombia. (2013, julio 22). *Decreto 1377 de 2013, por el cual se reglamenta parcialmente la Ley 1581 de 2012*. (consultado el 20 de noviembre de 2026).

Hardt, M., Price, E., y Srebro, N. (2016). Equality of opportunity in supervised learning. *Advances in Neural Information Processing Systems, 29*.

Instituto Nacional de Transparencia, Acceso a la Información y Protección de Datos Personales [INAI, México]. (2020, diciembre). *Guía para la elaboración de evaluaciones de impacto en privacidad*.

ISO/IEC. (2019). *ISO/IEC 31010:2019 Risk management — Risk assessment techniques*. https://www.iso.org/standard/72140.html (consultado el 26 de noviembre de 2026).

ISO/IEC. (2023). *ISO/IEC 42001:2023 Artificial intelligence — Management systems*. https://www.iso.org/standard/42001 (consultado el 20 de noviembre de 2026).

Kaptein, M., y Wempe, J. (2021). Three general theories of ethics and the integrative role of integrity theory. *Philosophy & Technology, 34*, 295–315.

Kleinberg, J., Mullainathan, S., y Raghavan, M. (2017). Inherent trade-offs in the fair determination of risk scores. *Proceedings of the 8th Innovations in Theoretical Computer Science Conference (ITCS)*, Artículo 43, 1–23. https://doi.org/10.4230/LIPIcs.ITCS.2017.43.

Larson, J., Mattu, S., Kirchner, L., y Namee, L. (2016, mayo 23). *Machine bias: There's software used across the U.S. to predict who will later bump into the criminal justice system. It's biased against Blacks*. ProPublica. https://www.propublica.org/article/machine-bias-risk-assessments-in-criminal-sentencing.

Ministerio de Asuntos del Interior y del Reino [Países Bajos]. (2022, marzo). *Impact assessment: Fundamental rights and algorithms (FRAIA)*.

Ministerio de Infraestructura y de la Administración del Agua [Países Bajos]. (2024, diciembre). *AI Impact Assessment: The tool for a responsible AI project* (Versión 2.0).

Mittelstadt, B. D., Allo, P., Taddeo, M., Wachter, S., y Floridi, L. (2016). The ethics of algorithms: Mapping the debate. *Big Data & Society, 3*(2), 1–21. https://doi.org/10.1177/2053951716669972

NIST. (2015). *NIST Special Publication 800-30 Revision 1: Guide for Conducting Risk Assessments*. https://nvlpubs.nist.gov/nistpubs/legacy/sp/nistspecialpublication800-30r1.pdf (consultado el 26 de noviembre de 2026).

NIST. (2023). *AI Risk Management Framework (AI RMF 1.0)*. https://www.nist.gov/itl/ai-risk-management-framework (consultado el 20 de noviembre de 2026).

OECD. (2019). *OECD Recommendation on Artificial Intelligence*. https://oecd.ai/en/ai-principles (consultado el 20 de noviembre de 2026).

Parlamento Europeo, y Consejo de la Unión Europea. (2024). *Regulation (EU) 2024/1689 (Artificial Intelligence Act)*. Official Journal of the European Union. https://eur-lex.europa.eu/eli/reg/2024/1689 [referencia analítica; no aplicable en Colombia].

Ramírez-Bustamante, N., y Páez, A. (s. f.). *Análisis jurídico de la discriminación algorítmica en los procesos de selección laboral* [manuscrito]. Universidad de los Andes.

Red Iberoamericana de Protección de Datos [RIPD]. (2019, junio 21). *Recomendaciones generales para el tratamiento de datos en la inteligencia artificial*.

Senado de la República de Colombia. (2026, julio 22). *Proyecto de Ley 065 de 2026 Senado: por medio de la cual se regula integralmente la inteligencia artificial y se dictan otras disposiciones* [en trámite]. https://leyes.senado.gov.co/ (consultado el 20 de noviembre de 2026).

Superintendencia de Industria y Comercio [SIC]. (2024, agosto 21). *Circular Externa No. 002: Lineamientos sobre el tratamiento de datos personales en sistemas de inteligencia artificial*. Diario Oficial 52.856 (22 de agosto de 2024). https://sedeelectronica.sic.gov.co/sites/default/files/normativa/Circular%20Externa%20No.%20002%20del%2021%20de%20agosto%20de%202024.pdf (consultado el 20 de noviembre de 2026).

Turner Lee, N., Resnick, P., y Barton, G. (2020). *Algorithmic bias detection and mitigation: Best practices and policies to reduce consumer harms*. Brookings Institution, Center for Technology Innovation.

UNESCO. (2021). *Recommendation on the Ethics of Artificial Intelligence*. https://www.unesco.org/en/legal-affairs/recommendation-ethics-artificial-intelligence (consultado el 20 de noviembre de 2026).

## Anexo A. Metodología de evaluación y ciclo de la AIIA

Esta evaluación sigue la estructura de la AIIA v2.0 (Parte A: propósito y necesidad, impacto y evaluación de uso; Parte B: robustez técnica, gobernanza de datos, gestión de riesgos y accountability) y del FRAIA (cuatro pasos: por qué, qué entrada, qué proceso, cómo), y opera como un artefacto vivo: debe reevaluarse ante cambio de modelo, de datos, de finalidad, de población afectada o de marco legal, y ante incidente grave. La figura 3 resume el tratamiento de riesgos y la figura 4 el ciclo de gobernanza propuesto.

![Figura 3. Mapa de tratamiento de riesgos — AgroClima AI](diagrams/risk-treatment-map.svg)

Fuente: elaboración propia.

![Figura 4. Ciclo de evaluación, condiciones y reevaluación — AgroClima AI](diagrams/aiaa-lifecycle.svg)

Fuente: elaboración propia.

**Clasificación de evidencia.** Todo hallazgo relevante de este informe se clasifica en: (i) evidencia verificada (documentada en el caso de estudio o en fuentes primarias citadas); (ii) inferencia razonable (derivada de la evidencia, con la cadena de razonamiento expuesta); (iii) suposición (presumida por vacío documental, señalada); (iv) desconocido (no establecible hoy, listado en el Anexo B); (v) recomendación (acción propuesta, no implementada). La ausencia de riesgo documentado no se interpreta como ausencia de riesgo.

## Anexo B. Brechas de evidencia y su impacto

| # | Brecha | Por qué importa | Evidencia que debe obtenerse |
|---|---|---|---|
| 1 | Arquitectura del modelo y tipo de algoritmos | Define explicabilidad, reproducibilidad y huella computacional (E.1, F.2) | Documentación técnica del proveedor; modelo card |
| 2 | Datos de entrenamiento (origen, tamaño, balance) | Representatividad y sesgo (R-01, R-02, R-03) | Inventario de datasets con métricas de cobertura por zona y grupo |
| 3 | Métricas de validación y resultados del piloto | El beneficio alegado no está medido (E.6) | Informe de validación por subgrupo y grupos de control |
| 4 | Consentimientos / aviso de privacidad | Base legal del tratamiento (R-04; Circular 002/2024) | Aviso, registro de autorizaciones, análisis de impacto de privacidad |
| 5 | Contrato con la empresa tecnológica (encargado) | Imputabilidad y limitación de finalidad (R-04, R-09) | Contrato de encargado con cláusulas de datos y auditoría |
| 6 | Infraestructura de cómputo y retención de datos | Seguridad y ciclo de vida (R-08) | Arquitectura de hosting, políticas de retención y supresión |
| 7 | Controles de seguridad implementados | Riesgo de brecha (R-08) | Informe de pruebas de seguridad y plan de incidentes |
| 8 | Bitácoras de decisiones y versionado | Trazabilidad y objeciones (F.4, R-07) | Registro de decisiones con snapshot de datos y versión de modelo |
| 9 | Proceso de consulta / participación con comunidades | Derechos de pueblos étnicos y campesinos (R-02, R-06; Convenio 169) | Actas de consulta, diseño participativo, canales no digitales |
| 10 | Definición de roles de gobernanza (responsable, supervisor, auditor) | Accountability (R-09) | Designaciones por escrito y actas del comité |
| 11 | Criterios de priorización de créditos y subsidios | Due process y transparencia (R-03, R-07, R-11) | Criterios públicos, reglas de decisión, procedimiento de objeción |
| 12 | Medición de huella ambiental | Riesgo R-10 y sostenibilidad (E.5) | Medición de energía y agua del ciclo de cómputo |


