# AI Course Builder

## Descripción

AI Course Builder es una aplicación web que permite generar automáticamente el contenido base de un curso utilizando inteligencia artificial.

El sistema genera la estructura del curso, el contenido de cada sección, imágenes ilustrativas y audios narrados. Posteriormente el usuario puede visualizar el resultado desde la aplicación y realizar el intento de publicación hacia Moodle.

---

# Tecnologías utilizadas

- Python
- Django
- Django REST Framework
- React
- Vite
- Docker
- MariaDB
- Moodle
- Groq API
- Pollinations AI
- OpenAI Text-to-Speech

---

# Cómo ejecutar la aplicación

## 1. Clonar el repositorio

```bash
git clone https://github.com/JDiegocampos/ai-course-builder.git
cd ai-course-builder
```

---

## 2. Configurar el backend

Ingresar al directorio del backend.

```bash
cd backend
```

Crear un entorno virtual.

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

Instalar las dependencias.

```bash
pip install -r requirements.txt
```

Crear un archivo `.env` utilizando como referencia el siguiente contenido:

```env
SECRET_KEY=...

DEBUG=True

MOODLE_URL=http://moodle
MOODLE_TOKEN=TOKEN_GENERADO_EN_MOODLE
MOODLE_CATEGORY_ID=1

GROQ_API_KEY=TU_GROQ_API_KEY

OPENAI_API_KEY=TU_OPENAI_API_KEY

OPENAI_TTS_MODEL=gpt-4o-mini-tts
OPENAI_TTS_VOICE=alloy
```

---

## 3. Levantar los servicios con Docker

Desde la raíz del proyecto ejecutar:

```bash
docker compose up --build
```

Este comando iniciará los siguientes servicios:

- Backend (Django)
- Frontend (React)
- Moodle
- MariaDB

---

## 4. Ejecutar las migraciones

Una vez los contenedores estén ejecutándose:

```bash
docker exec -it backend python manage.py migrate
```

---

## 5. Crear un superusuario (opcional)

Si se desea acceder al panel administrativo de Django:

```bash
docker exec -it backend python manage.py createsuperuser
```

---

## 6. Finalizar la instalación de Moodle

Abrir en el navegador:

```
http://localhost:8080
```

Completar el asistente de instalación de Moodle.

Una vez finalizada la instalación, seguir los pasos descritos en la sección **Configuración del token de Moodle** para habilitar los Web Services y generar el token de acceso.

---

## 7. Acceder a la aplicación

Una vez todos los servicios estén levantados, estarán disponibles en:

| Servicio | URL |
|----------|-----|
| Frontend | http://localhost:5173 |
| Backend | http://localhost:8000 |
| Moodle | http://localhost:8080 |

---

## 8. Flujo de uso

Desde la interfaz web es posible:

1. Crear un nuevo curso indicando el tema y la cantidad de secciones.
2. Generar automáticamente el contenido mediante IA.
3. Visualizar la estructura del curso.
4. Consultar el contenido generado de cada sección.
5. Visualizar las imágenes generadas mediante Pollinations AI.
6. Reproducir los audios generados mediante OpenAI Text-to-Speech.
7. Intentar publicar el curso en Moodle utilizando la integración implementada mediante Web Services.

---

# Cómo levantar Moodle local

El proyecto utiliza Docker Compose para ejecutar todos los servicios.

Construir e iniciar los contenedores:

```bash
docker compose up --build
```

Servicios disponibles:

| Servicio | URL |
|----------|-----|
| Frontend | http://localhost:5173 |
| Backend | http://localhost:8000 |
| Moodle | http://localhost:8080 |

La primera vez es necesario completar el asistente de instalación de Moodle desde el navegador.

---

# Configuración del token de Moodle

Una vez finalizada la instalación de Moodle, es necesario habilitar los Web Services y generar un token que será utilizado por el backend para consumir la API de Moodle.

## 1. Habilitar los Web Services

Ingresar como administrador y navegar a:

```
Administración del sitio
→ Características avanzadas
```

Activar la opción:

- **Habilitar servicios web**

Guardar los cambios.

---

## 2. Habilitar el protocolo REST

Ir a:

```
Administración del sitio
→ Servidor
→ Servicios web
→ Gestionar protocolos
```

Verificar que el protocolo **REST** esté habilitado.

