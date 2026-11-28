# Guion · SISG · Administración de Proyectos

Exposición del Grupo 4, 28 de noviembre de 2026. Cada bloque es lo que se dice en esa diapositiva.

---

## Iniciación

### 1 · SISG · Administración de Proyectos
Buenos días. Somos el Grupo 4 y presentamos el plan de gestión de nuestro módulo del SISG, el Sistema Integral de Salud de Guatemala. Vamos a recorrer el proyecto desde el acta de constitución hasta el cierre, con las normas y la metodología del curso.

### 2 · La ruta de la presentación
Son siete bloques: iniciación, metodología, planificación, interesados, riesgos, calidad y cierre. En cada uno mostramos qué decidimos, con qué norma y con qué números. Los números están calculados con un script, no transcritos a mano.

### 3 · Contexto y justificación
Los centros de diagnóstico y los organismos no lucrativos alimentan y consumen datos de salud, pero hoy trabajan con archivos de Excel y bases aisladas. Sin un modelo común, los ministerios, las aseguradoras y las universidades no pueden comparar estudios ni campañas por mes, tipo o lugar. La OPS propone partir de una línea base, definir una arquitectura objetivo y planear transiciones. Nuestro módulo entrega ese modelo común. Es un solo proyecto para dos cursos: este plan de gestión y Bases de Datos II.

### 4 · Objetivos SMART y su estado
Tenemos seis objetivos, cada uno específico, medible y con fecha. El primero, el modelo entidad-relación de las fuentes, se entregó el 25 de octubre. El segundo, el modelo estrella sin datos personales, está completo y documentado. El tercero, el ETL con datos reales y reconciliación en cero, está cumplido. El cuarto, ocho consultas analíticas, también. El quinto, los documentos de gestión, están redactados y validados con el grupo. Y el sexto es entregar Bases de Datos II hoy antes de las 8:00 y exponer este mismo día.

### 5 · Criterios de éxito
Definimos seis criterios medibles. Cuatro ya cumplen: la reconciliación entre la fuente y el almacén da diferencia cero; las 103 pruebas automáticas pasan al 100 %; el almacén tiene cero columnas con nombre, DPI o teléfono; y la entrega lleva formato IEEE y declaración de uso de IA. El plazo con al menos dos días de holgura es el criterio que seguimos hasta la entrega. Y la prueba de usabilidad ya se ejecutó con el cuestionario SUS.

### 6 · Alcance: qué incluye y qué no
El proyecto incluye la aplicación web con autenticación, el esquema fuente en tercera forma normal, el almacén con modelo estrella, el ETL en procedimientos almacenados y ocho consultas analíticas con `EXPLAIN`. Dejamos fuera la integración directa con los demás grupos, porque nuestro único vínculo es con el Grupo 8, la puesta en producción con HTTPS, la carga incremental, los tableros de BI y las aplicaciones móviles nativas. Dejar explícito lo que no hacemos es parte del control de alcance.

### 7 · Entregables y criterios de aceptación
Cada entregable tiene un criterio verificable. El ETL se acepta cuando `CALL sp_etl_completo()` termina en OK y la reconciliación da cero. La aplicación, cuando las pruebas e2e están en verde y se cumplen las reglas de aislamiento entre entidades. El modelo estrella, cuando cada hecho declara su grano y no tiene datos personales.

### 8 · Supuestos, restricciones, autoridad y roles
Suponemos que hay Docker disponible, que los datos son sintéticos y que los demás grupos entregarán datos que el ETL pueda leer. Nuestras restricciones son el plazo fijo del 28 de noviembre, un equipo de tres personas y el almacén en MySQL. El director de proyecto aprueba cambios de alcance dentro del equipo y escala a los docentes lo que lo excede. Los roles son: líder de proyecto, Jonathan Javier Soberanis; responsable de datos, Jonathan Eduardo Jolón; y responsable de aplicación y calidad, Javier Augusto Estrada.

### 9 · Hitos y cronograma preliminar
Los hitos van del 25 de octubre al 28 de noviembre, que es hoy: entrega de Bases de Datos II a las 8:00 y esta exposición. El dato clave es que el examen final de Administración de Proyectos coincide con la última semana de la entrega de Bases de Datos II. Por eso el riesgo R2 es el único crítico.

---

## Metodología

### 10 · Enfoque híbrido: predictivo + ágil
Usamos un enfoque híbrido. Es predictivo en lo que fija el curso: la Fase 0 y los hitos de la ruta crítica. Es ágil en la construcción de la aplicación, por sprints, cada uno con su Sprint Goal, su incremento y su Definition of Done. Nuestra regla: el modelo de datos verificado va antes que las consultas, y cada sprint construye sobre lo que el anterior dejó verificado. Entre sprints hay un hito: si uno se atrasa, se mueve el inicio del siguiente.

