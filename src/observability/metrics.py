"""
Métricas de rendimiento del sistema.

Métricas a trackear:
| Métrica                   | Descripción                           |
|---------------------------|---------------------------------------|
| scrape_duration_ms        | Tiempo de scraping Versus             |
| api_requests_total        | Requests a RapidAPI (total)           |
| api_requests_remaining    | Budget restante                       |
| alerts_detected           | Alertas detectadas                    |
| alerts_sent               | Alertas enviadas (post-dedup)         |
| latency_e2e_ms            | Tiempo total scrape → alert           |
| db_query_duration_ms      | Tiempo de queries a BD                |
| redis_operation_duration_ms | Tiempo de operaciones Redis         |

Funciones:
- record_scrape_duration(ms)
- record_api_request()
- record_alert_detected()
- record_alert_sent()
- record_e2e_latency(ms)
- get_metrics() -> dict

Consideraciones:
- Exponer métricas para dashboarding
- Alertar si latencia E2E supera umbral
- Histograma de tiempos para análisis

TODO: Implementar en Fase 7.1
"""
