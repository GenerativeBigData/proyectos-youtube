import time
import duckdb

def main():
    inicio = time.perf_counter()
    print("🚀 Generando 1,000,000 de registros en formato Apache Parquet con DuckDB...")

    query = """
    COPY (
        SELECT
            i AS id_transaccion,
            DATE '2025-01-01' + CAST((i % 365) AS INTEGER) AS fecha,
            CASE (i % 5)
                WHEN 0 THEN 'Argentina'
                WHEN 1 THEN 'México'
                WHEN 2 THEN 'Colombia'
                WHEN 3 THEN 'España'
                ELSE 'Chile'
            END AS pais,
            CASE (i % 4)
                WHEN 0 THEN 'Cloud & Infraestructura'
                WHEN 1 THEN 'Licencias Open Source Enterprise'
                WHEN 2 THEN 'Consultoría Data Engineering'
                ELSE 'Formación IA Generativa'
            END AS categoria,
            ROUND(15.0 + ((i * 37) % 485) + ((i % 99) / 100.0), 2) AS monto_usd,
            CASE WHEN (i % 17) = 0 THEN 'Reembolsado' ELSE 'Completado' END AS estado
        FROM range(1, 1000001) AS t(i)
    ) TO 'ventas_1m.parquet' (FORMAT PARQUET, COMPRESSION ZSTD);
    """

    duckdb.sql(query)
    duracion = time.perf_counter() - inicio
    print(f"✅ Archivo 'ventas_1m.parquet' creado con éxito en {duracion:.2f} segundos.")

if __name__ == "__main__":
    main()
