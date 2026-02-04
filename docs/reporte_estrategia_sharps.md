# Reporte: Estrategia de Sharps para Value Betting NFL

> **Fecha:** 30 de Enero de 2026  
> **Estado:** ✅ Decisiones finales validadas

---

## Resumen Ejecutivo

| Tipo de Mercado | Sharps | Estrategia | Justificación |
|-----------------|--------|------------|---------------|
| **Mercados principales** | Circa + Pinnacle | First-come | Ambos ~1.15-1.18 peso, equivalentes |
| **Player Props** | Solo FanDuel | Directo | No hay sharp puro; FanDuel es el mejor proxy |

---

## 1. Decisiones Finales

### 1.1 Mercados Principales (Spreads, Totals, ML)

```
SHARPS: Circa Sports + Pinnacle
ESTRATEGIA: First-come (la primera que responda)
```

**Justificación:**
- Circa y Pinnacle tienen pesos de influencia prácticamente idénticos (1.155 vs 1.18)
- Ambos son market makers reales con high limits ($100K+ en NFL)
- **No hay beneficio en esperar a ambos** → la diferencia es marginal

**Implementación:**
```python
# Consultas en paralelo, usar la primera que llegue
async def get_main_market_sharp(market):
    done, pending = await asyncio.wait(
        [check_circa(market), check_pinnacle(market)],
        return_when=asyncio.FIRST_COMPLETED
    )
    for task in pending:
        task.cancel()
    return done.pop().result()
```

### 1.2 Player Props

```
SHARP: Solo FanDuel
ESTRATEGIA: Directo (sin timeout ni esperas)
```

**Justificación:**
- **No existe sharp verdadero para props** (conclusión de todos los documentos)
- Pinnacle externaliza props a Swish Analytics
- FanDuel posee Numberfire y muestra peso de 1.236 en MLB props
- DraftKings eliminado → simplifica arquitectura

**Implementación:**
```python
# Sin esperas, consulta directa
async def get_prop_sharp(market):
    return await check_fanduel(market)
```

---

## 2. ¿Por qué First-Come y No Media Ponderada?

| Enfoque | Complejidad | Latencia | Beneficio Real |
|---------|-------------|----------|----------------|
| Media ponderada | Alta | +100ms | Marginal (reducir outliers) |
| First-come | Baja | Mínima | **Suficiente** con umbral -1% |

**El umbral Arb% ≥ -1% ya actúa como filtro de calidad.** No necesitas promediar.

---

## 3. Gestión de Stake por Arb%

El Arb% determina el nivel de confianza y stake:

| Color | Rango Arb% | Interpretación |
|-------|------------|----------------|
| 🔴 | -1% a -0.5% | Valor mínimo, stake conservador |
| 🟠 | -0.5% a 1.5% | Valor moderado |
| 🟡 | 1.5% a 4% | Valor sólido |
| 🟢 | > 4% | Valor excelente, stake agresivo |

---

## 4. Disponibilidad de Datos (APIs RapidAPI)

✅ **Estrategia dual de APIs:**

| Sharp | API | Slug | Free Tier |
|-------|-----|------|-----------|
| Pinnacle | PinBook Odds | `pinnacle` | 550 req/mes (~18/día) |
| Circa Sports | Odds-API.io | `Circa` | 100 req/día |
| FanDuel | Odds-API.io | `FanDuel` | 100 req/día |

> **Hosts RapidAPI:**
> - Odds-API.io: `odds-api1.p.rapidapi.com`
> - PinBook: `pinbook-odds.p.rapidapi.com`

**Límites Free Tier combinados:** ~118 req/día (suficiente para desarrollo/testing)

---

## 5. Arquitectura Final

```
┌─────────────────────────────────────────────────┐
│              VERSUS (Driver)                     │
│           Polling continuo ~1-2s                 │
└───────────────────────┬─────────────────────────┘
                        │
          ┌─────────────┴─────────────┐
          ▼                           ▼
┌─────────────────────┐     ┌─────────────────────┐
│  MERCADO PRINCIPAL  │     │    PLAYER PROP      │
│  (spread/total/ML)  │     │                     │
├─────────────────────┤     ├─────────────────────┤
│ Circa ──┬── First   │     │ FanDuel → Directo   │
│ Pinnacle┘   Come    │     │                     │
└─────────────────────┘     └─────────────────────┘
          │                           │
          └─────────────┬─────────────┘
                        ▼
┌─────────────────────────────────────────────────────────────┐
│              DETECTOR DE VALOR                               │
│  Comparar: SHARP (lado A) vs VERSUS (lado B contrario)       │
│  Ej: Sharp Under @2.05 vs Versus Over @1.99                  │
│  Arb% = (1 - 1/2.05 - 1/1.99) × 100 = +0.97%                 │
│              Si Arb% ≥ -1% → Alertar                         │
└─────────────────────────────────────────────────────────────┘
                        │
                        ▼
┌─────────────────────────────────────────────────┐
│      DEDUPLICACIÓN + TELEGRAM                    │
│  🔴🟠🟡🟢 según Arb% para gestión de stake       │
└─────────────────────────────────────────────────┘
```

---

## 6. Conclusión

| Decisión | Estado |
|----------|--------|
| Circa + Pinnacle para main markets (first-come) | ✅ Validado |
| Solo FanDuel para props (directo) | ✅ Validado |
| Sin media ponderada | ✅ El umbral -1% es suficiente |
| Gestión de stake por color de Arb% | ✅ Definido |
| API RapidAPI con todos los sharps | ✅ Confirmado |
