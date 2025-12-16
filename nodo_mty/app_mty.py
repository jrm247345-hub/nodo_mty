from flask import Flask, request, jsonify
import mysql.connector
import requests

app = Flask(__name__)

# =========================
# CONEXIÓN BD MTY
# =========================
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="db_mty"
)

# =========================
# FUNCIONES AUXILIARES
# =========================
def obtener_url_nodo(id_nodo):
    """
    Obtiene la URL del nodo desde la tabla directorio
    """
    cursor = db.cursor(dictionary=True)
    cursor.execute("""
        SELECT URL_API, Puerto_API
        FROM directorio
        WHERE ID_Nodo = %s
    """, (id_nodo,))
    nodo = cursor.fetchone()

    if not nodo:
        raise Exception(f"Nodo {id_nodo} no encontrado en directorio")

    if nodo['URL_API'].startswith("https"):
        return nodo['URL_API']

    return f"{nodo['URL_API']}:{nodo['Puerto_API']}"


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


# =========================
# VENTA GLOBAL
# =========================
@app.route('/venta_global', methods=['POST'])
def venta_global():
    data = request.json
    id_producto = data['ID_Producto']
    cantidad = data['Cantidad']
    origen = data['Origen']

    cursor = db.cursor(dictionary=True)
    vendido = False

    # ===== DESCONTAR SEGÚN ORIGEN =====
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
        GDL_URL = obtener_url_nodo("GDL")
        r = requests.post(
            f"{GDL_URL}/descontar",
            json={"ID_Producto": id_producto, "Cantidad": cantidad}
        )
        if r.status_code == 200:
            vendido = True
        else:
            return jsonify({"status": "SIN_STOCK_GDL"}), 400

    elif origen == "CDMX":
        CDMX_URL = obtener_url_nodo("CDMX")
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

    # ===== REGISTRAR VENTA EN GDL =====
    if vendido:
        try:
            precio = obtener_precio(cursor, id_producto)
            total = precio * cantidad

            GDL_URL = obtener_url_nodo("GDL")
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


# =========================
# CONSULTA GLOBAL
# =========================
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
        GDL_URL = obtener_url_nodo("GDL")
        r = requests.post(f"{GDL_URL}/consulta_stock", json=data, timeout=3)
        resultado.update(r.json())
    except:
        resultado['GDL'] = "NO DISPONIBLE"

    # CDMX
    try:
        CDMX_URL = obtener_url_nodo("CDMX")
        r = requests.post(f"{CDMX_URL}/consulta_stock", json=data, timeout=3)
        resultado.update(r.json())
    except:
        resultado['CDMX'] = "NO DISPONIBLE"

    return jsonify(resultado)


# =========================
# LOGIN
# =========================
@app.route('/login', methods=['POST'])
def login():
    data = request.json
    cursor = db.cursor(dictionary=True)
    cursor.execute("""
        SELECT * FROM usuarios
        WHERE ID_Usuario=%s AND Contraseña=%s
    """, (data['usuario'], data['password']))
    user = cursor.fetchone()

    if user:
        return jsonify({
            "usuario": user['Nombre'],
            "ID_Empleado": user['ID_Empleado'],
            "Rol": user['Rol']
        })

    return jsonify({"error": "Credenciales inválidas"}), 401


# =========================
# PRODUCTOS
# =========================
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


@app.route('/editar_producto_distribuido', methods=['POST'])
def editar_producto_distribuido():
    data = request.json
    nodo = data['Nodo']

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

    if nodo in ["GDL", "CDMX"]:
        URL = obtener_url_nodo(nodo)
        r = requests.post(f"{URL}/editar_producto", json=data)
        return jsonify(r.json())

    return jsonify({"error": "Nodo inválido"}), 400


# =========================
# MAIN
# =========================
if __name__ == '__main__':
    app.run(port=5003, debug=True)
