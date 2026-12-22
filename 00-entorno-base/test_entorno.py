import duckdb
import requests

print("1. Probando motor analítico DuckDB...")
resultado = duckdb.sql("SELECT 'DuckDB operativo' AS estado, 42 * 2 AS calculo").fetchone()
print(f"   -> {resultado[0]} | Resultado prueba: {resultado[1]}")

print("\n2. Probando conexión con Ollama local (puerto 11434)...")
try:
    resp = requests.get("http://localhost:11434/api/tags", timeout=5)
    if resp.status_code == 200:
        modelos = [m["name"] for m in resp.json().get("models", [])]
        print(f"   -> Ollama activo. Modelos instalados: {modelos}")
        print("\n✅ ENTORNO VERIFICADO AL 100%")
    else:
        print(f"   -> Ollama respondió con código {resp.status_code}")
except Exception as e:
    print(f"   -> No se pudo conectar a Ollama. Verifica Docker: {e}")
