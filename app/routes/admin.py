"""
Rutas del Panel de Administración - Coyotex
============================================

Este módulo define todas las rutas del panel de administración (Blueprint 'admin').
Requiere autenticación para acceder. Permite gestionar productos y pedidos.

Rutas incluidas:
- /login: Inicio de sesión
- /logout: Cerrar sesión
- /admin: Dashboard principal
- /admin/producto/nuevo: Crear producto
- /admin/producto/editar/<id>: Editar producto
- /admin/producto/eliminar/<id>: Eliminar producto
- /admin/pedidos: Ver pedidos
- /admin/pedido/completar/<id>: Marcar pedido como completado
"""

from flask import Blueprint, render_template, request, redirect, url_for, flash, current_app
from flask_login import login_user, login_required, logout_user, current_user
from werkzeug.utils import secure_filename
from app.models import Usuario, Producto, Pedido
from app import db, login_manager
import os

# Crear Blueprint para las rutas de administración
admin_bp = Blueprint('admin', __name__)


@login_manager.user_loader
def load_user(user_id):
    """
    Callback requerido por Flask-Login para cargar un usuario.
    
    Args:
        user_id (str): ID del usuario a cargar
        
    Returns:
        Usuario: Objeto Usuario o None si no existe
    """
    return Usuario.query.get(int(user_id))


def allowed_file(filename):
    """
    Verifica si un archivo tiene una extensión permitida.
    
    Args:
        filename (str): Nombre del archivo a verificar
        
    Returns:
        bool: True si la extensión es válida, False en caso contrario
    """
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in {'png', 'jpg', 'jpeg', 'gif'}


@admin_bp.route('/login', methods=['GET', 'POST'])
def login():
    """
    Página de inicio de sesión para administradores.
    
    GET: Muestra el formulario de login
    POST: Procesa las credenciales y autentica al usuario
    
    Returns:
        str: HTML del formulario de login
        redirect: Redirige al dashboard si el login es exitoso
    """
    # Si ya está autenticado, redirigir al dashboard
    if current_user.is_authenticated:
        return redirect(url_for('admin.dashboard'))
    
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        user = Usuario.query.filter_by(username=username).first()
        
        # Verificar credenciales
        if user and user.check_password(password):
            login_user(user)
            return redirect(url_for('admin.dashboard'))
        else:
            flash('Usuario o contraseña incorrectos')
            
    return render_template('admin/login.html')


@admin_bp.route('/logout')
@login_required
def logout():
    """
    Cierra la sesión del administrador.
    
    Returns:
        redirect: Redirige a la página principal de la tienda
    """
    logout_user()
    return redirect(url_for('store.index'))


@admin_bp.route('/admin')
@login_required
def dashboard():
    """
    Dashboard principal del panel de administración.
    
    Muestra la lista completa de productos con opciones para
    editar, eliminar o crear nuevos.
    
    Returns:
        str: HTML del dashboard con la lista de productos
    """
    productos = Producto.query.all()
    return render_template('admin/dashboard.html', productos=productos)


@admin_bp.route('/admin/producto/nuevo', methods=['GET', 'POST'])
@login_required
def nuevo_producto():
    """
    Crea un nuevo producto en el catálogo.
    
    GET: Muestra el formulario de creación
    POST: Procesa los datos y crea el producto
    
    Returns:
        str: HTML del formulario de producto
        redirect: Redirige al dashboard tras crear el producto
    """
    if request.method == 'POST':
        nombre = request.form['nombre']
        precio = float(request.form['precio'])
        descripcion = request.form['descripcion']
        
        # Manejo de imagen subida
        imagen_nombre = None
        if 'imagen' in request.files:
            file = request.files['imagen']
            if file and file.filename != '' and allowed_file(file.filename):
                # Sanitizar nombre del archivo
                filename = secure_filename(file.filename)
                # Guardar en la carpeta de uploads
                file.save(os.path.join(current_app.config['UPLOAD_FOLDER'], filename))
                imagen_nombre = filename

        # Crear y guardar producto
        producto = Producto(
            nombre=nombre,
            precio=precio,
            descripcion=descripcion,
            imagen=imagen_nombre
        )
        db.session.add(producto)
        db.session.commit()
        
        return redirect(url_for('admin.dashboard'))
        
    return render_template('admin/product_form.html', producto=None)


@admin_bp.route('/admin/producto/editar/<int:id>', methods=['GET', 'POST'])
@login_required
def editar_producto(id):
    """
    Edita un producto existente.
    
    GET: Muestra el formulario con los datos actuales
    POST: Actualiza el producto con los nuevos datos
    
    Args:
        id (int): ID del producto a editar
        
    Returns:
        str: HTML del formulario de edición
        redirect: Redirige al dashboard tras actualizar
        
    Raises:
        404: Si el producto no existe
    """
    producto = Producto.query.get_or_404(id)
    
    if request.method == 'POST':
        # Actualizar campos básicos
        producto.nombre = request.form['nombre']
        producto.precio = float(request.form['precio'])
        producto.descripcion = request.form['descripcion']
        
        # Actualizar imagen si se subió una nueva
        if 'imagen' in request.files:
            file = request.files['imagen']
            if file and file.filename != '' and allowed_file(file.filename):
                filename = secure_filename(file.filename)
                file.save(os.path.join(current_app.config['UPLOAD_FOLDER'], filename))
                producto.imagen = filename
        
        db.session.commit()
        return redirect(url_for('admin.dashboard'))
        
    return render_template('admin/product_form.html', producto=producto)


@admin_bp.route('/admin/producto/eliminar/<int:id>')
@login_required
def eliminar_producto(id):
    """
    Elimina un producto del catálogo.
    
    Args:
        id (int): ID del producto a eliminar
        
    Returns:
        redirect: Redirige al dashboard
        
    Raises:
        404: Si el producto no existe
    """
    producto = Producto.query.get_or_404(id)
    db.session.delete(producto)
    db.session.commit()
    return redirect(url_for('admin.dashboard'))


@admin_bp.route('/admin/pedidos')
@login_required
def pedidos():
    """
    Muestra la lista de todos los pedidos recibidos.
    
    Los pedidos se ordenan por fecha descendente (más recientes primero).
    
    Returns:
        str: HTML con la lista de pedidos
    """
    pedidos = Pedido.query.order_by(Pedido.fecha.desc()).all()
    return render_template('admin/orders.html', pedidos=pedidos)


@admin_bp.route('/admin/pedido/completar/<int:id>')
@login_required
def completar_pedido(id):
    """
    Marca un pedido como completado eliminándolo del registro.
    
    Esta acción simula que el pedido fue procesado y enviado.
    En una aplicación real, se cambiaría el estado en lugar de eliminar.
    
    Args:
        id (int): ID del pedido a completar
        
    Returns:
        redirect: Redirige a la lista de pedidos
        
    Raises:
        404: Si el pedido no existe
    """
    pedido = Pedido.query.get_or_404(id)
    db.session.delete(pedido)
    db.session.commit()
    flash('Pedido completado y eliminado del registro.')
    return redirect(url_for('admin.pedidos'))
