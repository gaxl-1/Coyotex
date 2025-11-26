# Coyotex - Proyecto Flask

Este es un proyecto de ejemplo de una tienda en línea desarrollada con Python (Flask) y Docker. Diseñado para ser simple, educativo y fácil de desplegar.

## 🚀 Características

*   **Catálogo de Productos**: Visualización de productos con imágenes (simuladas), precios y descripciones.
*   **Detalle de Producto**: Página individual para cada artículo.
*   **Carrito de Compras**: Funcionalidad para agregar productos y ver el total (basado en sesiones).
*   **Diseño Responsivo**: Interfaz moderna y adaptable a móviles.
*   **Dockerizado**: Listo para ejecutar en cualquier máquina con Docker.

## 🛠️ Tecnologías Utilizadas

*   **Python 3.9**
*   **Flask 3.0**: Framework web ligero.
*   **SQLAlchemy**: ORM para manejo de base de datos.
*   **SQLite**: Base de datos ligera (archivo local).
*   **HTML5 / CSS3**: Frontend sin frameworks pesados.
*   **Docker & Docker Compose**: Contenerización.

## 📋 Requisitos Previos

Necesitas tener instalado **Docker** y **Docker Compose** en tu computadora.

## 🏃‍♂️ Cómo Ejecutar el Proyecto

1.  **Clonar o descargar** este repositorio.
2.  Abrir una terminal en la carpeta del proyecto.
3.  Ejecutar el siguiente comando para construir y levantar los contenedores:

    ```bash
    docker-compose up --build
    ```

4.  Una vez que veas mensajes de registro en la terminal, abre tu navegador y ve a:

    **http://localhost:5000**

5.  Para detener el servidor, presiona `Ctrl + C` en la terminal.

## 📂 Estructura del Proyecto

*   `app.py`: Archivo principal de la aplicación Flask. Contiene la configuración, modelos de base de datos y rutas.
*   `templates/`: Contiene los archivos HTML.
*   `static/`: Contiene archivos estáticos como CSS e imágenes.
*   `Dockerfile`: Instrucciones para crear la imagen de Docker.
*   `docker-compose.yml`: Configuración para levantar el servicio fácilmente.

## 📝 Notas Educativas

*   La base de datos se reinicia con productos de prueba cada vez que se inicia la aplicación si el archivo `tienda.db` no existe.
*   El carrito de compras utiliza `session` de Flask para guardar los datos temporalmente en el navegador del usuario.
