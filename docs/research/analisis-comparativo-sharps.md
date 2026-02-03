# Informe técnico sobre “sharp” en el proyecto de value betting NFL y comparación de casas “sharp”

## Contexto del proyecto y alcance de la investigación

En tu pre-diseño, “sharp” no significa “afilado” en sentido físico: se usa como jerga de apuestas deportivas para referirse a **bookmakers cuyas cuotas tienden a ser más eficientes**, y que por tanto sirven como **benchmark** para derivar valor esperado positivo cuando una casa “soft” se desvía. fileciteturn0file0

El documento define explícitamente el marco “**Sharp vs Soft**”, y propone una estrategia de **value betting derivado de arbitraje**: si aparece un arbitraje (o casi-arbitraje) entre una sharp y la soft objetivo (Versus), se interpreta que la cuota de la soft está “pagando de más” respecto a la probabilidad “real” implícita de la sharp. fileciteturn0file0

Los “sharps” **nombrados** en el documento son:

- **Circa Sports** (mencionada como “la MÁS sharp en NFL”, aunque con la limitación operativa de no estar disponible vía APIs públicas en tu planteamiento). fileciteturn0file0  
- **Pinnacle**, **FanDuel** y **DraftKings** (estas tres como conjunto de referencia consultadas en paralelo). fileciteturn0file0  

Este informe responde a dos preguntas técnicas:

- Entre **Circa, Pinnacle, FanDuel y DraftKings**, ¿cuál puede considerarse “más sharp” bajo criterios defendibles (técnicos y prácticos) para tu caso de uso (NFL pre-partido; player props + mercados de equipo)?  
- ¿Qué otras fuentes/casas podrían ser “igual o más sharp” y por tanto relevantes como benchmark?

> Nota de rigor: “Sharpness” **no tiene un estándar universal** y además **varía por deporte y por tipo de mercado** (main markets vs props). Incluso servicios que intentan medirlo acaban concluyendo que depende del mercado concreto. citeturn7search1turn11view6turn11view7  


## Qué significa “sharp” en términos técnicos

### Sharp como microestructura de mercado: price discovery y “market makers”

En literatura económica reciente sobre mercados online de apuestas, se describe un contraste muy claro entre “soft” y “sharp”:

- Los **sharp bookmakers** compiten con **márgenes bajos** (precios más atractivos), buscan **alto volumen**, aceptan apuestas de jugadores informados/sindicatos, y **usan esa información** (el flujo de apuestas) para ajustar sus cuotas. citeturn9view7  
- En ese esquema, algunos “sharps” actúan como **market makers**: su precio guía a otros operadores (que los siguen o copian). citeturn11view8turn9view7  

Esto encaja también con explicaciones “desde dentro” del sector: el mercado se comporta como “follow the leader”; ciertos libros “marcan” el precio, y otros mueven cuando el líder mueve. citeturn11view8  

En resumen operativo:  
**Un sharp “de verdad” no es el que tiene más marketing**, sino el que participa de forma central en el descubrimiento de precio (price discovery), con límites suficientemente altos para atraer dinero informado y con márgenes que incentivan ese flujo. citeturn9view7turn11view8turn9view4  

### Sharpness medible: márgenes, eficiencia y CLV

Para pasar de jerga a ingeniería, necesitas métricas.

La más básica (y muy útil para tu proyecto) es el **margen** o **overround**. En términos de teoría de cuotas: si conviertes cuotas en probabilidades implícitas, en ausencia de arbitraje “justo”, la suma de probabilidades implícitas tiende a ser **≥ 1**; el exceso sobre 1 captura el margen/commission de la casa (y por tanto la “fricción” que estás pagando). citeturn14view0  

Otra métrica famosa en evaluación de apuestas es el **Closing Line Value (CLV)**: si tu precio sistemáticamente “bate” a la línea de cierre (especialmente en mercados eficientes), suele interpretarse como evidencia de edge. Aunque no toda la bibliografía está en abierto aquí, sí existe literatura y práctica profesional que trata las **cuotas de cierre** como el punto donde el mercado ha absorbido más información. citeturn1search9turn9view4  

