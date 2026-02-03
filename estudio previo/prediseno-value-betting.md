# Pre-Diseño: Sistema Value Betting NFL (v2)

> **Fecha:** Enero 2026  
> **Estado:** Pre-diseño / Definición de requisitos

---

## 1. Fundamento Teórico: Value Betting desde Arbitraje

### 1.1 El Concepto de Sharp vs Soft

Las casas de apuestas se dividen en dos categorías según su eficiencia en la fijación de cuotas:

**Sharp Bookmakers:**
- Aceptan apostadores profesionales y grandes volúmenes
- Sus líneas se ajustan rápidamente con información del mercado
- Cuotas consideradas "eficientes" → reflejan la probabilidad real + margen
- Son el **benchmark** de la industria

**Soft Bookmakers:**
- Orientadas a apostadores recreativos
- Limitan o cierran cuentas de ganadores
- Líneas más lentas en ajustarse
- Frecuentemente ofrecen cuotas **ineficientes** (desviadas del valor real)

### 1.2 El Arbitraje Clásico

El arbitraje tradicional consiste en apostar a **ambos lados** de un mercado en diferentes casas, garantizando beneficio sin riesgo:

```
Ejemplo clásico:
  Casa A: Over 275.5 @ 2.10
  Casa B: Under 275.5 @ 2.05

  Probabilidades implícitas:
    Over:  1/2.10 = 47.62%
    Under: 1/2.05 = 48.78%
    Total: 96.40%

  Si el total < 100% → Arbitraje posible
  Beneficio garantizado: (100% - 96.40%) = 3.60%
```

**Problema del arbitraje puro:**
- Requiere capital en múltiples casas
- Las soft te limitan rápidamente si detectan patrón de arb
- Beneficios pequeños (1-5%) requieren volumen alto

### 1.3 La Estrategia de Value Betting desde Arbitraje

**Premisa central:** Si existe arbitraje entre una Sharp y una Soft, la cuota de la Soft tiene **valor esperado positivo** por sí sola.

**¿Por qué funciona?**

```
Situación de arbitraje:
  Sharp (Pinnacle): Over 275.5 @ 2.00  → Prob. implícita: 50%
  Soft (Versus):    Under 275.5 @ 2.05 → Prob. implícita: 48.78%

Interpretación:
  → Pinnacle (eficiente) dice que Over tiene ~50% de probabilidad
  → Por tanto, Under tiene ~50% de probabilidad real
  → Versus paga Under como si tuviera 48.78% de probabilidad
  → Estás cobrando 2.05 por algo que "vale" 2.00

  Valor esperado apostando solo Under en Versus:
    EV = (50% × 2.05) - 100% = +2.5%
```

**Ventajas sobre arbitraje puro:**
- Solo necesitas cuenta en la Soft
- Mayor rentabilidad por apuesta (no divides stake)
- Más difícil de detectar (apuestas "normales")
- Asumes varianza a corto plazo, pero EV+ a largo plazo

### 1.4 El Umbral de -1%

Aceptamos picks donde el arbitraje teórico sea **>= -1%**:

| Arb % | Significado | ¿Aceptamos? |
|-------|-------------|-------------|
| +3% | Arbitraje real, valor muy claro | ✅ |
| +1% | Arbitraje real, valor sólido | ✅ |
| 0% | Punto de equilibrio, cuota justa | ✅ |
| -0.5% | Ligeramente por debajo, aún con EV+ probable | ✅ |
| -1% | Límite inferior aceptable | ✅ |
| -2% | Demasiado por debajo, valor dudoso | ❌ |

**¿Por qué aceptar hasta -1%?**
- Las cuotas Sharp incluyen su propio margen (~2-3%)
- Un arb de -1% aún sugiere que la Soft está pagando de más
- Margen de seguridad conservador pero no excesivo

### 1.5 Fórmula de Detección

```
Arb % = (1 - 1/cuota_sharp - 1/cuota_soft_contraria) × 100

Donde:
  - cuota_sharp = MEJOR cuota entre las 3 Sharp disponibles
  - cuota_soft_contraria = cuota de Versus en el lado OPUESTO

Criterio: Si Arb % >= -1% → ALERTA
```