### 11 · Las cuatro piezas de Scrum en SISG
Adaptamos las piezas de Scrum: Product Backlog con historias de usuario, Sprint con su meta, incremento y Definition of Done. La Scrum Guide no define un «Sprint 0», por eso lo llamamos Fase 0: una preparación predictiva que cierra con el acta, el alcance y la EDT.

### 12 · Etapas: Sprint Goal y Definition of Done
Son seis etapas: la Fase 0 y cinco sprints. Cada una tiene una meta y un criterio de terminado verificable. La Fase 0 y los sprints 1 a 4 están hechos: fuente operativa con MFA, roles y auditoría; modelo estrella; ETL con datos reales; y consultas con documento técnico. El Sprint 5, entrega y exposición, es el que estamos cerrando hoy.

### 13 · Backlog: historias de usuario y estado
El backlog tiene seis historias y todas están implementadas. Las de prioridad alta son registrar un estudio y registrar una campaña. La consulta por mes, tipo y departamento se resolvió con el almacén. La carga desde Excel se hizo con CSV. La bitácora no guarda los valores modificados porque son datos de salud. Y el uso desde el teléfono cubre el menú y el encabezado.

---

## Planificación

### 14 · EDT: estructura de desglose del trabajo
La EDT tiene cinco ramas: gestión, datos, aplicación web, calidad y cierre. Suma 168 horas y cumple la regla del 100 %: todo el trabajo del proyecto está en algún paquete, y no hacemos nada fuera de la EDT.

### 15 · Diccionario de paquetes de trabajo
Cada paquete tiene sus horas, fechas, avance y responsable. Los porcentajes de avance son estimaciones del grupo.

### 16 · Red de precedencia (PDM) y holgura
Con el método de diagramación por precedencia calculamos el inicio y el fin, tempranos y tardíos, de cada actividad. La holgura es cuánto puede atrasarse una actividad sin atrasar el proyecto. La cadena de Bases de Datos II tiene dos días de holgura, y la exposición tiene cero.

### 17 · Ruta crítica y estimación PERT
Estimamos cada actividad con tres valores: optimista, más probable y pesimista. El esperado sale de optimista más cuatro veces el probable más el pesimista, dividido entre seis. Con eso, la probabilidad de cumplir la entrega era de aproximadamente 74 %. Para subirla, adelantamos el ETL con datos reales y mantuvimos el solape de la revisión con la redacción.

### 18 · Cronograma (Gantt) de las actividades restantes
El Gantt muestra las actividades que restaban a partir del lunes 26 de octubre. En rojo están las críticas. Se ve el solape de la revisión por pares con el documento técnico, que es lo que protege el plazo.

### 19 · Costos y reservas
No hay gasto en quetzales, así que el costo real son horas-persona. La línea base es de 168 horas. La reserva de contingencia cubre los riesgos identificados: sus respuestas suman 19 horas. El 10 % que sugería la sesión son 16.8 horas y no alcanza, así que fijamos 13 %, que son 21.8 horas. Con la reserva de gestión de 8.4 horas, el presupuesto total es de 198.2 horas-persona.

### 20 · Valor ganado: calculadora
Con valor ganado comparamos lo hecho con lo planeado. El valor ganado es de 110.1 horas contra 86.6 planificadas: un SPI de 1.27 y un avance de 66 %, estimados con los porcentajes del grupo. No registramos las horas realmente trabajadas, así que asumimos que el costo real es igual al valor ganado. Eso da un CPI de 1.00 y un EAC de 168 horas. Es un supuesto, no una medición, y se recalcula cuando tengamos las horas reales.

---

## Interesados

### 21 · Matriz poder / interés
Identificamos los interesados y los ubicamos por poder e interés. Los docentes, el equipo y el gestor de plataforma, el Grupo 8, quedan en «gestionar atentamente». Las instituciones externas, como el Ministerio de Salud y el INE, pesan menos en el día a día.

### 22 · Estrategia por interesado
Cada cuadrante tiene su estrategia. Con los docentes: reportes de estado y entregas por Classroom, y consultar las dudas de alcance antes de decidir. Con el equipo: una reunión semanal de 15 minutos y registro de horas. Con el Grupo 8: acordar formatos de datos y requisitos de seguridad.

