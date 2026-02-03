# Ranking de sharpness para NFL: La guía definitiva para sistemas de value betting

Para mercados principales de NFL, **Circa Sports y Pinnacle comparten el liderazgo**, con Circa dominando en Estados Unidos y Pinnacle manteniéndose como referencia global. Sin embargo, para **player props no existe ningún libro verdaderamente sharp** — esta es la conclusión más crítica para tu sistema. Los libros sharp priorizan mercados principales ($100,000+ de límites) mientras mantienen límites mínimos en props ($250-500), e incluso Pinnacle externaliza sus líneas de props a Swish Analytics.

## El consenso empírico sobre mercados principales

Los datos cuantitativos de Pikkit, que miden hacia qué líneas se mueven otros sportsbooks (mayor peso = más sharp), revelan un patrón consistente. Para mercados principales (spreads, totals, moneylines), el ranking se estructura así: **Pinnacle (1.18)**, seguido muy de cerca por **Circa (1.155)** y **BookMaker (1.118)**. La brecha entre el primer y quinto lugar es mínima, indicando alta eficiencia en la cúspide del mercado.

La comunidad profesional en foros como SBR y análisis de Unabated confirman que "Circa podría estar superando a Pinnacle en deportes americanos". Durante la temporada regular de NFL, Circa acepta apuestas de **$100,000** en spreads y totals, mientras la mayoría de casas de Nevada limitan a $1,000-$2,000. Esta liquidez superior atrae dinero sharp que antes fluía hacia SuperBook, y otros sportsbooks ahora copian las líneas de Circa en lugar de crear las propias.

## Player props: La realidad que cambia tu estrategia

Establish The Run lo expresa claramente: "En verdad, no existe libro sharp para props, al menos no de la manera que existe para spreads y totals. El método top-down — donde un apostador elige un libro sharp como fuente de verdad y busca diferencias en otros libros — **no es realmente posible con props**."

¿Por qué? Los libros más eficientes del mundo cuelgan límites de **$250 antes del gameday y quizás $500 el día del partido** para player props, mientras aceptan apuestas de seis cifras en resultados de partidos. Los props simplemente no justifican la inversión en market-making profesional. Pinnacle ni siquiera crea sus propias líneas de props — las externaliza a Swish Analytics.

Para props en NFL específicamente, los datos de Pikkit muestran resultados sorprendentes: Pinnacle lidera marginalmente, seguido por FanDuel, luego BookMaker, Circa (que ofrece muy pocos props comparado con competidores), y BetOnline. **FanDuel emerge como potencial líder** — origina sus propios números separados de DraftKings/Caesars/MGM, posee la empresa de analytics Numberfire, y en MLB sus props muestran dominio significativo (peso de 1.236 vs. Pinnacle en 0.918).

## Análisis de cada casa candidata

### Circa Sports
**Sharpness:** ⭐⭐⭐⭐⭐ para mercados principales NFL | **Accesibilidad:** ⚠️ Sin API pública

Circa opera bajo el modelo "old-school Vegas" de Derek Stevens: acepta winners sin banearlos, mantiene hold del **3-4%** (vs. 4-6% en retail books), y publica las líneas del Circa Million Contest antes que otros libros, moviendo efectivamente todo el mercado NFL semanal. Su equipo incluye Matt Metcalf (ex apostador profesional) y Nick Bogdanovich (oddsmaker del Hall of Fame).

**Acceso a datos:** Circa recomienda oficialmente los servicios Don Best, Spank Odds y Unabated. Los proveedores confirmados con cobertura Circa incluyen **OpticOdds** (200+ sportsbooks, SSE streaming, sub-segundo latencia), **Unabated** ($3,000+/mes, incluye "Unabated Line"), y **SportsDataIO**. The Odds API **NO incluye Circa** — verificado en su lista completa de sportsbooks. Para acceso gratuito, la app de Nevada permite ver odds sin geolocalización ni fondos depositados.

### Pinnacle
**Sharpness:** ⭐⭐⭐⭐⭐ global | **Accesibilidad:** ⚠️ API restringida desde julio 2025

Pinnacle mantiene los mejores márgenes del planeta deporte a deporte. Sigue siendo el benchmark para CLV (Closing Line Value) y sports no-americanos. Para NFL, sus spreads y totals son referencia, pero sus props tienen límites mínimos y están externalizados.

**Acceso a datos:** La API directa de Pinnacle **se cerró al público general en julio 2025** — ahora requiere aplicación a api@pinnacle.com para "high value bettors, commercial partnerships, academics". The Odds API incluye Pinnacle (región EU) pero con delay. **OpticOdds** y **Unabated** ofrecen feeds directos con menor latencia.

### BookMaker.eu (BetCRIS Group)
**Sharpness:** ⭐⭐⭐⭐⭐ para mercados principales | **Accesibilidad:** ✅ Disponible vía APIs

Fundado en 1985, BookMaker es "donde la línea se origina" — frecuentemente primero en publicar NFL los domingos por la noche. Filosofía "no ban for winning" con límites de hasta **$50,000 por lado** en gameday NFL. Props limitados a $250-500, igual que Pinnacle.

**Acceso a datos:** Cubierto por OpticOdds, SportsDataIO y OddsJam. Guest view permite ver odds sin login.

