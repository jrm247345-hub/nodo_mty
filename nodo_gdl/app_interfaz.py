from flask import Flask, request, render_template_string, session, redirect
import requests

app = Flask(__name__)
app.secret_key = "login_seguro_123"

MTY_URL = "https://lillia-uncoaxing-humourlessly.ngrok-free.dev/"

# =========================
# LOGIN HTML (DISEÑO MEJORADO)
# =========================
LOGIN_HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Acceso al Sistema</title>
    <style>
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background-color: #e9ecef;
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
            margin: 0;
        }
        .login-box {
            max-width: 380px;
            width: 100%;
            background: #ffffff;
            padding: 40px;
            border-radius: 10px;
            box-shadow: 0 10px 25px rgba(0,0,0,0.1);
            text-align: center;
        }
        h2 {
            color: #007bff;
            margin-bottom: 30px;
        }
        input[type="text"], input[type="password"] {
            width: 100%;
            padding: 12px 15px;
            margin-bottom: 20px;
            border: 1px solid #ced4da;
            border-radius: 6px;
            box-sizing: border-box;
            transition: border-color 0.3s;
        }
        button {
            width: 100%;
            padding: 12px;
            background: #007bff;
            color: white;
            border: none;
            border-radius: 6px;
            cursor: pointer;
            font-size: 16px;
            font-weight: bold;
            transition: background 0.3s;
        }
        button:hover {
            background: #0056b3;
        }
        p {
            color: #dc3545;
            background-color: #f8d7da;
            border: 1px solid #f5c6cb;
            padding: 10px;
            border-radius: 4px;
            margin-top: 20px;
            font-size: 0.9em;
        }
    </style>
</head>
<body>
    <div class="login-box">
        <h2>🔐 Acceso al Sistema</h2>
        <form method="post">
            <input name="usuario" type="text" placeholder="Usuario" required>
            <input name="password" type="password" placeholder="Contraseña" required>
            <button type="submit">Ingresar</button>
        </form>
        {% if error %}<p>{{ error }}</p>{% endif %}
    </div>
</body>
</html>
"""

# =========================
# APP HTML (DISEÑO MEJORADO)
# =========================
HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Inventario y Ventas</title>
    <style>
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background-color: #f4f7f6;
            color: #333;
            margin: 0;
            padding: 0;
        }
        .header {
            background-color: #007bff;
            color: white;
            padding: 15px 30px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }
        .header-links a {
            color: #ffc107;
            text-decoration: none;
            margin-left: 15px;
            font-weight: bold;
        }
        .container {
            max-width: 700px;
            margin: 30px auto;
            background: #ffffff;
            padding: 30px;
            border-radius: 8px;
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.05);
        }
        h2 {
            color: #343a40;
            border-bottom: 2px solid #007bff;
            padding-bottom: 10px;
            margin-bottom: 30px;
        }
        form input, form select {
            width: calc(100% - 22px);
            padding: 10px;
            margin-bottom: 15px;
            border: 1px solid #ced4da;
            border-radius: 4px;
            box-sizing: border-box;
            display: block;
        }
        .button-group {
            margin-top: 20px;
        }
        button {
            padding: 10px 20px;
            border: none;
            border-radius: 4px;
            cursor: pointer;
            font-size: 15px;
            font-weight: bold;
            margin-right: 15px;
            transition: background-color 0.3s;
        }
        button[value="buscar"] {
            background-color: #28a745;
            color: white;
        }
        button[value="buscar"]:hover {
            background-color: #218838;
        }
        button[value="vender"] {
            background-color: #dc3545;
            color: white;
        }
        button[value="vender"]:hover {
            background-color: #c82333;
        }
        ul {
            list-style: none;
            padding: 10px 20px;
            background-color: #e9ecef;
            border-radius: 4px;
        }
        li {
            padding: 5px 0;
        }
        p {
            background-color: #d4edda;
            color: #155724;
            padding: 15px;
            border-radius: 4px;
            font-weight: bold;
            text-align: center;
        }
    </style>
</head>
<body>
    <div class="header">
        <div>Bienvenido, <b>{{ usuario }}</b></div>
        <div class="header-links">
            <a href="/editar_producto">✏️ Editar Productos</a>
            <a href="/logout">Salir</a>
        </div>
    </div>

    <div class="container">
        <h2>Inventario y Operaciones de Venta</h2>

        <form method="post">
            <input name="ID_Producto" placeholder="ID Producto" required>
            <input name="Cantidad" type="number" value="1" placeholder="Cantidad a vender" min="1">
            <input name="ID_Cliente" value="CLI001" placeholder="ID Cliente">

            <label>Vender desde:</label>
            <select name="Origen">
                <option value="MTY">MTY (Monterrey)</option>
                <option value="GDL">GDL (Guadalajara)</option>
                <option value="CDMX">CDMX (Ciudad de México)</option>
            </select>

            <div class="button-group">
                <button name="accion" value="buscar">🔍 Buscar Stock Global</button>
                <button name="accion" value="vender">💰 Realizar Venta</button>
            </div>
        </form>

        {% if datos %}
        <h3>Stock disponible por Sucursal</h3>
        <ul>
            <li>**MTY**: {{ datos.MTY }}</li>
            <li>**GDL**: {{ datos.GDL }}</li>
            <li>**CDMX**: {{ datos.CDMX }}</li>
        </ul>
        {% endif %}

        {% if mensaje %}<p>{{ mensaje }}</p>{% endif %}
    </div>
</body>
</html>
"""

