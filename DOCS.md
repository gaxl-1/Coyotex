# Documentación Técnica - Coyotex

## Índice
1. [Arquitectura del Proyecto](#arquitectura-del-proyecto)
2. [Estructura de Archivos](#estructura-de-archivos)
3. [Modelos de Datos](#modelos-de-datos)
4. [Rutas y Endpoints](#rutas-y-endpoints)
5. [Autenticación](#autenticación)
6. [Base de Datos](#base-de-datos)
7. [Configuración](#configuración)
8. [Despliegue](#despliegue)

---

## Arquitectura del Proyecto

Coyotex está construido siguiendo el patrón **Application Factory** de Flask, lo que permite:
- Crear múltiples instancias de la aplicación
- Facilitar el testing
- Mejor organización del código

### Tecnologías Utilizadas
- **Backend**: Flask 3.x (Python)
- **ORM**: SQLAlchemy
- **Base de Datos**: SQLite
- **Autenticación**: Flask-Login
- **Contenedorización**: Docker + Docker Compose
- **Frontend**: HTML5, CSS3 (Vanilla), JavaScript

### Patrón de Diseño
El proyecto utiliza **Blueprints** para modularizar las rutas:
- `store_bp`: Rutas públicas de la tienda
- `admin_bp`: Rutas del panel de administración

---

## Estructura de Archivos

```
tienda_ropa/
├── app/                          # Paquete principal de la aplicación
│   ├── __init__.py              # Factory function y configuración
│   ├── models.py                # Modelos de base de datos
│   ├── routes/                  # Blueprints de rutas
│   │   ├── __init__.py
│   │   ├── store.py            # Rutas públicas
│   │   └── admin.py            # Rutas de administración
│   ├── static/                  # Archivos estáticos
│   │   ├── css/
│   │   │   └── style.css       # Estilos personalizados
│   │   └── images/             # Imágenes de productos
│   └── templates/               # Plantillas HTML
│       ├── base.html           # Plantilla base
│       ├── index.html          # Página principal
│       ├── product.html        # Detalle de producto
│       ├── cart.html           # Carrito de compras
│       ├── success.html        # Confirmación de compra
│       └── admin/              # Plantillas del admin
│           ├── login.html
│           ├── dashboard.html
│           ├── product_form.html
│           └── orders.html
├── run.py                       # Punto de entrada
├── requirements.txt             # Dependencias Python
├── Dockerfile                   # Configuración de Docker
├── docker-compose.yml           # Orquestación de contenedores
├── README.md                    # Documentación de usuario
├── DOCS.md                      # Este archivo
└── tienda.db                    # Base de datos SQLite (generada)
```

---

## Modelos de Datos

### Usuario
Almacena credenciales de administradores.

```python
class Usuario(UserMixin, db.Model):
    id: int                    # PK
    username: str              # Único
    password_hash: str         # Hasheado con Werkzeug
```

**Métodos**:
- `set_password(password)`: Hashea y guarda contraseña
- `check_password(password)`: Verifica contraseña

### Producto
Representa artículos en el catálogo.

```python
class Producto(db.Model):
    id: int                    # PK
    nombre: str
    precio: float
    descripcion: str
    imagen: str                # Nombre del archivo
```

### Pedido
Registro de compras realizadas.

```python
class Pedido(db.Model):
    id: int                    # PK
    cliente_nombre: str
    fecha: datetime            # Auto-generada
    total: float
    detalles: List[DetallePedido]  # Relación 1:N
```

### DetallePedido
Líneas de productos en un pedido.

```python
class DetallePedido(db.Model):
    id: int                    # PK
    pedido_id: int             # FK -> Pedido
    producto_nombre: str
    cantidad: int
    precio_unitario: float
```

**Relaciones**:
- `Pedido` → `DetallePedido`: Uno a muchos con cascade delete

---

## Rutas y Endpoints

### Rutas Públicas (store_bp)

| Ruta | Método | Descripción |
|------|--------|-------------|
| `/` | GET | Página principal con catálogo |
| `/producto/<id>` | GET | Detalle de producto |
| `/agregar_carrito/<id>` | GET | Añadir producto al carrito |
| `/carrito` | GET | Ver carrito de compras |
| `/vaciar_carrito` | GET | Vaciar el carrito |
| `/checkout` | POST | Procesar compra |

### Rutas de Administración (admin_bp)

| Ruta | Método | Descripción | Auth |
|------|--------|-------------|------|
| `/login` | GET, POST | Inicio de sesión | No |
| `/logout` | GET | Cerrar sesión | Sí |
| `/admin` | GET | Dashboard principal | Sí |
| `/admin/producto/nuevo` | GET, POST | Crear producto | Sí |
| `/admin/producto/editar/<id>` | GET, POST | Editar producto | Sí |
| `/admin/producto/eliminar/<id>` | GET | Eliminar producto | Sí |
| `/admin/pedidos` | GET | Lista de pedidos | Sí |
| `/admin/pedido/completar/<id>` | GET | Completar pedido | Sí |

---

## Autenticación

### Sistema de Login
- Utiliza **Flask-Login** para gestión de sesiones
- Las contraseñas se hashean con **Werkzeug** (PBKDF2)
- Decorador `@login_required` protege rutas administrativas

### Credenciales por Defecto
```
Usuario: admin
Contraseña: admin123
```

### Flujo de Autenticación
1. Usuario accede a `/login`
2. Envía credenciales via POST
3. Se verifica con `Usuario.check_password()`
4. Si es correcto, `login_user()` crea sesión
5. Redirige a `/admin`

---

## Base de Datos

### Configuración
- **Motor**: SQLite
- **Ubicación**: `tienda.db` (raíz del proyecto)
- **ORM**: SQLAlchemy

### Inicialización
La base de datos se crea automáticamente al iniciar la aplicación:

```python
with app.app_context():
    db.create_all()
    inicializar_datos(app)
```

### Datos Iniciales
Al primer arranque se crean:
- 1 usuario administrador (`admin`)
- 10 productos de ejemplo

### Migraciones
Actualmente no se usan migraciones. Para cambios en el esquema:
1. Eliminar `tienda.db`
2. Reiniciar la aplicación


## Configuración

### Variables de Configuración

```python
# app/__init__.py
app.secret_key = 'clave_secreta_super_segura'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///tienda.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['UPLOAD_FOLDER'] = 'app/static/images'
```

### Variables de Entorno (Recomendado para Producción)
```bash
export FLASK_SECRET_KEY="tu_clave_secreta_aqui"
export DATABASE_URL="sqlite:///tienda.db"
export UPLOAD_FOLDER="/ruta/a/imagenes"
```

---

## Despliegue

### Desarrollo (Local)

**Con Docker** (Recomendado):
```bash
docker-compose up --build
```

**Sin Docker**:
```bash
pip install -r requirements.txt
python run.py
```

La aplicación estará disponible en `http://localhost:5000`

## Mantenimiento

### Backup de Base de Datos
```bash
cp tienda.db tienda_backup_$(date +%Y%m%d).db
```

### Monitoreo
Considerar herramientas como:
- **Sentry** para tracking de errores
- **Prometheus** + **Grafana** para métricas
- **Uptime Robot** para disponibilidad

---

## Extensiones Futuras

### Funcionalidades Sugeridas
1. **Registro de Clientes**: Sistema de cuentas de usuario
2. **Gestión de Stock**: Control de inventario
3. **Métodos de Pago**: Integración con Stripe/PayPal
4. **Envío de Emails**: Confirmaciones de pedido
5. **Búsqueda y Filtros**: Mejorar navegación del catálogo
6. **Categorías**: Organizar productos por tipo
7. **Reseñas**: Permitir comentarios de clientes
8. **Panel de Analytics**: Estadísticas de ventas

### Mejoras Técnicas
1. **API REST**: Exponer endpoints JSON
2. **Testing**: Unit tests con pytest
3. **CI/CD**: GitHub Actions o GitLab CI
4. **Caché**: Redis para mejorar rendimiento
5. **CDN**: Para servir archivos estáticos
6. **Internacionalización**: Soporte multi-idioma

---

## Soporte

Para dudas o problemas:
1. Revisar este documento
2. Consultar el [README.md](README.md)
3. Revisar logs de la aplicación
4. Contactar al equipo de desarrollo

---

**Última actualización**: Noviembre 2024  
**Versión**: 1.0.0
