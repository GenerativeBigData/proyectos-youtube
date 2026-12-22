# 📊 Episodio 01: Pipeline Big Data (1 Millón de Filas) + Analista IA Local

En este primer proyecto práctico de **[Generative Big Data | Multi-Agent AI](https://www.youtube.com/@GenerativeBigData)** construimos un flujo de trabajo completo que combina **ingeniería de datos de alto rendimiento** con **inteligencia artificial generativa local**, utilizando el entorno preparado en `00-entorno-base`.

---

## 🎯 ¿Qué resuelve esta arquitectura?

Un error habitual al integrar IA con datos masivos es intentar enviar miles o millones de registros crudos directamente a un modelo de lenguaje (LLM), lo que satura la memoria y genera respuestas imprecisas.

Aquí aplicamos el patrón profesional **SQL Pushdown + LLM Synthesis**:
1. **Generación Columnar (`generar_datos.py`):** Crea un dataset sintético de **1,000,000 de transacciones comerciales** en formato **Apache Parquet** comprimido.
2. **Motor Analítico In-Process (`DuckDB`):** Consulta y agrega ese millón de registros directamente desde disco en milisegundos, consumiendo mínima memoria RAM.
3. **Agente Analista Local (`Ollama + qwen2.5:3b`):** Recibe únicamente el resumen estadístico estructurado y redacta un diagnóstico ejecutivo automático en español, **100 % offline y sin costo**.

---

## 📂 Estructura de Archivos

* `README.md` — Guía técnica y arquitectura del episodio.
* `generar_datos.py` — Script para generar el archivo `ventas_1m.parquet` con 1 millón de registros.
* `pipeline_agente.py` — Pipeline que ejecuta consultas SQL con DuckDB y envía los hallazgos a Ollama local.

---

## 🚀 Cómo ejecutar este proyecto paso a paso

Asegúrate de haber completado la configuración de [`00-entorno-base`](../00-entorno-base) (entorno virtual `.venv` activo y contenedor `ollama` corriendo).

### 1. Generar el dataset de 1 millón de transacciones
```bash
python generar_datos.py
```
*(Esto creará el archivo `ventas_1m.parquet` en pocos segundos).*

### 2. Ejecutar el pipeline analítico conectado a la IA local
```bash
python pipeline_agente.py
```

---

📺 **Canal de YouTube:** [youtube.com/@GenerativeBigData](https://www.youtube.com/@GenerativeBigData)