**Ejemplo completo:**

```
Mercado: Patrick Mahomes - Passing Yards 275.5

Sharp (mejor de las 3):
  Pinnacle Over @ 1.87
  FanDuel Over @ 1.90  ← MEJOR
  DraftKings Over @ 1.85

Soft:
  Versus Under @ 2.08

Cálculo:
  Arb % = (1 - 1/1.90 - 1/2.08) × 100
  Arb % = (1 - 0.5263 - 0.4808) × 100
  Arb % = -0.71%

  -0.71% >= -1% → ✅ ALERTA: Apostar Under 275.5 @ 2.08 en Versus
```

---

## 2. Concepto de Negocio

| Aspecto | Definición |
|---------|------------|
| **Estrategia** | Value betting derivado de arbitraje |
| **Premisa** | Las Sharp reflejan probabilidades reales; la Soft es ineficiente |
| **Acción** | Apostar SOLO en Versus cuando hay valor vs Sharp |
| **Deporte** | NFL - Player props y actuaciones de equipo |
| **Momento** | Solo pre-partido (no live) |
| **Umbral** | Arb % >= -1% |

---

## 3. Bookies

### 3.1 Jerarquía de Sharpness en NFL

| Bookie | Sharpness Global | Sharpness NFL | Notas |
|--------|------------------|---------------|-------|
| **Circa Sports** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | La MÁS sharp en NFL. No disponible vía API. |
| **Pinnacle** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | Gold standard mundial. Menos volumen US pero muy fiable. |
| **FanDuel** | ⭐⭐⭐ | ⭐⭐⭐⭐ | Origen DFS, muy fuerte en NFL player props. |
| **DraftKings** | ⭐⭐⭐ | ⭐⭐⭐⭐ | Origen DFS, fuerte en NFL player props. |

### 3.2 Configuración del Sistema

| Rol | Bookie | Fuente de datos | Notas |
|-----|--------|-----------------|-------|
| **Sharp** | Pinnacle | RapidAPI (por decidir) | Referencia principal |
| **Sharp** | FanDuel | RapidAPI (por decidir) | Complementaria |
| **Sharp** | DraftKings | RapidAPI (por decidir) | Complementaria |
| **Soft (target)** | Versus | Scraping (pendiente API interna) | Objetivo de apuestas |

**Nota:** Circa Sports sería ideal como Sharp adicional por su especialización en NFL, pero no está disponible vía APIs públicas. Si en el futuro se consigue acceso, debería incorporarse con prioridad máxima.

---

## 4. Flujo de Datos: Versus como Driver

El sistema usa Versus como fuente primaria que marca qué mercados buscar:

```
┌─────────────────────────────────────────────────────────────────┐
│                      VERSUS (Driver)                             │
│              Polling continuo ~1-2s                              │
│                                                                  │
│  Extraer:                                                        │
│    - Partidos disponibles                                        │
│    - Mercados por partido                                        │
│    - Cuotas actuales                                             │
└───────────────────────────┬─────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────────┐
│              POR CADA MERCADO EN VERSUS                          │
│                                                                  │
│  Mercado: "Mahomes Passing Under 275.5 @ 2.08"                   │
│                                                                  │
│  Buscar contraria (Over 275.5) en paralelo:                      │
│                                                                  │
│     ┌─────────────┬─────────────┬─────────────┐                  │
│     ▼             ▼             ▼             │                  │
│  Pinnacle     FanDuel     DraftKings          │                  │
│  (RapidAPI)   (RapidAPI)  (RapidAPI)          │                  │
│     │             │             │             │                  │
│     └─────────────┴─────────────┘             │                  │
│                   │                           │                  │
│                   ▼                           │                  │
│         Seleccionar MEJOR cuota               │                  │
└───────────────────────────────────────────────┴─────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────────┐
│                        DETECTOR                                  │
│                                                                  │
│  Arb % = (1 - 1/mejor_sharp - 1/versus) × 100                    │
│                                                                  │
│  Si Arb % >= -1% → Candidato a alerta                            │
└─────────────────────────────────────────────────────────────────┘
```

