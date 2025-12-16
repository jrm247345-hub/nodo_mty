import mysql.connector

# --- CREDENCIALES LOCALES DE MTY (Usuario Seguro) ---
# Usamos el usuario seguro 'dev_usr' que creamos en PHPMyAdmin.
DB_HOST = 'localhost'
DB_USER = 'dev_usr' 
DB_PASSWORD = 'dev_pass_flask' # CLAVE DEFINIDA EN PHPMyAdmin
DB_NAME = 'db_mty' 

def get_connection():
    try:
        conn = mysql.connector.connect(
            host=DB_HOST,
            user=DB_USER,
            password=DB_PASSWORD,
            database=DB_NAME
        )
        return conn
    except mysql.connector.Error as err:
        print(f"Error al conectar a la DB {DB_NAME}: {err}")
        return None