"""
Modelos de Base de Datos - Coyotex
===================================

Este módulo define todos los modelos de datos utilizados en la aplicación.
Utiliza SQLAlchemy como ORM para interactuar con la base de datos SQLite.

Modelos incluidos:
- Usuario: Gestión de administradores
- Producto: Catálogo de productos
- Pedido: Registro de compras
- DetallePedido: Líneas de productos en cada pedido
"""

from app import db
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime


class Usuario(UserMixin, db.Model):
    """
    Modelo de Usuario para administradores del sistema.
    
    Hereda de UserMixin para integración con Flask-Login.
    Las contraseñas se almacenan hasheadas por seguridad.
    
    Atributos:
        id (int): Identificador único del usuario
        username (str): Nombre de usuario único
        password_hash (str): Contraseña hasheada
    """
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), unique=True, nullable=False)
    password_hash = db.Column(db.String(200), nullable=False)

    def set_password(self, password):
        """
        Hashea y guarda la contraseña del usuario.
        
        Args:
            password (str): Contraseña en texto plano
        """
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        """
        Verifica si la contraseña proporcionada es correcta.
        
        Args:
            password (str): Contraseña a verificar
            
        Returns:
            bool: True si la contraseña es correcta, False en caso contrario
        """
        return check_password_hash(self.password_hash, password)


class Producto(db.Model):
    """
    Modelo de Producto para el catálogo de la tienda.
    
    Representa un artículo disponible para la venta.
    
    Atributos:
        id (int): Identificador único del producto
        nombre (str): Nombre del producto
        precio (float): Precio en la moneda local
        descripcion (str): Descripción detallada del producto
        imagen (str): Nombre del archivo de imagen (almacenado en static/images/)
    """
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    precio = db.Column(db.Float, nullable=False)
    descripcion = db.Column(db.Text, nullable=True)
    imagen = db.Column(db.String(100), nullable=True)


class Pedido(db.Model):
    """
    Modelo de Pedido para registrar las compras realizadas.
    
    Cada pedido contiene información general de la compra y está
    relacionado con múltiples DetallePedido.
    
    Atributos:
        id (int): Identificador único del pedido
        cliente_nombre (str): Nombre del cliente (por ahora "Cliente Anónimo")
        fecha (datetime): Fecha y hora de creación del pedido
        total (float): Monto total del pedido
        detalles (list): Lista de DetallePedido asociados
    """
    id = db.Column(db.Integer, primary_key=True)
    cliente_nombre = db.Column(db.String(100), nullable=False)
    fecha = db.Column(db.DateTime, default=datetime.utcnow)
    total = db.Column(db.Float, nullable=False)
    # Relación uno a muchos con DetallePedido
    # cascade="all, delete-orphan" asegura que al eliminar un pedido se eliminen sus detalles
    detalles = db.relationship('DetallePedido', backref='pedido', lazy=True, cascade="all, delete-orphan")


class DetallePedido(db.Model):
    """
    Modelo de Detalle de Pedido (línea de pedido).
    
    Representa cada producto individual dentro de un pedido.
    
    Atributos:
        id (int): Identificador único del detalle
        pedido_id (int): ID del pedido al que pertenece (clave foránea)
        producto_nombre (str): Nombre del producto al momento de la compra
        cantidad (int): Cantidad de unidades compradas
        precio_unitario (float): Precio por unidad al momento de la compra
    """
    id = db.Column(db.Integer, primary_key=True)
    pedido_id = db.Column(db.Integer, db.ForeignKey('pedido.id'), nullable=False)
    producto_nombre = db.Column(db.String(100), nullable=False)
    cantidad = db.Column(db.Integer, nullable=False)
    precio_unitario = db.Column(db.Float, nullable=False)