La propia visión de un book orientado a sharps (Circa) describe exactamente esta dinámica: el “opening line” es un punto de partida; los profesionales “martillean” el precio hacia donde creen que debería estar, y en mercados grandes como NFL la información se incorpora casi en tiempo real. citeturn9view4  

### Un matiz crítico para tu caso: props ≠ main markets

Aquí viene el punto que rompe muchos diseños “top-down” si no se explicita:

- Expertos de mercado de props en NFL subrayan que **los market makers clásicos (Pinnacle/BetCris/Circa)** pueden ser referencia excelente en spreads/totales, pero **no necesariamente** en player props: suelen tener **prop sheets limitadas** y las publican más tarde; además “no les importa tanto” el prop market comparado con los límites enormes que manejan en los mercados principales. citeturn11view7  
- Incluso se afirma explícitamente que **Pinnacle externaliza líneas de props** a un proveedor (Swish Analytics), lo cual debilita la idea de que “Pinnacle = verdad” en props. citeturn13search0  

Este matiz es clave porque tu proyecto prioriza **player props**. fileciteturn0file0  


## Criterios de “sharpness” aplicables a tu proyecto y cómo medirlos

Para que la comparación sea rigurosa, separo **dos ejes** (porque mezclarlo todo en una sola nota suele producir decisiones malas):

- **Sharpness en mercados principales NFL**: spreads, totales, moneylines (alta liquidez, price discovery fuerte).  
- **Sharpness en NFL player props**: mercados numerosos, más ilíquidos, con más externalización y límites más bajos.

### Métricas recomendadas

| Métrica | Qué intenta capturar | Cómo se operacionaliza en un sistema |
|---|---|---|
| Rol en price discovery | Si el book “marca” el precio o sigue a otros | Análisis lead–lag de movimientos: ¿quién se mueve primero y quién reacciona? (time series) citeturn11view8turn9view4 |
| Margen (overround/vig) | Cuánto “ruido” introduces al inferir probabilidad real | Convertir cuotas a prob. implícitas y medir suma ≥1; comparar márgenes relativos citeturn14view0 |
| Límites y política ante ganadores | Si acepta “dinero informado” (señal) o lo expulsa | Evidencia pública de high limits/no bans vs stake factoring/limitaciones citeturn0search1turn9view6turn12view0 |
| Profundidad y consistencia en props | Si puede sostener pricing fino en muchas props | Cobertura (nº de props), uniformidad vs mercado, y backtest de calibración por tipo de prop citeturn11view7turn13search0 |
| Dependencia de proveedores externos | Si el “sharp” es realmente el book o su proveedor | Señales de outsourcing/managed trading en props y trading B2B citeturn13search0turn14view6 |
| Accesibilidad de datos (criterio práctico) | Si puedes usarlo como benchmark real en tu bot | API oficial, disponibilidad en agregadores, estabilidad legal/ToS; Pinnacle restringe APIs a casos aprobados citeturn2search20turn14view6turn0file0 |

### Estándares y patentes: qué aportan (y qué no)

En estándares regulatorios tipo **GLI-33** (disponible en español), el foco es **integridad técnica, controles, auditoría y cumplimiento** de un “Event Wagering System”. No es un estándar para decir “este book es más sharp”: regula **cómo debe operar el sistema**, no la calidad estadística de las cuotas. citeturn9view9  

En patentes, sí aparecen piezas tecnológicas relevantes para props (por ejemplo, plataformas de optimización de cuotas y análisis de correlación en parlays de props). Esto impacta la capacidad de un operador de ofrecer props complejas sin exponerse a correlaciones mal gestionadas; pero, de nuevo, **no certifica** que el pricing sea “más verdadero”, solo que hay métodos para gestionarlo. citeturn14view4  


## Comparativa de los “sharps” nombrados: Circa vs Pinnacle vs FanDuel vs DraftKings

### Resumen cualitativo (con lo más “cargante” de cada uno)

