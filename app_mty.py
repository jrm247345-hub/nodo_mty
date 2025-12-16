from flask import Flask, request, jsonify
import mysql.connector
import requests


def obtener_precio(cursor, id_producto):
    cursor.execute("""
        SELECT Precio
        FROM producto
        WHERE ID_Producto=%s
    """, (id_producto,))
    prod = cursor.fetchone()
    if not prod:
        raise Exception("Producto sin precio en MTY")
    return prod['Precio']


app = Flask(__name__)

GDL_URL = "https://immersible-minta-noncompoundable.ngrok-free.dev"
CDMX_URL = "https://woesome-coleen-nondidactically.ngrok-free.dev"

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="db_mty"
)


@app.route('/venta_global', methods=['POST'])
def venta_global():
    data = request.json
    id_producto = data['ID_Producto']
    cantidad = data['Cantidad']
    origen = data['Origen']

    cursor = db.cursor(dictionary=True)

    vendido = False

    # ========= DESCONTAR SEGÚN ORIGEN =========

    if origen == "MTY":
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
            vendido = True
        else:
            return jsonify({"status": "SIN_STOCK_MTY"}), 400

    elif origen == "GDL":
        r = requests.post(
            f"{GDL_URL}/descontar",
            json={"ID_Producto": id_producto, "Cantidad": cantidad}
        )
        if r.status_code == 200:
            vendido = True
        else:
            return jsonify({"status": "SIN_STOCK_GDL"}), 400

    elif origen == "CDMX":
        r = requests.post(
            f"{CDMX_URL}/descontar",
            json={"ID_Producto": id_producto, "Cantidad": cantidad}
        )
        if r.status_code == 200:
            vendido = True
        else:
            return jsonify({"status": "SIN_STOCK_CDMX"}), 400

    else:
        return jsonify({"status": "ORIGEN_INVALIDO"}), 400

    # ========= REGISTRAR SIEMPRE EN GDL =========

    if vendido:
        try:
            precio = obtener_precio(cursor, id_producto)
            total = precio * cantidad

            r = requests.post(
                f"{GDL_URL}/registrar_venta",
                json={
                    "ID_Producto": id_producto,
                    "Cantidad": cantidad,
                    "ID_Cliente": data['ID_Cliente'],
                    "ID_Empleado": data['ID_Empleado'],
                    "Origen": origen,
                    "Total": total
                },
                timeout=5
            )
            print("VENTA REGISTRADA EN GDL:", r.status_code, r.text)

        except Exception as e:
            print("ERROR REGISTRANDO EN GDL:", e)

        return jsonify({"status": f"VENDIDO_{origen}"})


@app.route('/consulta_global', methods=['POST'])
def consulta_global():
    data = request.json
    id_producto = data['ID_Producto']

    resultado = {}

    # MTY
    cursor = db.cursor(dictionary=True)
    cursor.execute("""
        SELECT Stock_Disponible
        FROM inventario
        WHERE ID_Producto=%s
    """, (id_producto,))
    inv = cursor.fetchone()
    resultado['MTY'] = inv['Stock_Disponible'] if inv else 0

    # GDL
    try:
        r = requests.post(
            f"{GDL_URL}/consulta_stock",
            json=data,
            timeout=3
        )
        resultado.update(r.json())
    except:
        resultado['GDL'] = "NO DISPONIBLE"

    # CDMX
    try:
        r = requests.post(
            f"{CDMX_URL}/consulta_stock",
            json=data,
            timeout=3
        )
        resultado.update(r.json())
    except:
        resultado['CDMX'] = "NO DISPONIBLE"

    return jsonify(resultado)


@app.route('/login', methods=['POST'])
def login():
    data = request.json
    usuario = data['usuario']
    password = data['password']

    cursor = db.cursor(dictionary=True)
    cursor.execute("""
        SELECT * FROM usuarios
        WHERE ID_Usuario=%s AND Contraseña=%s
    """, (usuario, password))

    user = cursor.fetchone()

    if user:
        return jsonify({
            "usuario": user['Nombre'],
            "ID_Empleado": user['ID_Empleado'],
            "Rol": user['Rol']
        })

    return jsonify({"error": "Credenciales inválidas"}), 401

@app.route('/producto/<id_producto>', methods=['GET'])
def obtener_producto(id_producto):
    cursor = db.cursor(dictionary=True)
    cursor.execute("""
        SELECT ID_Producto, Nombre, Categoria, Marca, Precio
        FROM producto
        WHERE ID_Producto=%s
    """, (id_producto,))
    prod = cursor.fetchone()

    if prod:
        return jsonify(prod)

    return jsonify({"error": "Producto no encontrado"}), 404

@app.route('/producto/editar', methods=['POST'])
def editar_producto():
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

    return jsonify({"status": "PRODUCTO_ACTUALIZADO"})

@app.route('/editar_producto_distribuido', methods=['POST'])
def editar_producto_distribuido():
    data = request.json
    nodo = data['Nodo']  # MTY, GDL, CDMX

    if nodo == "MTY":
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
        return jsonify({"status": "PRODUCTO_ACTUALIZADO_MTY"})

    if nodo == "GDL":
        r = requests.post(f"{GDL_URL}/editar_producto", json=data)
        return jsonify(r.json())

    if nodo == "CDMX":
        r = requests.post(f"{CDMX_URL}/editar_producto", json=data)
        return jsonify(r.json())

    return jsonify({"error": "Nodo inválido"}), 400





if __name__ == '__main__':
    app.run(port=5003)