### 23 · Integración con el Grupo 8 (plataforma central)
Nuestro único vínculo con otros grupos es el Grupo 8, la plataforma central. De ellos consumimos, en solo lectura, cuatro vistas de catálogos conformados: tiempo, geografía, con códigos INE oficiales, establecimiento y servicio. Las usamos para cruzar nuestras llaves sustitutas con las de su almacén. No usamos la vista de actor, que está habilitada para nuestro grupo, ni las de diagnóstico, demografía y evento, que son de otros grupos. A cambio, les enviamos un agregado mensual por tiempo, establecimiento, geografía y servicio, con el número de servicios y el monto cobrado, a su tabla de ingesta. Son 1,908 filas cargadas en su tabla de hechos, sin diferencias. Nuestro dato geográfico llega a departamento, y los que no tienen código en su catálogo van con el ID menos uno, «No especificado», que es válido como llave foránea.

### 24 · Plan de comunicaciones
Lo armamos con la plantilla de la sesión 13: a quién, qué, cuándo, cómo, quién y en qué formato. Una regla importante: los datos de pacientes nunca se envían por chat ni por correo; solo datos sintéticos o anonimizados. Y un problema bloqueante se avisa el mismo día.

### 25 · Reporte de estado
Este es el formato de reporte de estado que usamos: proyecto, período, desempeño, avance, SPI, CPI, EAC, riesgos y acciones. El avance y el SPI vienen de los porcentajes estimados del grupo, y el CPI y el EAC son un supuesto, porque no registramos horas reales.

---

## Riesgos

### 26 · El ciclo del riesgo
Gestionamos los riesgos en cuatro pasos: preparar, conducir, comunicar y mantener. Cada riesgo se evalúa con probabilidad, impacto y el porqué de cada valor, para que otra persona llegue al mismo resultado. Y una idea clave: severidad no es riesgo. Una vulnerabilidad de puntaje 10.0 puede dejar un riesgo bajo si el equipo ya está corregido.

### 27 · Matriz de riesgos 3×3 y RBS
Usamos una escala de tres niveles y una RBS por categorías. Hay un riesgo crítico, el R2. Los altos son la sobrecarga de un integrante, la fuga de datos de salud, la declaración de IA y los formatos de otros grupos. El resto son medios o bajos. Las categorías sin riesgo propio, como costo y clima, están justificadas.

### 28 · Registro de riesgos y respuestas
El registro tiene 13 riesgos activos, porque el R1 ya se cerró, y cada uno con estrategia, responsable y reserva en horas. El R2, el crítico, se mitiga adelantando el ETL con datos reales. El R8, la declaración de IA, se mitiga con un apéndice y una lista de verificación obligatoria. El R3, datos de salud en el almacén, se evita: solo hay datos sintéticos. Y el R6 ya ocurrió, porque sumamos MFA, roles y auditoría, y se gestionó con control de cambios.

### 29 · Modelo NIST: del evento al impacto
Para seguridad usamos el modelo de NIST: fuente de amenaza, evento, vulnerabilidad, condición predisponente, probabilidad e impacto. Un ejemplo: un atacante con credenciales robadas descarga datos de pacientes. Lo reducimos con MFA, roles, bloqueo por intentos y auditoría. Antes de publicar la aplicación faltan HTTPS y la cookie HttpOnly.

### 30 · Plan de contingencia y oportunidades
El plan de contingencia es el método alternativo si el riesgo ocurre, y es distinto de la reserva, que son las horas para cubrirlo. Si a siete días del plazo la cadena de Bases de Datos II pierde toda su holgura, entregamos el alcance mínimo: ER, modelo estrella, ETL y ocho consultas. También registramos oportunidades, como compartir la plantilla CSV con otros grupos.

### 31 · Inventario de equipos y CVE
En el laboratorio de vulnerabilidades inventariamos un equipo del grupo frente a un CVE crítico y a uno vigente de su versión. El equipo está fuera del rango afectado por el crítico y ya trae la corrección del vigente. La conclusión es que un CVE grave en un equipo actualizado deja un riesgo residual bajo, y el control es mantener las actualizaciones al día.

---

## Calidad

### 32 · Especificación de calidad medible
Elegimos cinco características de ISO/IEC 25010 y a cada una le pusimos unidad, método de medición, mínimo y meta. Fiabilidad del ETL: diferencia cero. Seguridad: MFA, trazabilidad y aislamiento entre entidades al 100 %. Eficiencia: la consulta 8, con la tabla de resumen, corre unas siete veces más rápido y por debajo de dos segundos. Adecuación funcional: 103 de 103 pruebas en verde. Siete de los ocho atributos cumplen, y la usabilidad se midió con una prueba que ya ejecutamos.

### 33 · La calidad en los siete dominios del PMBOK 8
PMBOK 8 trata la calidad como un principio en sus siete dominios, no como una etapa final. En cronograma, por ejemplo, las pruebas están dentro de cada entregable. En finanzas, los paquetes de calidad suman 17 horas de las 168.