### BetOnline
**Sharpness:** ⭐⭐⭐⭐ | **Accesibilidad:** ✅ Amplia cobertura API

25+ años operando, líneas "opinionadas" que no solo siguen consenso. NFL spreads hasta $25,000 con rebets cada 61 segundos. **Cobertura de props más extensa** que competidores offshore con límites superiores.

**Acceso a datos:** Incluido en OpticOdds, SportsDataIO, OddsJam y The Odds API.

### Heritage Sports
**Sharpness:** ⭐⭐⭐⭐ | **Accesibilidad:** ❌ Limitada

Juice reducido (-108 vs -110 estándar) proporciona edge matemático significativo a largo plazo. Trata a todos como sharps, no limita rápidamente. Límites NFL de $3,000-$10,000. No encontrado en proveedores principales de APIs.

### 5Dimes
**Estado:** ❌ CERRADO — Operaciones US terminaron septiembre 2020 ($46.8M settlement), operaciones europeas cerradas mayo 2023. No es opción viable.

### FanDuel y DraftKings
**Sharpness:** ⭐⭐⭐ retail, pero FanDuel emerging en props | **Accesibilidad:** ✅ Vía tu API existente

Para mercados principales, peso de ~1.02 (followers, no leaders). Sin embargo, **FanDuel muestra potencial como market-maker de props** — en MLB props demostró dominio significativo donde otros libros movían hacia sus números, no al revés.

## Proveedores de datos: Comparativa para tu sistema

| Proveedor | Pinnacle | Circa | BookMaker | BetOnline | Precio |
|-----------|----------|-------|-----------|-----------|--------|
| **OpticOdds** | ✅ | ✅ | ✅ | ✅ | Enterprise (contactar) |
| **Unabated** | ✅ | ✅ | Probable | ✅ | $3,000+/mes |
| **The Odds API** | ✅ (delay) | ❌ | ❌ | ✅ | $20-199/mes |
| **SportsDataIO** | ❌ | ✅ | ❌ | ✅ | Enterprise |
| **OddsJam** | ✅ | Probable | ✅ | ✅ | ~$500-1k/mes API |

**OpticOdds** ofrece la cobertura más comprehensiva: 200+ sportsbooks incluyendo Circa, Pinnacle, BookMaker y offshore extensivo. Sub-segundo latencia, SSE streaming, usado por BetMGM y operaciones de trading profesional.

**Unabated** incluye feature único: el "Unabated Line" — línea sin vig creada por su equipo de data science, ponderada por apostadores sharp y velocidad hacia closing line. WebSocket streaming sin rate limits.

## Recomendación final para tu sistema de value betting NFL

### Para mercados principales (spreads, game totals, moneylines)

Usa **Pinnacle + Circa combinados** como referencia sharp. La realidad es que ningún libro individual es el más sharp en todo — los profesionales usan blend ponderado. Tu setup actual con Pinnacle vía API es válido. Para añadir Circa:

1. **Opción premium:** OpticOdds API (contactar para pricing) — acceso directo a ambos
2. **Opción media:** Unabated ($3,000/mes) — incluye Unabated Line que ya combina market-makers
3. **Opción económica:** The Odds API ($99/mes) para Pinnacle + app gratuita Circa Nevada para verificación manual

### Para player props: Cambia de estrategia

El método top-down que funciona para spreads **no es viable para props**. Recomendaciones:

1. **No uses solo un libro sharp como referencia** — no existe para props
2. **Usa proyecciones propias** como fuente de verdad (estilo DFS): herramientas como Run the Sims, THE BLITZ, o modelos propios basados en datos
3. **FanDuel como señal emergente** — monitorea si continúa siendo price-leader en props
4. **Caesars como secondary check** — límites más altos para originators, mueve agresivamente en acción
5. **Compara contra múltiples libros** buscando consensus deviation en lugar de single-book deviation

### Para team totals

Sigue la jerarquía de mercados principales: **Pinnacle/Circa/BookMaker** como benchmark. Disponibles a través de los mismos proveedores.

### Arquitectura sugerida

```
SHARP REFERENCE LAYER:
├── Pinnacle (vía OpticOdds o The Odds API)
├── Circa (vía OpticOdds o Unabated) 
└── BookMaker (vía OpticOdds) como tercera validación

SOFT BOOKS (tu API actual):
├── FanDuel
├── DraftKings
└── [Otros retail books]

PLAYER PROPS:
├── Modelo de proyecciones propio (primary)
├── Consensus de múltiples books (secondary)
└── FanDuel como señal de mercado emergente
```

## Conclusión

El ranking definitivo de sharpness para NFL es: **Circa ≈ Pinnacle > BookMaker > BetOnline > Heritage** para mercados principales. Para props, **no existe referencia sharp viable** — el mercado es ineficiente por diseño (bajos límites, externalización de líneas). Tu sistema debería usar Pinnacle + Circa como referencia para spreads/totals vía OpticOdds o Unabated, mientras desarrolla modelo de proyecciones interno para props en lugar de depender de método top-down. La brecha de eficiencia en props es precisamente donde existe mayor oportunidad de edge — pero requiere enfoque analítico diferente al de mercados principales.