**Ventajas de este flujo:**
- Solo consultamos Sharp para mercados que existen en Versus
- Menos requests API = menor coste + menor latencia
- Versus marca el ritmo del sistema

---

## 5. Lógica de Selección de Cuota Sharp

| Aspecto | Decisión |
|---------|----------|
| **Consulta** | Las 3 Sharp en paralelo |
| **Selección** | Mejor cuota (más alta) del lado contrario |
| **Criterio** | Si la mejor cuota da Arb >= -1% → Alertar |

**Caso especial:** Si solo 1 de 3 Sharp da valor, **se alerta igualmente**. Usamos siempre la mejor cuota disponible sin requerir consenso.

---

## 6. Polling Continuo

| Aspecto | Decisión |
|---------|----------|
| **Estrategia** | Polling constante 24/7 |
| **Intervalo Versus** | ~1-2 segundos |
| **Fuera de temporada** | El sistema sigue corriendo; simplemente no encontrará mercados |
| **Justificación** | Simplicidad > micro-optimización de recursos |

---

## 7. Deduplicación (Redis)

### 7.1 Reglas al enviar un pick

```
Enviado: "Mahomes Passing Over 275.5"

Se bloquean:
  ├─ Ese Over exacto (misma línea)
  └─ TODOS los Under de ese mercado

Se permiten:
  └─ Otros Over con valor (líneas diferentes)
```

### 7.2 Ejemplo práctico

| Pick entrante | Estado previo | Resultado |
|---------------|---------------|-----------|
| Over 275.5 | Nada | ✅ Enviar 🎯 |
| Over 275.5 | Over 275.5 enviado | ❌ Bloqueado |
| Over 280.0 | Over 275.5 enviado | ✅ Enviar ↔️ |
| Under 275.5 | Over 275.5 enviado | ❌ Bloqueado |
| Under 290.0 | Over 275.5 enviado | ❌ Bloqueado |

### 7.3 TTL de bloqueos

**Expiran al inicio del partido** (solo apostamos pre-match)

---

## 8. Indicador de Correlación ↔️

### 8.1 Propósito

Identificar picks del mismo mercado/dirección pero diferente línea para gestionar stake en apuestas correlacionadas.

### 8.2 Lógica

```
1º pick: "Mahomes Passing Over 275.5"  → 🎯 (nuevo)
2º pick: "Mahomes Passing Over 280.0"  → ↔️ (correlacionado)
3º pick: "Mahomes Passing Over 270.0"  → ↔️ (correlacionado)
4º pick: "Kelce Receiving Over 65.5"   → 🎯 (nuevo mercado)
```

### 8.3 Formato de mensaje Telegram

**Pick nuevo (sin correlación):**
```
🎯 Mahomes Passing Over 275.5 @ 2.05
   Arb: +1.2%
   Sharp: Pinnacle Over @ 1.95
```

**Pick correlacionado:**
```
↔️ Mahomes Passing Over 280.0 @ 2.10
   Arb: +0.8%
   Sharp: FanDuel Over @ 1.92
   ↳ Relacionado: Over 275.5 (hace 4min)
```

### 8.4 Implementación Redis

```
Al enviar "Mahomes Passing Over 275.5":

Keys creadas:
  ├─ "block:mahomes:passing:275.5:over"   ← bloqueo exacto
  ├─ "block:mahomes:passing:under"        ← bloqueo dirección contraria
  └─ "corr:mahomes:passing:over"          ← marca correlación + timestamp + línea

Al evaluar "Mahomes Passing Over 280.0":
  → ¿Bloqueado? No
  → ¿Existe "corr:mahomes:passing:over"? Sí → añadir ↔️ + referencia
```

---

## 9. Requisitos de Latencia

| Aspecto | Definición |
|---------|------------|
| **Objetivo** | Mínima posible |
| **Limitante real** | Polling Versus (scraping) |
| **Arquitectura** | Async con consultas paralelas a Sharp |

---

## 10. Salida

| Aspecto | Definición |
|---------|------------|
| **Canal** | Telegram |
| **Modo** | Async fire-and-forget |
| **Contenido** | Pick, cuota, Arb%, Sharp de referencia, correlación si aplica |

---

## 11. Stack Tecnológico (Propuesto)

