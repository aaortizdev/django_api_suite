# Django API Suite

Una suite completa de APIs REST y aplicaciones construida con **Django** y **Django REST Framework**, con integración a **Firebase** para manejo de datos en tiempo real.

## 📋 Descripción

Este proyecto es un servidor de datos Django que proporciona múltiples APIs REST y una página de inicio. Está diseñado para servir como un ejemplo completo de cómo estructurar una aplicación Django con múltiples apps especializadas, integración con Firebase y APIs REST.

## 🏗️ Estructura del Proyecto

```
django_api_suite/
├── backend_data_server/          # Configuración principal del proyecto Django
│   ├── __init__.py
│   ├── settings.py               # Configuración de Django
│   ├── urls.py                   # URLs principales
│   ├── wsgi.py                   # Configuración WSGI
│   └── asgi.py                   # Configuración ASGI
├── homepage/                     # Aplicación de página de inicio
│   ├── views.py                  # Vistas para la página principal
│   ├── urls.py                   # URLs de la app
│   ├── models.py
│   ├── admin.py
│   ├── apps.py
│   ├── tests.py
│   └── migrations/
├── demo_rest_api/                # API REST de demostración
│   ├── views.py                  # Vistas con CRUD en memoria
│   ├── urls.py
│   ├── models.py
│   ├── admin.py
│   ├── apps.py
│   ├── tests.py
│   └── migrations/
├── landing_api/                  # API que interactúa con Firebase
│   ├── views.py                  # Vistas conectadas a Firebase
│   ├── urls.py
│   ├── models.py
│   ├── admin.py
│   ├── apps.py
│   ├── tests.py
│   └── migrations/
├── static/                       # Archivos estáticos (imágenes, CSS, JS)
│   └── img/
├── templates/                    # Plantillas HTML
│   └── homepage/
│       └── index.html
├── manage.py                     # Script de gestión de Django
├── requirements.txt              # Dependencias del proyecto
└── README.md                     # Este archivo
```

## 🚀 Características Principales

### 1. **Homepage** (`/homepage/`)
- Aplicación web que sirve una página de inicio HTML
- Ruta: `/homepage/`
- Renderiza la plantilla `homepage/index.html`

### 2. **Demo REST API** (`/demo_rest_api/`)
- API REST de demostración con operaciones CRUD en memoria
- Ruta base: `/demo/rest/api/`
- Implementa operaciones de demostración sin persistencia en BD
- Usa simulación de datos en memoria con UUIDs

### 3. **Landing API** (`/landing_api/`)
- API REST que interactúa con **Firebase Realtime Database**
- Ruta base: `/landing/api/`
- Gestiona contactos y datos en tiempo real
- Requiere credenciales de Firebase

## 🔧 Tecnologías Utilizadas

- **Django 6.1** - Framework web
- **Django REST Framework** - Para APIs REST
- **Firebase Admin SDK** - Para integración con Firebase
- **Python 3.x** - Lenguaje de programación
- **SQLite** - Base de datos por defecto

## 📦 Dependencias Principales

```
django==6.1
djangorestframework==4.14.2
firebase-admin==6.1
asgiref==3.x
```

(Ver `requirements.txt` para la lista completa de dependencias)

## ⚙️ Configuración

### Requisitos Previos
- Python 3.8+
- pip

### Instalación

1. **Clonar el repositorio**
```bash
git clone <url-del-repositorio>
cd django_api_suite
```

2. **Crear un entorno virtual**
```bash
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate
```

3. **Instalar dependencias**
```bash
pip install -r requirements.txt
```

4. **Configurar Firebase** (si se usa landing_api)
   - Descargar la clave de Firebase desde Firebase Console
   - Guardar en `secrets/landing-key.json`
   - Actualizar la URL de la base de datos en `settings.py`

5. **Ejecutar migraciones**
```bash
python manage.py migrate
```

6. **Crear superusuario** (para acceso admin)
```bash
python manage.py createsuperuser
```

## 🏃 Ejecución

### Servidor de desarrollo
```bash
python manage.py runserver
```

El servidor estará disponible en `http://localhost:8000/`

### URLs disponibles

| Ruta | Descripción |
|------|-------------|
| `/admin/` | Panel de administración de Django |
| `/homepage/` | Página de inicio |
| `/demo/rest/api/` | API REST de demostración |
| `/landing/api/` | API de landing con Firebase |

