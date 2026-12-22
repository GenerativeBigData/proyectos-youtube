# ⚙️ Episodio 00: Entorno Base Soberano (100% Open Source y Gratuito)

Esta guía contiene los **comandos esenciales y archivos de configuración** para preparar tu estación de trabajo local antes de iniciar los proyectos prácticos de **Big Data, IA Generativa y Sistemas Multiagente**.

* **Costo:** $0 (sin tarjetas de crédito ni APIs de pago).
* **Arquitectura:** Reproducible, aislada en contenedores y ejecutable en hardware estándar.

---

## 1️⃣ Paso 1: Habilitar Linux en Windows (WSL 2 + Ubuntu)

Abre **PowerShell como Administrador** en Windows y ejecuta:

```powershell
wsl --install -d Ubuntu
```

*(Reinicia tu equipo si Windows lo solicita y crea tu usuario y contraseña de Linux al abrir Ubuntu por primera vez).*

---

## 2️⃣ Paso 2: Preparar el Entorno Python y Motores Analíticos

Dentro de tu terminal de **Ubuntu**, actualiza el sistema y crea un entorno virtual aislado para el canal:

```bash
sudo apt update && sudo apt upgrade -y
sudo apt install -y python3-pip python3-venv git curl
```

Clona este repositorio y entra a la carpeta base:

```bash
git clone https://github.com/GenerativeBigData/proyectos-youtube.git
cd proyectos-youtube/00-entorno-base
```

Crea y activa tu entorno virtual e instala las dependencias analíticas (**DuckDB, Polars, Pandas y Jupyter**):

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

---

## 3️⃣ Paso 3: Levantar tu Motor de IA Local (Ollama + Open WebUI)

Asegúrate de tener **Docker Desktop** (con integración WSL 2 activada) o **Docker Engine** corriendo, y ejecuta:

```bash
docker compose up -d
```

Descarga un modelo ligero y rápido para pruebas locales (ideal para equipos sin GPU dedicada):

```bash
docker exec -it ollama ollama pull qwen2.5:3b
```

* **Interfaz visual web (tipo ChatGPT local):** Abre `http://localhost:3000` en tu navegador.
* **API local de Ollama:** Activa en `http://localhost:11434`.

---

## 4️⃣ Paso 4: Verificación Integral del Entorno

Con tu entorno virtual activado (`.venv`), ejecuta el script de diagnóstico:

```bash
python test_entorno.py
```

Si ves el mensaje **`✅ ENTORNO VERIFICADO AL 100%`**, tu máquina está lista para el **Episodio 01**.
