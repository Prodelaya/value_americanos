# Límites de API y Flujo de Polling

> **Proyecto:** Value Betting NFL - Pre-partido  
> **Última actualización:** 30 Enero 2026

---

## Principio Fundamental

> **Versus es el DRIVER y el FILTRO del sistema.**  
> Solo consultamos la API de sharps para los partidos que Versus tenga disponibles.  
> Versus NO muestra todos los partidos, solo algunos.

Esto significa:
- Si hay 16 partidos NFL el domingo, pero Versus solo tiene 4, solo hacemos requests para esos 4
- El consumo real de API depende de cuántos partidos publique Versus, no del total de la liga

---

## Fuentes de Valor

El sistema detecta valor en **dos escenarios**:

| Escenario                    | Descripción                                                 |
| ---------------------------- | ----------------------------------------------------------- |
| **1. Versus abre con valor** | Versus publica cuota que YA tiene margen vs sharps actuales |
| **2. Sharp se mueve**        | Sharp ajusta cuota y Versus NO reacciona a tiempo           |

---

## Límites de API RapidAPI

### Plan Provisional: Ultra ($49/mes)

| Límite       | Valor      | Implicación           |
| ------------ | ---------- | --------------------- |
| **Mensual**  | 50,000 req | ~1,666/día            |
| **Por hora** | 7,200 req  | ~2/seg (no es límite) |

**Uso recomendado:**
- Verificar funcionamiento del sistema
- Pocas semanas de prueba
- Budget ajustado: ~5-6 min entre consultas en domingos con 16 partidos

### Plan Definitivo: Mega ($199/mes)

| Límite       | Valor       | Implicación |
| ------------ | ----------- | ----------- |
| **Mensual**  | 300,000 req | ~10,000/día |
| **Por hora** | 10,000 req  | ~2.7/seg    |

**Uso en producción:**
- Polling cada 30-60 seg por partido
- Suficiente para capturar movimientos en tiempo real

---

## Flujo de Polling

### VERSUS (sin límite - scraping)

```
┌─────────────────────────────────────────────────────────────┐
│  VERSUS - Polling continuo cada 1-2 segundos                │
├─────────────────────────────────────────────────────────────┤
│  • Sin límite de requests (scraping/API interna)            │
│  • Extrae: partidos, mercados, cuotas                       │
│  • Es el DRIVER del sistema                                 │
│  • Define QUÉ mercados buscar en sharps                     │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
            ┌─────────────────────────────────┐
            │ ¿Hay partido pre-match activo?  │
            └─────────────────────────────────┘
                    │               │
                   NO              SÍ
                    │               │
                    ▼               ▼
            [Seguir loop]    [Consultar Sharps]
```

### SHARPS API (limitado - RapidAPI)

```
┌─────────────────────────────────────────────────────────────┐
│  SHARPS API - RapidAPI (LIMITADO)                           │
├─────────────────────────────────────────────────────────────┤
│  • Plan Ultra: 50K/mes | Plan Mega: 300K/mes                │
│  • Una request = todos los bookmakers:                      │
│    GET /odds?fixtureId=X&bookmakers=circasports,pinnacle,fanduel │
│  • Polling según prioridad (tiempo a kickoff)               │
└─────────────────────────────────────────────────────────────┘
```

---

## Estrategia de Polling

> [!IMPORTANT]
> El valor puede aparecer **en cualquier momento**, no solo cerca del kickoff.  
> Si una sharp se mueve 3 días antes y Versus no reacciona, ESE es el momento de apostar.

### Polling Constante según Budget

| Plan      | Budget diario | Partidos Versus (est.) | Intervalo por partido |
| --------- | ------------- | ---------------------- | --------------------- |
| **Ultra** | ~1,666/día    | 4-6                    | Cada **1-2 min**      |
| **Mega**  | ~10,000/día   | 4-6                    | Cada **15-30 seg**    |

**Cálculo Ultra (50K/mes):**
- 50K ÷ 30 días = 1,666 req/día
- Si polling 12 horas = 138 req/hora
- Con 4 partidos = 34 req/hora/partido = **cada 1.7 min**

**Cálculo Mega (300K/mes):**
- 300K ÷ 30 días = 10,000 req/día
- Si polling 12 horas = 833 req/hora
- Con 4 partidos = 208 req/hora/partido = **cada 17 seg**

---

## Flujo Completo

```
VERSUS (cada 1-2 seg)
    │
    ▼
Nuevo mercado o cambio de cuota en Versus
    │
    ▼
¿Tenemos fixtureId? ──No──→ GET /fixtures → Cachear
    │
   Sí
    ▼
GET /odds (circasports,pinnacle,fanduel)
    │
    ▼
Calcular Arb% (comparando LADOS CONTRARIOS):
    Sharp (lado A) vs Versus (lado B = contrario de A)
    Ej: Sharp Under @2.05 vs Versus Over @1.99
    Arb% = (1 - 1/2.05 - 1/1.99) × 100 = +0.97%
    │
    ▼
¿Arb% >= -1%? ──Sí──→ Deduplicación Redis → 📢 Telegram
```

---

## Resumen de Requests

| Endpoint      | Frecuencia            | Notas                         |
| ------------- | --------------------- | ----------------------------- |
| `/bookmakers` | 1x/día                | Validar sharps disponibles    |
| `/fixtures`   | Por partido nuevo     | Cachear fixtureId             |
| `/odds`       | **Grueso del budget** | Todos los sharps en 1 request |

---

## Rate Limiter

```python
class BudgetTracker:
    def __init__(self, monthly_limit: int, hourly_limit: int):
        self.monthly_limit = monthly_limit
        self.hourly_limit = hourly_limit
        self.monthly_count = 0
        self.hourly_count = 0
    
    def can_request(self) -> bool:
        return (self.monthly_count < self.monthly_limit and 
                self.hourly_count < self.hourly_limit)
    
    def track(self):
        self.monthly_count += 1
        self.hourly_count += 1  # Reset cada hora
```
