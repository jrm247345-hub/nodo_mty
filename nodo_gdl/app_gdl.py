from flask import Flask, request, jsonify
import mysql.connector
from datetime import datetime
import time

app = Flask(__name__)

# Conexión BD
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="db_gdl"
)

# =========================
# REGISTRAR VENTA LOCAL
# =========================
@app.route('/venta', methods=['POST'])
def registrar_venta_local():
    data = request.json

    id_producto = data['ID_Producto']
    cantidad = data['Cantidad']
    id_cliente = data['ID_Cliente']
    id_empleado = data['ID_Empleado']

    cursor = db.cursor(dictionary=True)

    # Verificar stock
    cursor.execute("""
        SELECT Stock_Disponible
        FROM inventario
        WHERE ID_Producto = %s
    """, (id_producto,))
    inv = cursor.fetchone()

    if not inv or inv['Stock_Disponible'] < cantidad:
        return jsonify({"status": "SIN_STOCK"}), 400

    # Obtener precio
    cursor.execute("""
        SELECT Precio
        FROM producto
        WHERE ID_Producto = %s
    """, (id_producto,))
    prod = cursor.fetchone()

    total = prod['Precio'] * cantidad
    id_venta = f"V{int(datetime.now().timestamp())}"

    # Insert venta
    cursor.execute("""
        INSERT INTO venta (ID_Venta, Monto_Total, ID_Cliente, ID_Empleado)
        VALUES (%s, %s, %s, %s)
    """, (id_venta, total, id_cliente, id_empleado))

    # Insert detalle
    cursor.execute("""
        INSERT INTO detalleventa
        (ID_Venta, ID_Producto, Cantidad, Fecha, Hora, Total)
        VALUES (%s, %s, %s, CURDATE(), CURTIME(), %s)
    """, (id_venta, id_producto, cantidad, total))

    # Descontar inventario
    cursor.execute("""
        UPDATE inventario
        SET Stock_Disponible = Stock_Disponible - %s
        WHERE ID_Producto = %s
    """, (cantidad, id_producto))

    db.commit()

    return jsonify({
        "status": "VENTA_REGISTRADA",
        "Venta": id_venta
    })


# =========================
# CONSULTAR STOCK
# =========================
@app.route('/consulta_stock', methods=['POST'])
def consulta_stock():
    data = request.json
    id_producto = data['ID_Producto']

    cursor = db.cursor(dictionary=True)
    cursor.execute("""
        SELECT Stock_Disponible
        FROM inventario
        WHERE ID_Producto = %s
    """, (id_producto,))
    inv = cursor.fetchone()

    stock = inv['Stock_Disponible'] if inv else 0
    return jsonify({"GDL": stock})


# =========================
# DESCONTAR INVENTARIO
# =========================
@app.route('/descontar', methods=['POST'])
def descontar_inventario():
    data = request.json

    id_producto = data['ID_Producto']
    cantidad = data['Cantidad']

    cursor = db.cursor(dictionary=True)

    cursor.execute("""
        SELECT Stock_Disponible
        FROM inventario
        WHERE ID_Producto = %s
    """, (id_producto,))
    inv = cursor.fetchone()

    if not inv or inv['Stock_Disponible'] < cantidad:
        return jsonify({"status": "SIN_STOCK"}), 400

    cursor.execute("""
        UPDATE inventario
        SET Stock_Disponible = Stock_Disponible - %s
        WHERE ID_Producto = %s
    """, (cantidad, id_producto))

    db.commit()
    return jsonify({"status": "DESCONTADO_GDL"})


# =========================
# REGISTRAR VENTA DESDE OTRO NODO
# =========================
@app.route('/registrar_venta', methods=['POST'])
def registrar_venta_remota():
    data = request.json
    print("VENTA RECIBIDA EN GDL:", data)

    id_producto = data['ID_Producto']
    cantidad = data['Cantidad']
    id_cliente = data['ID_Cliente']
    id_empleado = data['ID_Empleado']
    origen = data['Origen']  # MTY / GDL / CDMX
    total = data['Total']

    cursor = db.cursor()

    id_venta = f"V{int(time.time())}"

    cursor.execute("""
        INSERT INTO venta
        (ID_Venta, Monto_Total, ID_Cliente, ID_Empleado, Origen)
        VALUES (%s, %s, %s, %s, %s)
    """, (id_venta, total, id_cliente, id_empleado, origen))

    cursor.execute("""
        INSERT INTO detalleventa
        (ID_Venta, ID_Producto, Cantidad, Fecha, Hora, Total)
        VALUES (%s, %s, %s, CURDATE(), CURTIME(), %s)
    """, (id_venta, id_producto, cantidad, total))

    db.commit()

    return jsonify({
        "status": "VENTA_REGISTRADA",
        "ID_Venta": id_venta,
        "Origen": origen
    })
    
@app.route('/editar_producto', methods=['POST'])
def editar_producto_gdl():
    data = request.json

    cursor = db.cursor()
    cursor.execute("""
        UPDATE producto
        SET Nombre=%s,
            Categoria=%s,
            Marca=%s,
            Precio=%s
        WHERE ID_Producto=%s
    """, (
        data['Nombre'],
        data['Categoria'],
        data['Marca'],
        data['Precio'],
        data['ID_Producto']
    ))

    db.commit()
    return jsonify({"status": "PRODUCTO_ACTUALIZADO_GDL"})


if __name__ == '__main__':
    app.run(port=5002, debug=True)
