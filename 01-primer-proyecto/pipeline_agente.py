import time
import duckdb
import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODELO = "qwen2.5:3b"

def analizar_con_duckdb() -> str:
    inicio = time.perf_counter()
    print("1️⃣ Ejecutando consulta analítica sobre 1,000,000 de filas con DuckDB...")

    resumen_pais = duckdb.sql("""
        SELECT
            pais,
            COUNT(*) AS total_operaciones,
            ROUND(SUM(CASE WHEN estado = 'Completado' THEN monto_usd ELSE 0 END), 2) AS ingresos_netos_usd,
            ROUND(AVG(CASE WHEN estado = 'Completado' THEN monto_usd ELSE NULL END), 2) AS ticket_promedio_usd,
            ROUND(100.0 * SUM(CASE WHEN estado = 'Reembolsado' THEN 1 ELSE 0 END) / COUNT(*), 2) AS tasa_reembolso_pct
        FROM 'ventas_1m.parquet'
        GROUP BY pais
        ORDER BY ingresos_netos_usd DESC
    """).df().to_string(index=False)

    resumen_categoria = duckdb.sql("""
        SELECT
            categoria,
            COUNT(*) AS operaciones,
            ROUND(SUM(CASE WHEN estado = 'Completado' THEN monto_usd ELSE 0 END), 2) AS ingresos_netos_usd
        FROM 'ventas_1m.parquet'
        GROUP BY categoria
        ORDER BY ingresos_netos_usd DESC
    """).df().to_string(index=False)

    duracion = time.perf_counter() - inicio
    print(f"   -> Consulta completada en {duracion:.3f} segundos.\n")

    reporte_sql = (
        "=== RESUMEN POR PAÍS ===\n"
        f"{resumen_pais}\n\n"
        "=== RESUMEN POR CATEGORÍA ===\n"
        f"{resumen_categoria}"
    )
    print(reporte_sql)
    return reporte_sql

def generar_diagnostico_ia(datos_resumidos: str):
    print(f"\n2️⃣ Enviando métricas agregadas al agente local ({MODELO})...")

    prompt = (
        "Actúa como un Arquitecto Senior de Datos y Estrategia Comercial. "
        "Analiza las siguientes métricas obtenidas de 1 millón de transacciones y redacta "
        "un diagnóstico ejecutivo breve en español (máximo 4 puntos clave) destacando "
        "oportunidades de crecimiento y alertas operativas:\n\n"
        f"{datos_resumidos}"
    )

    payload = {
        "model": MODELO,
        "prompt": prompt,
        "stream": False
    }

    try:
        resp = requests.post(OLLAMA_URL, json=payload, timeout=60)
        resp.raise_for_status()
        analisis = resp.json().get("response", "").strip()
        print("\n🧠 DIAGNÓSTICO DEL AGENTE LOCAL:\n")
        print(analisis)
    except Exception as e:
        print(f"\n❌ Error al conectar con Ollama en {OLLAMA_URL}: {e}")
        print("Asegúrate de tener el contenedor activo (docker compose up -d) y el modelo descargado.")

if __name__ == "__main__":
    metricas = analizar_con_duckdb()
    generar_diagnostico_ia(metricas)