---

## 3. Crear un servicio externo

Ir a:

```
Administración del sitio
→ Servidor
→ Servicios web
→ Servicios externos
```

Seleccionar **Agregar** y crear un servicio con una configuración similar a la siguiente:

| Campo | Valor |
|--------|-------|
| Nombre | AI Course Builder |
| Habilitado | Sí |
| Usuarios autorizados | Sí |

Guardar los cambios.

---

## 4. Agregar funciones al servicio

Dentro del servicio creado seleccionar **Funciones** y agregar las funciones necesarias.

Para esta implementación se utilizó:

- `core_course_create_courses`

---

## 5. Autorizar un usuario

Dentro del mismo servicio seleccionar **Usuarios autorizados**.

Agregar el usuario administrador que realizará las llamadas desde el backend.

---

## 6. Crear el token

Ir a:

```
Administración del sitio
→ Servidor
→ Servicios web
→ Gestionar tokens
```

Seleccionar **Crear token**.

Configurar:

- **Usuario:** Administrador
- **Servicio:** AI Course Builder

Guardar el registro y copiar el token generado.

---

## 7. Configurar el backend

Crear o modificar el archivo `.env` del backend con los siguientes valores:

```env
MOODLE_URL=http://moodle
MOODLE_TOKEN=TOKEN_GENERADO_EN_MOODLE
MOODLE_CATEGORY_ID=1
```

Donde:

- `MOODLE_URL` corresponde al nombre del servicio de Moodle dentro de Docker Compose.
- `MOODLE_TOKEN` es el token generado en Moodle.
- `MOODLE_CATEGORY_ID` corresponde a la categoría donde se crearán los cursos (por defecto, la categoría **Miscellaneous** tiene el identificador `1`).

---

# Configuración de las APIs

El proyecto requiere configurar las credenciales de los servicios de inteligencia artificial en el archivo `.env` del backend.

```env
GROQ_API_KEY=TU_GROQ_API_KEY
OPENAI_API_KEY=TU_OPENAI_API_KEY
```

Las credenciales pueden obtenerse desde:

- **Groq:** https://console.groq.com/keys
- **OpenAI:** https://platform.openai.com/api-keys

Para la generación de imágenes se utiliza **Pollinations AI**, el cual no requiere autenticación mediante API Key.

---

# Cómo ejecutar la aplicación

Una vez levantados los contenedores:

Frontend

```
http://localhost:5173
```

Backend

```
http://localhost:8000
```

Moodle

```
http://localhost:8080
```

Desde el frontend es posible:

- generar un curso;
- visualizar el contenido generado;
- consultar las secciones del curso;
- intentar publicar el curso en Moodle.

---

# Decisiones de diseño

Durante el desarrollo se tomaron las siguientes decisiones:

- Se utilizó Django REST Framework para centralizar toda la lógica de negocio en el backend.
- React se utilizó únicamente como cliente para consumir la API.
- Docker Compose permite levantar todos los servicios con una sola configuración.
- Se utilizó Groq para la generación del contenido textual debido a su rapidez de respuesta.
- Pollinations AI se seleccionó para la generación de imágenes porque no requiere autenticación y facilita el desarrollo.
- OpenAI Text-to-Speech se utilizó para convertir el contenido generado en audio.

---

# Funcionalidades implementadas

Se implementó:

- generación automática de cursos mediante IA;
- generación de estructura del curso;
- generación de contenido para cada sección;
- generación de imágenes mediante Pollinations AI;
- generación de audio mediante OpenAI TTS;
- visualización de cursos desde la interfaz;
- integración inicial con Moodle mediante Web Services.

---

# Funcionalidades adicionales

Además de la generación del contenido textual, el proyecto incorpora:

- imágenes generadas automáticamente;
- narración en audio del contenido;
- contenedorización completa mediante Docker.

---

# Funcionalidades pendientes

Durante el tiempo disponible no fue posible finalizar completamente la integración con Moodle.

La lógica de comunicación mediante Web Services fue desarrollada; sin embargo, la publicación completa del contenido hacia Moodle quedó pendiente debido a inconvenientes de configuración del entorno Moodle durante las pruebas.

---

# Autor

Proyecto desarrollado por **Juan Diego Campos Quiñones** como solución para la prueba técnica **AI Course Builder**.
