"""
Punto de Entrada de la Aplicación - Coyotex
============================================

Este es el archivo principal que inicia la aplicación Flask.
Importa la factory function create_app() y ejecuta el servidor.

Para ejecutar:
    python run.py
    
O con Docker:
    docker-compose up
"""

from app import create_app

# Crear instancia de la aplicación
app = create_app()

if __name__ == '__main__':
    # Ejecutar servidor de desarrollo
    # NOTA: En producción usar un servidor WSGI como Gunicorn
    app.run(debug=True, host='0.0.0.0')
