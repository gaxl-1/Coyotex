"""
Rutas de la Tienda Pública - Coyotex
=====================================

Este módulo define todas las rutas públicas de la tienda (Blueprint 'store').
Los clientes pueden navegar por productos, agregar al carrito y realizar compras.

Rutas incluidas:
- /: Página principal con catálogo
- /producto/<id>: Detalle de producto
- /carrito: Ver carrito de compras
- /agregar_carrito/<id>: Añadir producto al carrito
- /vaciar_carrito: Limpiar el carrito
- /checkout: Procesar compra
"""

from flask import Blueprint, render_template, redirect, url_for, session, request
from app.models import Producto, Pedido, DetallePedido
from app import db

# Crear Blueprint para las rutas de la tienda
store_bp = Blueprint('store', __name__)


@store_bp.route('/')
def index():
    """
    Página principal - Catálogo de productos.
    
    Muestra todos los productos disponibles en la tienda.
    
    Returns:
        str: HTML renderizado de la página principal
    """
    productos = Producto.query.all()
    return render_template('index.html', productos=productos)


@store_bp.route('/producto/<int:producto_id>')
def detalle_producto(producto_id):
    """
    Página de detalle de un producto específico.
    
    Args:
        producto_id (int): ID del producto a mostrar
        
    Returns:
        str: HTML renderizado con los detalles del producto
        
    Raises:
        404: Si el producto no existe
    """
    producto = Producto.query.get_or_404(producto_id)
    return render_template('product.html', producto=producto)


@store_bp.route('/agregar_carrito/<int:producto_id>')
def agregar_carrito(producto_id):
    """
    Añade un producto al carrito de compras.
    
    El carrito se almacena en la sesión del usuario como una lista
    de IDs de productos.
    
    Args:
        producto_id (int): ID del producto a añadir
        
    Returns:
        redirect: Redirige a la página principal
    """
    # Inicializar carrito si no existe
    if 'carrito' not in session:
        session['carrito'] = []
    
    # Agregar producto al carrito
    session['carrito'].append(producto_id)
    session.modified = True  # Marcar sesión como modificada
    
    return redirect(url_for('store.index'))


@store_bp.route('/carrito')
def ver_carrito():
    """
    Muestra el contenido del carrito de compras.
    
    Recupera los productos del carrito desde la sesión y calcula
    el total a pagar.
    
    Returns:
        str: HTML renderizado con el carrito de compras
    """
    # Si no hay carrito, mostrar carrito vacío
    if 'carrito' not in session:
        return render_template('cart.html', productos=[], total=0)
    
    # Recuperar productos del carrito
    ids_carrito = session['carrito']
    productos_en_carrito = []
    total = 0
    
    for prod_id in ids_carrito:
        producto = Producto.query.get(prod_id)
        if producto:
            productos_en_carrito.append(producto)
            total += producto.precio
            
    return render_template('cart.html', productos=productos_en_carrito, total=total)


@store_bp.route('/vaciar_carrito')
def vaciar_carrito():
    """
    Elimina todos los productos del carrito.
    
    Returns:
        redirect: Redirige a la página del carrito
    """
    session.pop('carrito', None)
    return redirect(url_for('store.ver_carrito'))


@store_bp.route('/checkout', methods=['POST'])
def checkout():
    """
    Procesa la compra y crea un pedido en la base de datos.
    
    Convierte el contenido del carrito en un Pedido con sus
    respectivos DetallePedido. Luego vacía el carrito.
    
    Returns:
        str: HTML renderizado de la página de éxito con el ID del pedido
        redirect: Redirige al inicio si el carrito está vacío
    """
    # Verificar que hay productos en el carrito
    if 'carrito' not in session or not session['carrito']:
        return redirect(url_for('store.index'))
    
    ids_carrito = session['carrito']
    total = 0
    detalles = []
    
    # Crear detalles del pedido
    for prod_id in ids_carrito:
        producto = Producto.query.get(prod_id)
        if producto:
            total += producto.precio
            # Crear detalle de pedido con información del producto
            detalles.append(
                DetallePedido(
                    producto_nombre=producto.nombre,
                    cantidad=1,  # Por ahora siempre 1 unidad
                    precio_unitario=producto.precio
                )
            )
    
    # Crear y guardar el pedido
    nuevo_pedido = Pedido(
        cliente_nombre="Cliente Anónimo",  # TODO: Implementar registro de clientes
        total=total,
        detalles=detalles
    )
    db.session.add(nuevo_pedido)
    db.session.commit()
    
    # Vaciar el carrito
    session.pop('carrito', None)
    
    return render_template('success.html', pedido_id=nuevo_pedido.id)
