from flask import Flask, request, jsonify
import mysql.connector

app = Flask(__name__)

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="db_cdmx"
)

@app.route('/stock', methods=['POST'])
def consultar_stock():
    data = request.json
    id_producto = data['ID_Producto']
    cantidad = data['Cantidad']

    cursor = db.cursor(dictionary=True)

    cursor.execute("""
        SELECT Stock_Disponible 
        FROM inventario 
        WHERE ID_Producto=%s
    """, (id_producto,))
    inv = cursor.fetchone()

    if inv and inv['Stock_Disponible'] >= cantidad:
        cursor.execute("""
            UPDATE inventario
            SET Stock_Disponible = Stock_Disponible - %s
            WHERE ID_Producto=%s
        """, (cantidad, id_producto))
        db.commit()
        return jsonify({"status": "OK"})
    
    return jsonify({"status": "SIN_STOCK"}), 400


@app.route('/consulta_stock', methods=['POST'])
def consulta_stock():
    data = request.json
    id_producto = data['ID_Producto']

    cursor = db.cursor(dictionary=True)
    cursor.execute("""
        SELECT Stock_Disponible
        FROM inventario
        WHERE ID_Producto=%s
    """, (id_producto,))
    inv = cursor.fetchone()

    stock = inv['Stock_Disponible'] if inv else 0
    return jsonify({"CDMX": stock})


@app.route('/descontar', methods=['POST'])
def descontar():
    data = request.json
    id_producto = data['ID_Producto']
    cantidad = data['Cantidad']

    cursor = db.cursor(dictionary=True)
    cursor.execute("""
        SELECT Stock_Disponible
        FROM inventario
        WHERE ID_Producto=%s
    """, (id_producto,))
    inv = cursor.fetchone()

    if not inv or inv['Stock_Disponible'] < cantidad:
        return jsonify({"status": "SIN_STOCK"}), 400

    cursor.execute("""
        UPDATE inventario
        SET Stock_Disponible = Stock_Disponible - %s
        WHERE ID_Producto=%s
    """, (cantidad, id_producto))

    db.commit()
    return jsonify({"status": "DESCONTADO_CDMX"})


@app.route('/editar_producto', methods=['POST'])
def editar_producto_cdmx():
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
    return jsonify({"status": "PRODUCTO_ACTUALIZADO_CDMX"})



if __name__ == '__main__':
    app.run(port=5001)