**Pinnacle**  
Está ampliamente descrito como operador con modelo **low margin + high limits**, y explícitamente comunica un enfoque de **límites altos, márgenes bajos y sin banear al jugador por ser sharp**. citeturn0search1  
Desde la óptica de price discovery, análisis de “market makers” lo sitúan como **líder histórico** y además afirman que **sigue siendo market maker principal en deportes altamente eficientes como NFL**. citeturn11view8  
Punto débil importante para tu caso: en player props se señala que **no es necesariamente una referencia “pura”** porque externaliza líneas a un proveedor (Swish). citeturn13search0  

**Circa Sports**  
A nivel de posicionamiento, se presenta como sportsbook que “da la bienvenida” a sharps y busca un enfoque “bettor-friendly” tanto para sharps como para público general. citeturn12view0  
Su contenido propio sobre formación de líneas enfatiza la lógica de mercado: profesionales dictan el precio final y NFL incorpora información muy rápido. citeturn9view4  
En análisis de market makers se dice que Circa **ha expresado** intención de convertirse en market maker en mercados selectos; es decir, se le reconoce aspiración e influencia, aunque no siempre se le pinta como “el” líder global de NFL (dependiendo de la fuente). citeturn11view8  

**FanDuel**  
En USA regulado, hay evidencia periodística de que los operadores (incluida FanDuel) aplican “stake factoring” (limitación/ajuste de límites a ciertos perfiles), aunque declaren que afecta a una fracción pequeña. citeturn9view6  
Como punto a favor en “capacidad analítica”, FanDuel adquirió la plataforma de analítica deportiva **numberFire** con intención explícita de integrar capacidades predictivas sobre rendimiento de jugadores y equipos. citeturn14view5  
En mediciones tipo “sharpness por mercado”, se insiste en que **puede ser muy fuerte en props** (aunque no necesariamente top en otros mercados). citeturn7search1turn11view6  

**DraftKings**  
Comparte el patrón de operador retail USA con capacidad de limitar (la discusión regulatoria sobre limitaciones incluye a DraftKings dentro del conjunto de operadores representados). citeturn9view6  
En análisis cuantitativos no académicos pero basados en cierres/ponderaciones, DraftKings suele salir razonablemente bien en secundarios en algunos deportes (por ejemplo NBA en el análisis citado), pero por detrás de ciertas referencias en props dependiendo del deporte. citeturn11view6  

### Tabla comparativa de atributos clave

| Atributo | Circa Sports | Pinnacle | FanDuel | DraftKings |
|---|---|---|---|---|
| Perfil “market maker” / price discovery | Reconocida como book pro‑friendly; expresa intención de ser market maker en mercados selectos citeturn11view8turn12view0 | Considerada líder histórico de price discovery; se afirma que sigue siendo market maker principal en NFL citeturn11view8 | Más cerca de “retail con influencia en props” que de market maker universal citeturn7search1turn11view6 | Similar a FanDuel: retail con fuerza por segmentos citeturn11view6 |
| Filosofía de límites/aceptación de sharps | “Welcomes sharp bettors” (posicionamiento explícito) citeturn12view0 | High limits + low margins + “no bans for being sharp” (mensaje explícito) citeturn0search1 | Evidencia de “stake factoring” (limitaciones a perfiles) citeturn9view6 | Evidencia de “stake factoring” en el ecosistema regulado citeturn9view6 |
| Robustez como benchmark en spreads/totales | Alta (por enfoque pro y dinámica de mercado en NFL) citeturn9view4turn12view0 | Muy alta (liderazgo de price discovery en NFL según fuente) citeturn11view8turn9view7 | Media (mercado grande, pero modelo retail) citeturn9view6 | Media (mercado grande, pero modelo retail) citeturn9view6 |
| Robustez como benchmark en player props NFL | Limitada: se remarca que market makers clásicos no son “la” referencia para props citeturn11view7 | Limitada: además se afirma outsourcing de props a Swish citeturn13search0turn11view7 | Potencialmente alta en props (según análisis por mercados y enfoque analítico) citeturn7search1turn14view5 | Potencialmente media‑alta en props (por peso en secundarios en algunos deportes) citeturn11view6 |
| Riesgo de homogeneidad por proveedores | — | Alto en props si externaliza líneas citeturn13search0turn14view6 | Variable (no demostrado aquí outsourcing específico; sí capacidad analítica propia vía numberFire) citeturn14view5 | Variable citeturn9view6 |
| Encaje práctico en tu bot (datos) | En tu documento se advierte dificultad de API pública fileciteturn0file0 | API oficial restringida a casos aprobados; fuerte protección de feeds citeturn2search20turn14view6 | Suele estar en agregadores comerciales; sin bloqueo “conceptual” de benchmark | Similar a FanDuel |