# =========================
# EDITAR PRODUCTO HTML (DISEÑO MEJORADO)
# =========================
EDITAR_HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Editar Producto</title>
    <style>
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background-color: #f4f7f6;
            color: #333;
            margin: 0;
            padding: 0;
        }
        .container {
            max-width: 600px;
            margin: 50px auto;
            background: #ffffff;
            padding: 30px;
            border-radius: 8px;
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.05);
        }
        h2 {
            color: #007bff;
            border-bottom: 2px solid #007bff;
            padding-bottom: 10px;
            margin-bottom: 30px;
        }
        form input, form select {
            width: calc(100% - 22px);
            padding: 10px;
            margin-bottom: 15px;
            border: 1px solid #ced4da;
            border-radius: 4px;
            box-sizing: border-box;
            display: block;
        }
        .button-group {
            margin-top: 20px;
        }
        button {
            padding: 10px 20px;
            border: none;
            border-radius: 4px;
            cursor: pointer;
            font-size: 15px;
            font-weight: bold;
            margin-right: 15px;
            transition: background-color 0.3s;
        }
        button[value="buscar"] {
            background-color: #ffc107;
            color: #333;
        }
        button[value="buscar"]:hover {
            background-color: #e0a800;
        }
        button[value="guardar"] {
            background-color: #17a2b8;
            color: white;
        }
        button[value="guardar"]:hover {
            background-color: #138496;
        }
        p {
            background-color: #d1ecf1;
            color: #0c5460;
            padding: 15px;
            border-radius: 4px;
            font-weight: bold;
            text-align: center;
            margin-top: 20px;
        }
    </style>
</head>
<body>
    <div class="container">
        <h2>🛠️ Editar o Crear Producto</h2>

        <form method="post">
            <input name="ID_Producto" value="{{ ID_Producto }}" placeholder="ID Producto (Requerido para Buscar/Guardar)" required>
            <input name="Nombre" value="{{ Nombre }}" placeholder="Nombre del Producto">
            <input name="Categoria" value="{{ Categoria }}" placeholder="Categoría">
            <input name="Marca" value="{{ Marca }}" placeholder="Marca">
            <input name="Precio" value="{{ Precio }}" type="number" placeholder="Precio">

            <label>Ubicación del Nodo (para guardar):</label>
            <select name="Nodo">
                <option value="MTY">MTY</option>
                <option value="GDL">GDL</option>
                <option value="CDMX">CDMX</option>
            </select>
            <br>

            <div class="button-group">
                <button name="accion" value="buscar">🔍 Buscar Producto</button>
                <button name="accion" value="guardar">💾 Guardar/Actualizar</button>
            </div>
        </form>

        {% if mensaje %}<p>{{ mensaje }}</p>{% endif %}
        <p style="text-align:center; margin-top: 30px;"><a href="/app">← Volver al Inventario</a></p>
    </div>
</body>
</html>
"""

# =========================
# LOGIN
# =========================
@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        r = requests.post(f"{MTY_URL}/login", json=request.form)
        if r.status_code == 200:
            res = r.json()
            session['usuario'] = res['usuario']
            session['empleado'] = res['ID_Empleado']
            return redirect('/app')
        return render_template_string(LOGIN_HTML, error="Credenciales inválidas")
    return render_template_string(LOGIN_HTML)


# =========================
# APP
# =========================
@app.route('/app', methods=['GET', 'POST'])
def app_principal():
    if 'usuario' not in session:
        return redirect('/')

    datos = mensaje = None

    if request.method == 'POST':
        if request.form['accion'] == 'buscar':
            r = requests.post(
                f"{MTY_URL}/consulta_global",
                json={"ID_Producto": request.form['ID_Producto']}
            )
            datos = r.json()

        if request.form['accion'] == 'vender':
            r = requests.post(
                f"{MTY_URL}/venta_global",
                json={
                    "ID_Producto": request.form['ID_Producto'],
                    "Cantidad": int(request.form['Cantidad']),
                    "ID_Cliente": request.form['ID_Cliente'],
                    "ID_Empleado": session['empleado'],
                    "Origen": request.form['Origen']
                }
            )
            mensaje = r.json().get("status")

    return render_template_string(
        HTML,
        usuario=session['usuario'],
        datos=datos,
        mensaje=mensaje
    )


# =========================
# EDITAR PRODUCTO
# =========================
@app.route('/editar_producto', methods=['GET', 'POST'])
def editar_producto():
    if 'usuario' not in session:
        return redirect('/')

    mensaje = None
    data = {
        "ID_Producto": "",
        "Nombre": "",
        "Categoria": "",
        "Marca": "",
        "Precio": ""
    }

    if request.method == 'POST':
        if request.form['accion'] == 'buscar':
            r = requests.get(f"{MTY_URL}/producto/{request.form['ID_Producto']}")
            if r.status_code == 200:
                data = r.json()
                mensaje = "Producto encontrado. Modifica los campos y haz clic en Guardar."
            else:
                data['ID_Producto'] = request.form['ID_Producto']
                mensaje = "Producto no encontrado. Completa los campos y haz clic en Guardar para crearlo."

        if request.form['accion'] == 'guardar':
            r = requests.post(
                f"{MTY_URL}/editar_producto_distribuido",
                json={
                    "ID_Producto": request.form['ID_Producto'],
                    "Nombre": request.form['Nombre'],
                    "Categoria": request.form['Categoria'],
                    "Marca": request.form['Marca'],
                    "Precio": request.form['Precio'],
                    "Nodo": request.form['Nodo']
                }
            )
            mensaje = r.json().get("status")
            data = {k: request.form.get(k, '') for k in data.keys()}
            data['ID_Producto'] = request.form['ID_Producto']

    return render_template_string(EDITAR_HTML, mensaje=mensaje, **data)


@app.route('/logout')
def logout():
    session.clear()
    return redirect('/')


if __name__ == '__main__':
    app.run(port=5000)
