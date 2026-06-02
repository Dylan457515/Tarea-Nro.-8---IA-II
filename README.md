# Lab IA II — Algoritmos Genéticos

Este proyecto es un simulador interactivo de Algoritmos Genéticos desarrollado en Django. Permite explorar visualmente conceptos como Selección (Ruleta y Torneo), Crossover, Mutación y problemas de optimización real como la Mochila.

## 🚀 Guía de Instalación en una nueva PC

Sigue estos pasos para poner el proyecto en marcha:

### 1. Requisitos Previos
- Tener instalado **Python 3.11** o superior.
- Recomendado: Git (para clonar o mover el código).

### 2. Configuración del Entorno Virtual
Abre una terminal en la carpeta raíz del proyecto y ejecuta:

```bash
# Crear el entorno virtual
python -m venv venv

# Activar el entorno virtual
# En Windows (PowerShell):
.\venv\Scripts\Activate.ps1
# En Windows (CMD):
.\venv\Scripts\activate.bat
# En Linux/Mac:
source venv/bin/activate
```

### 3. Instalar Dependencias
Con el entorno virtual activo, instala las librerías necesarias:

```bash
pip install -r requirements.txt
```

### 4. Preparar la Base de Datos
El proyecto ya incluye un archivo `db.sqlite3`. Si deseas resetearlo o asegurarte de que todo está al día:

```bash
python manage.py migrate
```

### 5. Iniciar el Servidor
Lanza el simulador:

```bash
python manage.py runserver
```

El proyecto estará disponible en: **http://127.0.0.1:8000/**

---

## 🛠️ Estructura del Proyecto

- `ga_project/`: Configuración global de Django (Settings, URLs).
- `ga_labs/`: Aplicación principal.
    - `algorithms/`: Lógica de IA en Python puro para los Labs 1-5.
    - `templates/ga_labs/`: Diseño visual (HTML/Tailwind/Chart.js).
    - `views.py`: Enlaces entre el front-end y los algoritmos.

## 💡 Tips de Uso
- **Modo Oscuro**: Actívalo desde el botón superior derecho.
- **Lab 5 Secreto**: Haz **doble clic** en la pestaña "05 · x² / Real" para desbloquear el Problema de la Mochila.
- **Compacto**: Diseñado para verse sin necesidad de scroll en pantallas estándar.