### Comparativa cuantitativa (matriz de decisión)

He construido una **puntuación heurística (0–100)** separando mercados principales y props. No pretende ser “verdad absoluta”; es una **traducción de evidencia pública** a una decisión técnica, y sirve sobre todo para forzarte a explicitar por qué eliges un benchmark.

El gráfico y la tabla mostrados en esta conversación reflejan:

- **Mercados principales NFL (spreads/totales/ML):** Pinnacle y Circa salen arriba por rol market‑maker/pro‑friendly y por el peso del price discovery en NFL atribuido a Pinnacle. citeturn11view8turn9view7turn12view0  
- **Player props NFL:** FanDuel y DraftKings salen mejor porque fuentes especializadas advierten que los market makers clásicos no son el “sharp” ideal en props, y porque se afirma outsourcing de props en Pinnacle. citeturn11view7turn13search0turn7search1turn14view5  

> Interpretación importante: si ponderas 50/50 main markets vs props (aproximación razonable para “player props + actuaciones de equipo” de tu doc), Pinnacle queda ligeramente arriba, pero **Circa y FanDuel empatan prácticamente** en el segundo escalón por razones distintas. fileciteturn0file0  


## Otros “sharps” o alternativas más “sharp” (o suficientemente relevantes)

### Books adicionales típicamente citados como market makers

Fuentes del sector señalan otros nombres recurrentes en price discovery:

- **BetCRIS (BetCris)**: se indica que ha absorbido acción sharp en la última década, especialmente en deportes USA, y que se ha vuelto “market of choice” para originadores por disponibilidad temprana y límites altos. citeturn11view8  
- **BookMaker**: aparece repetidamente en listados/mediciones como book fuerte en mercados principales, y se le incluye como market maker en explicaciones de la industria. citeturn11view8turn11view6  

Si tu objetivo fuese “subir un peldaño” respecto a tu set actual, **BetCRIS y BookMaker** son los dos candidatos más serios a investigar primero (por rol de market making más que por marketing). citeturn11view8  

### Exchanges y “consensus lines” como benchmark superior

Hay una idea que, conceptualmente, puede ser “más sharp” que elegir *un* book:

- Un entorno de **exchange** agrega acción y contra‑acción de forma descentralizada; por eso se comenta que muchos sportsbooks miran exchanges para ver cómo se está formando el mercado. citeturn11view8  

En tu contexto, esto sugiere una alternativa potente: **usar una “línea consenso sin vig”** (blend) construida a partir de varios market makers y/o exchange. De hecho, existen productos comerciales que venden exactamente eso: una línea “vig‑free” combinada de market makers para evitar tener que adivinar cuál es el sharp “correcto” en cada deporte. citeturn8search6turn11view8  

No es imprescindible comprar nada para copiar la idea: la versión DIY es “media/mediana no‑vig de varios sharp sources” + evaluación posterior contra cierre.

### Qué pasa con “industrial standards” y patentes en esta selección

- Estándares como **GLI-33** ayudan a evaluar que un sistema de apuestas sea auditable/seguro/íntegro, pero **no te dicen** cuál es más “sharp” como estimador de probabilidad. Esto refuerza que “sharpness” es un fenómeno de mercado, no de compliance. citeturn9view9  
- Patentes de optimización y correlación en props (p. ej. para parlays) indican que existe ingeniería fuerte en gestión de riesgo de props; aun así, son más indicativas de “capacidad de producto” que de “cuotas más verdaderas”. citeturn14view4  


## Conclusiones y recomendaciones específicas para tu sistema

### Qué “sharp” es el más “sharp” entre los nombrados

