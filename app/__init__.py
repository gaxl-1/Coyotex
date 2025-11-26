"""
Inicialización de la Aplicación Flask - Coyotex
================================================

Este módulo configura y crea la aplicación Flask utilizando el patrón
Application Factory. Inicializa las extensiones, registra los Blueprints
y configura la base de datos.

Componentes principales:
- Configuración de Flask y extensiones
- Registro de Blueprints (store y admin)
- Inicialización de base de datos
- Creación de datos de prueba
"""

from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
import os

# Inicialización de extensiones globales
# Se inicializan aquí pero se vinculan a la app en create_app()
db = SQLAlchemy()
login_manager = LoginManager()


def create_app():
    """
    Factory function para crear y configurar la aplicación Flask.
    
    Este patrón permite crear múltiples instancias de la aplicación
    con diferentes configuraciones (útil para testing).
    
    Returns:
        Flask: Instancia configurada de la aplicación
    """
    app = Flask(__name__)

    # ===== CONFIGURACIÓN DE LA APLICACIÓN =====
    app.secret_key = 'clave_secreta_super_segura'  # TODO: Mover a variable de entorno en producción
    
    # Configuración de la base de datos SQLite
    basedir = os.path.abspath(os.path.dirname(__file__))
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, '../tienda.db')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False  # Desactiva el sistema de eventos (mejora rendimiento)
    
    # Configuración de carpeta para subida de imágenes
    app.config['UPLOAD_FOLDER'] = os.path.join(basedir, 'static/images')

    # ===== INICIALIZACIÓN DE EXTENSIONES =====
    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = 'admin.login'  # Redirige a login si se intenta acceder a ruta protegida

    # ===== REGISTRO DE BLUEPRINTS =====
    # Los Blueprints permiten modularizar la aplicación
    from app.routes.store import store_bp  # Rutas públicas de la tienda
    from app.routes.admin import admin_bp  # Rutas del panel de administración
    
    app.register_blueprint(store_bp)
    app.register_blueprint(admin_bp)

    # ===== INICIALIZACIÓN DE BASE DE DATOS =====
    # Crear tablas y datos iniciales si no existen
    from app.models import Usuario, Producto
    with app.app_context():
        db.create_all()  # Crea todas las tablas definidas en los modelos
        inicializar_datos(app)

    return app


def inicializar_datos(app):
    """
    Inicializa la base de datos con datos de prueba.
    
    Crea un usuario administrador por defecto y un catálogo inicial
    de 10 productos si la base de datos está vacía.
    
    Args:
        app (Flask): Instancia de la aplicación Flask
    """
    from app.models import Usuario, Producto
    from werkzeug.security import generate_password_hash
    
    # Crear carpeta de imágenes si no existe
    if not os.path.exists(app.config['UPLOAD_FOLDER']):
        os.makedirs(app.config['UPLOAD_FOLDER'])
        print(f"Carpeta de imágenes creada: {app.config['UPLOAD_FOLDER']}")

    # ===== CREAR USUARIO ADMINISTRADOR =====
    # Credenciales por defecto: admin / admin123
    if not Usuario.query.filter_by(username='admin').first():
        admin = Usuario(username='admin')
        admin.set_password('admin123')
        db.session.add(admin)
        db.session.commit()
        print("✓ Usuario administrador creado (admin/admin123)")

    # ===== CREAR PRODUCTOS DE PRUEBA =====
    # Solo se crean si la tabla está vacía
    if not Producto.query.first():
        productos = [
            Producto(
                nombre="Camiseta Básica Blanca",
                precio=15.99,
                descripcion="Camiseta de algodón 100% de alta calidad, perfecta para cualquier ocasión.",
                imagen="camiseta_blanca.png"
            ),
            Producto(
                nombre="Jeans Slim Fit",
                precio=39.99,
                descripcion="Pantalones vaqueros modernos y cómodos, con un ajuste perfecto.",
                imagen="jeans.png"
            ),
            Producto(
                nombre="Sudadera con Capucha",
                precio=29.99,
                descripcion="Sudadera cálida ideal para el invierno, con interior de felpa.",
                imagen="sudadera.png"
            ),
            Producto(
                nombre="Zapatillas Urbanas",
                precio=59.99,
                descripcion="Estilo y comodidad para tu día a día, diseño ergonómico.",
                imagen="zapatillas.png"
            ),
            Producto(
                nombre="Gorra Estilo Vintage",
                precio=12.50,
                descripcion="Accesorio perfecto para completar tu look retro.",
                imagen="gorra.png"
            ),
            Producto(
                nombre="Chaqueta de Cuero",
                precio=89.99,
                descripcion="Elegancia y rebeldía en una sola prenda, cuero genuino.",
                imagen="chaqueta.png"
            ),
            Producto(
                nombre="Vestido de Verano",
                precio=34.50,
                descripcion="Fresco y ligero, con estampado floral para los días soleados.",
                imagen="vestido.png"
            ),
            Producto(
                nombre="Bufanda de Lana",
                precio=18.00,
                descripcion="Mantente abrigado con estilo, lana suave al tacto.",
                imagen="bufanda.png"
            ),
            Producto(
                nombre="Mochila Escolar",
                precio=25.99,
                descripcion="Resistente y espaciosa, ideal para llevar libros y laptop.",
                imagen="mochila.png"
            ),
            Producto(
                nombre="Reloj Deportivo",
                precio=45.00,
                descripcion="Resistente al agua y con cronómetro, para tu vida activa.",
                imagen="reloj.png"
            )
        ]
        db.session.add_all(productos)
        db.session.commit()
        print(f"✓ {len(productos)} productos iniciales creados")
