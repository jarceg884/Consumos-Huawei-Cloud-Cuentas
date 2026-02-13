# ☁️ Huawei Cloud Billing Dashboard

Esta aplicación web, desarrollada con **Flask**, permite visualizar el resumen de facturación mensual de una cuenta de **Huawei Cloud**. El sistema extrae los datos mediante el SDK oficial y presenta los costos de servicios ordenados de mayor a menor.

## 📋 Requisitos Previos

Para ejecutar este proyecto necesitas:
* **Python 3.8+**
* Una cuenta de **Huawei Cloud** con credenciales de API (AK/SK).
* El archivo `app.py` y una carpeta `templates/` con tu `index.html`.

---

## 🛠️ Instalación y Configuración

Sigue estos pasos en tu terminal para preparar el entorno:

### 1. Preparar el entorno virtual, instala las liberías necesarias

pip install Flask python-dotenv huaweicloudsdkcore huaweicloudsdkbssintl

### 2. Configurar credenciales (.env)
Crea un archivo llamado .env en la raíz del proyecto y agrega tus llaves de acceso:

### 3. Fragmento de código
CLOUD_SDK_AK=TU_ACCESS_KEY_AQUI
CLOUD_SDK_SK=TU_SECRET_KEY_AQUI

### 🚀 Ejecución del Proyecto
Una vez configurado todo, inicia el servidor con:

python app.py

Cuando el servidor esté corriendo, abre tu navegador en:
http://127.0.0.1:5000