Con lo que permite justificar la evidencia consultada, y distinguiendo por tipo de mercado:

- **Para mercados principales NFL (spreads/totales/ML): Pinnacle** es la elección más defendible como “sharp #1”, porque se la describe como líder histórico de price discovery y se afirma que **sigue siendo market maker principal en NFL**; además su mensaje corporativo enfatiza high limits/low margins/no bans a sharps. citeturn11view8turn0search1turn9view7  
- **Circa** queda muy cerca y es excelente como “sharp NFL” desde la óptica de book pro‑friendly (welcome sharps) y dinámica de mercado; pero algunas fuentes la presentan más como **actor influyente/aspirante market maker por nichos**, no necesariamente como el líder global de NFL. citeturn12view0turn11view8turn9view4  
- **Para NFL player props: no hay un “sharp” único** en sentido clásico. Aun así, si solo puedes escoger uno de los nombrados como referencia operativa para props, **FanDuel** suele ser el candidato más razonable por: (a) fortaleza percibida en props en mediciones por mercados, y (b) apuesta explícita por analítica predictiva (numberFire). citeturn11view6turn7search1turn14view5turn11view7  
- **DraftKings** puede ser “casi tan útil” como FanDuel en props según el deporte/segmento, pero con la evidencia aquí disponible queda un escalón por debajo en el rol de benchmark “prop‑centric”. citeturn11view6turn9view6  

### Recomendación técnica para mejorar tu definición de “sharp” dentro del algoritmo

Tu diseño actual usa “la mejor cuota entre las 3 sharps” como entrada para el cálculo de arb/valor. fileciteturn0file0  
Esto es muy bueno para **encontrar gaps**, pero tiene un riesgo conceptual:

- La “mejor cuota” dentro de un conjunto heterogéneo **no siempre** es la estimación más precisa de probabilidad; a veces es un outlier temporal (retraso, sesgo de cartera, o micro‑estrategia de shading). Esto es especialmente delicado en props, donde incluso se advierte que el enfoque “un sharp como verdad” no funciona igual. citeturn11view7turn13search0  

Una alternativa más robusta (y fácil de implementar) es:

- Convertir cada sharp a **probabilidad sin vig** (devig) y usar una **mediana** o una **media ponderada** por “confianza” (p. ej., pesos distintos para main markets vs props). La base matemática de “implied probabilities sum ≥ 1” y el concepto de margen están en la literatura de cuotas/arbitraje. citeturn14view0  

### Recomendación práctica: datos y viabilidad

Tu documento ya anticipa dos fricciones prácticas:

- Circa no estaría disponible vía API pública (en tu planteamiento). fileciteturn0file0  
- Pinnacle, además, restringe su API a acuerdos “bespoke” y menciona acceso para iniciativas académicas aprobadas, lo que complica depender de una API oficial. citeturn2search20turn14view6  

Esto sugiere una decisión pragmática:

- Para **operar hoy**, puede tener sentido usar **agregadores comerciales** para capturar precios de market makers/retail, y reservar “Pinnacle/Circa” como benchmark cuando el feed sea estable y legalmente claro (sin depender de endpoints inestables). citeturn2search29turn14view6  

### Información que falta para cerrar el análisis con rigor “de laboratorio”

Con lo disponible se puede recomendar, pero si quieres un veredicto “a prueba de balas” faltan datos que solo tú puedes aportar o recolectar:

- Qué porcentaje real de tu volumen objetivo será **player props** vs **team markets** (la ponderación cambia el “ganador”). fileciteturn0file0  
- Qué mercados exactos de props (yards, receptions, anytime TD, etc.) y en qué ventana temporal (openers vs cierre): la “sharpness” en props cambia mucho con el timing. citeturn11view7turn9view4  
- Un dataset propio (aunque sea de 4–8 semanas) con **odds time‑stamped** de Versus + tus sharps candidatos, para medir: lead–lag, overround efectivo, y calibración por mercado.

Con esos datos, ya puedes medir “sharpness” de forma empírica (no solo por reputación) y decidir si tu sharp #1 debe ser uno único o un consenso no‑vig. citeturn11view8turn14view0