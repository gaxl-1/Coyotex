# Guía de Usuario - Coyotex

## Bienvenido a Coyotex

Esta guía te ayudará a administrar tu tienda en línea de manera efectiva.

---

## Índice
1. [Acceso al Panel de Administración](#acceso-al-panel-de-administración)
2. [Gestión de Productos](#gestión-de-productos)
3. [Gestión de Pedidos](#gestión-de-pedidos)
4. [Preguntas Frecuentes](#preguntas-frecuentes)

---

## Acceso al Panel de Administración

### Iniciar Sesión

1. Abre tu navegador web
2. Ve a la dirección: `http://localhost:5000/admin` (o tu dominio personalizado)
3. Ingresa tus credenciales:
   - **Usuario**: `admin`
   - **Contraseña**: `admin123`
4. Haz clic en **"Iniciar Sesión"**

### Cerrar Sesión

- Haz clic en el botón **"Salir"** en la esquina superior derecha del dashboard

---

## Gestión de Productos

### Ver Todos los Productos

Al iniciar sesión, verás automáticamente el **Dashboard** con la lista completa de productos.

Cada producto muestra:
- Imagen (si tiene)
- Nombre
- Precio
- Opciones de edición y eliminación

### Crear un Nuevo Producto

1. En el Dashboard, haz clic en **"Nuevo Producto"**
2. Completa el formulario:
   - **Nombre del Producto**: Título descriptivo (ej: "Camiseta Básica Blanca")
   - **Precio**: Valor numérico (ej: 15.99)
   - **Imagen del Producto**: Haz clic en "Seleccionar archivo" y elige una imagen desde tu computadora
     - Formatos aceptados: PNG, JPG, JPEG, GIF
     - Tamaño recomendado: 800x800 píxeles
   - **Descripción**: Detalles del producto (opcional pero recomendado)
3. Haz clic en **"Guardar Producto"**
4. Serás redirigido al Dashboard donde verás tu nuevo producto

### Editar un Producto Existente

1. En el Dashboard, localiza el producto que deseas modificar
2. Haz clic en el ícono de **"Editar"** (lápiz) junto al producto
3. Modifica los campos que necesites:
   - Si cambias la imagen, selecciona un nuevo archivo
   - Si no seleccionas nueva imagen, se mantendrá la actual
4. Haz clic en **"Guardar Producto"**

### Eliminar un Producto

1. En el Dashboard, localiza el producto que deseas eliminar
2. Haz clic en el ícono de **"Borrar"** (papelera) junto al producto
3. Confirma la eliminación en el diálogo que aparece
4. El producto será eliminado permanentemente

> ⚠️ **Advertencia**: Esta acción no se puede deshacer.

---

## Gestión de Pedidos

### Ver Pedidos Recibidos

1. En el Dashboard, haz clic en **"Ver Pedidos"**
2. Verás una lista de todos los pedidos realizados por los clientes

Cada pedido muestra:
- **Número de Pedido**: ID único
- **Fecha y Hora**: Cuándo se realizó la compra
- **Total**: Monto pagado
- **Productos**: Lista de artículos comprados con cantidades y precios

### Completar un Pedido

Cuando hayas procesado y enviado un pedido:

1. Localiza el pedido en la lista
2. Haz clic en el botón verde **"Completar"**
3. Confirma la acción
4. El pedido será eliminado de la lista (marcado como procesado)

> 💡 **Nota**: En esta versión, completar un pedido lo elimina del sistema. En futuras versiones se implementará un historial de pedidos completados.

### Volver al Dashboard

- Haz clic en **"Volver al Dashboard"** para regresar a la gestión de productos

---

## Preguntas Frecuentes

### ¿Cómo cambio mi contraseña?

Actualmente no hay interfaz para cambiar la contraseña. 

### ¿Puedo tener múltiples administradores?

Sí, pero requiere acceso a la base de datos.

### ¿Qué pasa si subo una imagen muy grande?

La aplicación aceptará la imagen, pero puede afectar el rendimiento. Se recomienda:
- Tamaño máximo: 2MB
- Dimensiones: 800x800 píxeles
- Formato: JPG (mejor compresión)

### ¿Puedo recuperar un producto eliminado?

No, la eliminación es permanente. Asegúrate antes de confirmar.

### ¿Cómo veo las estadísticas de ventas?

Esta funcionalidad no está disponible en la versión actual. Puedes contar manualmente los pedidos en la sección de Pedidos.

### La imagen de un producto no se muestra

Verifica que:
1. El archivo se subió correctamente
2. El formato es compatible (PNG, JPG, JPEG, GIF)
3. El nombre del archivo no contiene caracteres especiales

### ¿Puedo editar un pedido después de creado?

No, los pedidos no son editables. Solo puedes marcarlos como completados.

---

## Consejos y Buenas Prácticas

### Para Productos

✅ **Sí hacer**:
- Usar nombres descriptivos y claros
- Incluir siempre una imagen de calidad
- Escribir descripciones detalladas
- Revisar el precio antes de guardar
- Usar imágenes con fondo blanco o transparente

❌ **No hacer**:
- Dejar productos sin imagen
- Usar precios con más de 2 decimales
- Nombres muy largos (máx. 100 caracteres)
- Subir imágenes de baja calidad

### Para Pedidos

✅ **Sí hacer**:
- Revisar pedidos diariamente
- Completar pedidos procesados inmediatamente
- Verificar el total antes de procesar

❌ **No hacer**:
- Dejar pedidos sin procesar por mucho tiempo
- Completar pedidos que aún no se han enviado

---

## Soporte Técnico

Si encuentras algún problema:

1. **Revisa esta guía** 
2. **Consulta la documentación técnica** (DOCS.md)

---

## Actualizaciones

Esta guía corresponde a la versión **1.0.0** de Coyotex.

Para conocer nuevas funcionalidades, consulta el archivo `README.md`.

---

**¡Gracias por usar Coyotex!** 🛍️