| Componente | Tecnología |
|------------|------------|
| Core | Python 3.12 + asyncio |
| HTTP async | httpx / aiohttp |
| Scraping Versus | API interna (ideal) o Playwright (fallback) |
| Estado odds | Dict en memoria |
| Deduplicación + Correlación | Redis con TTL dinámico |
| Telegram | python-telegram-bot async |
| Deploy | Docker |

**Arquitectura:** Monolito async bien estructurado

---

## 12. Diagrama de Flujo Completo

```
┌─────────────────────────────────────────────────────────────────┐
│                    VERSUS (Driver)                               │
│                  Polling continuo ~1-2s                          │
│                                                                  │
│  Extrae: partidos, mercados, cuotas                              │
└───────────────────────────┬─────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────────┐
│              POR CADA MERCADO VERSUS                             │
│                                                                  │
│  Ejemplo: "Mahomes Passing Under 275.5 @ 2.08"                   │
│                                                                  │
│  Buscar CONTRARIA en Sharp (paralelo):                           │
│     ┌───────────┬───────────┬───────────┐                        │
│     ▼           ▼           ▼           │                        │
│  Pinnacle   FanDuel   DraftKings        │                        │
│  Over@1.87  Over@1.90 Over@1.85         │                        │
│     │           │           │           │                        │
│     └───────────┴───────────┘           │                        │
│               │                         │                        │
│               ▼                         │                        │
│     Mejor cuota: 1.90 (FanDuel)         │                        │
└─────────────────────────────────────────┴───────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────────┐
│                        DETECTOR                                  │
│                                                                  │
│  Arb % = (1 - 1/1.90 - 1/2.08) × 100 = -0.71%                    │
│                                                                  │
│  -0.71% >= -1% → ✅ Candidato                                    │
└─────────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────────┐
│                  DEDUPLICACIÓN (Redis)                           │
│                                                                  │
│  ¿"block:mahomes:passing:275.5:under" existe?                    │
│     → Sí: Descartar                                              │
│     → No: Continuar                                              │
│                                                                  │
│  ¿"block:mahomes:passing:over" existe?                           │
│     → Sí: Descartar (rebote)                                     │
│     → No: Continuar                                              │
│                                                                  │
│  Crear keys:                                                     │
│    SET "block:mahomes:passing:275.5:under" (TTL=inicio partido)  │
│    SET "block:mahomes:passing:over" (TTL=inicio partido)         │
│                                                                  │
│  ¿"corr:mahomes:passing:under" existe?                           │
│     → Sí: Marcar ↔️ + obtener pick previo                        │
│     → No: Crear key, marcar 🎯                                   │
└─────────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────────┐
│                        TELEGRAM                                  │
│                                                                  │
│  🎯 Mahomes Passing Under 275.5 @ 2.08                           │
│     Arb: -0.71%                                                  │
│     Sharp: FanDuel Over @ 1.90                                   │
│                                                                  │
│  ────────────── o si correlacionado ──────────────               │
│                                                                  │
│  ↔️ Mahomes Passing Under 280.0 @ 2.15                           │
│     Arb: +0.5%                                                   │
│     Sharp: Pinnacle Over @ 1.88                                  │
│     ↳ Relacionado: Under 275.5 (hace 3min)                       │
└─────────────────────────────────────────────────────────────────┘
```

---

## 13. Pendientes por Resolver

| # | Tema | Estado | Prioridad |
|---|------|--------|-----------|
| 1 | Proveedor RapidAPI para Sharp | ⏳ Por decidir | Alta |
| 2 | API interna de Versus (DevTools) | ⏳ Pendiente investigar | Alta |
| 3 | ¿Versus tiene WAF? | ⏳ Se determinará con #2 | Alta |
| 4 | Matching de mercados (normalización) | ⏳ Por diseñar | Media |
| 5 | Acceso a Circa Sports (futuro) | 💤 Deseable si disponible | Baja |

---

## 14. Próximos Pasos

1. **Investigar API interna Versus** → Revisar DevTools (Network > Fetch/XHR)
2. **Seleccionar proveedor RapidAPI** → Comparar opciones disponibles
3. **Diseñar normalización de mercados** → Matching Over↔Under entre bookies