### 34 · Normas y estándares: dónde se aplica cada una
PMBOK 8 es el marco. ISO 21502 da el detalle de riesgos y calidad en la gestión. ISO/IEC 25010 define las características medibles del producto. NIST 800-30 estructura los riesgos de seguridad. CVSS mide la severidad. Scrum organiza los sprints, e IEEE da el formato de los documentos. HL7 FHIR es un extra técnico. Una aclaración honesta: no aplicamos ISO 27001 de manera formal ni tenemos certificación; los controles de seguridad son propios.

### 35 · Defectos corregidos y prueba de usabilidad (SUS)
Estos son defectos reales y cómo los corregimos. Por ejemplo, la tabla de sumarización era casi tan grande como el hecho, y la redujimos de 10,106 a unas 1,800 filas al quitar la geografía. Para la usabilidad usamos el cuestionario SUS, de diez preguntas, con cinco tareas. La tarea 1, registrar una paciente, es la que mide nuestra meta.

---

## Cierre

### 36 · Declaración de uso de IA
Declaramos el uso de IA: usamos Claude Code, con el modelo Claude Sonnet 5.5, a partir de instrucciones del grupo, para diseñar, redactar y programar. El apéndice detalla la herramienta, el prompt, el propósito, las secciones y el nivel de modificación: revisamos a mano aproximadamente el 70 % del contenido generado. Es una regla del curso: omitir la declaración limita la nota máxima al 60 %, y por eso es el riesgo R8.

### 37 · Pendientes y cómo se cierran
Cerramos con transparencia. Ya están hechos los roles, las estimaciones validadas, la declaración de IA y la prueba de usabilidad. Quedan cuatro cosas, cada una con responsable y forma de cerrarse: registrar las horas reales para reemplazar el supuesto de costo, verificar el catálogo de municipios, que tiene 339 contra 340 oficiales, los controles necesarios antes de publicar la aplicación de verdad, y la revisión final del Word.

### 38 · Lecciones aprendidas
Lo que funcionó: calcular el cronograma, el PERT y el valor ganado con un script; reconciliar la fuente contra el almacén; separar lo predictivo de lo ágil; usar las pruebas automáticas como criterio de terminado; y declarar límites y supuestos. Lo que haríamos distinto: decidir el motor de base de datos al inicio, registrar las horas reales desde el primer día, y congelar el alcance, porque MFA, roles y auditoría se agregaron al final y sumaron doce horas.

### 39 · Preguntas frecuentes de la exposición
Dejamos en pantalla las preguntas más probables con su respuesta corta, para la ronda de preguntas.

### 40 · Referencias
Estas son las referencias: la OPS, PMBOK 8, ISO 21502, ISO/IEC 25010, NIST 800-30, Watt y la base de vulnerabilidades NVD.

### 41 · Cierre: qué se lleva el curso
Para cerrar: un enfoque híbrido, con Fase 0 predictiva y sprints ágiles, apoyado en PMBOK 8, ISO 21502, ISO/IEC 25010 y NIST 800-30, con números que se pueden recalcular y riesgos con dueño y reserva. Gracias. Quedamos atentos a sus preguntas.

---

## Respuestas para la ronda de preguntas

- **¿Por qué híbrido y no solo ágil?** El plazo y los entregables los fija el curso; la aplicación evoluciona con un backlog priorizado.
- **¿Qué es la holgura y por qué importa?** Son los días que una actividad puede atrasarse sin atrasar el proyecto. La cadena de Bases de Datos II tiene dos.
- **¿Por qué horas y no dinero?** No hay gasto monetario; las horas-persona son el costo real.
- **¿Por qué una reserva de 13 % y no de 10 %?** Las respuestas a riesgos suman 19 horas; el 10 %, 16.8 horas, no alcanza; el 13 %, 21.8 horas, deja 2.8 de margen.
- **¿Qué significa un SPI de 1.27?** Valor ganado entre valor planificado: vamos adelantados, según porcentajes de avance estimados.
- **¿Por qué el CPI y el EAC son supuestos?** No registramos las horas reales; se asume costo real igual al valor ganado, lo que da CPI 1.00 y EAC 168 horas. Se recalcula con las horas reales.
- **¿Hubo cambios de alcance?** Sí: el 24 de octubre se agregó seguridad y usuarios, paquete 3.4, con 12 horas más, y se registró con control de cambios.
- **¿Severidad y riesgo son lo mismo?** No: una vulnerabilidad de 10.0 puede dejar un riesgo bajo si el equipo ya está corregido.
- **¿Tienen certificación de seguridad?** No. Aplicamos controles propios, como MFA, roles y bitácora; ISO 27001 queda como mejora futura.
- **¿Qué pasa si se atrasa el ETL?** Tiene dos días de holgura; si se pierden, se activa la contingencia: entregar el alcance mínimo.
