from flask import Flask
import pymysql
import os
import time

app = Flask(__name__)

# Parámetros de conexión a la base de datos (vienen de variables de entorno
# definidas en docker-compose.yml)
DB_HOST = os.environ.get("DB_HOST", "db")
DB_USER = os.environ.get("DB_USER", "app_user")
DB_PASSWORD = os.environ.get("DB_PASSWORD", "app_password")
DB_NAME = os.environ.get("DB_NAME", "holamundo_db")


def get_connection():
    """Crea la conexión a MySQL con reintentos, ya que el contenedor de la
    base de datos puede tardar unos segundos en estar listo."""
    intentos = 10
    for i in range(intentos):
        try:
            conn = pymysql.connect(
                host=DB_HOST,
                user=DB_USER,
                password=DB_PASSWORD,
                database=DB_NAME,
                connect_timeout=5,
            )
            return conn
        except Exception as e:
            print(f"Intento {i + 1}/{intentos}: no se pudo conectar a MySQL ({e})")
            time.sleep(3)
    raise Exception("No fue posible conectar a la base de datos MySQL")


def init_db(conn):
    """Crea una tabla simple de visitas y la usa para llevar un contador."""
    with conn.cursor() as cursor:
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS visitas (
                id INT AUTO_INCREMENT PRIMARY KEY,
                fecha DATETIME DEFAULT CURRENT_TIMESTAMP
            )
            """
        )
        conn.commit()


@app.route("/")
def hola_mundo():
    try:
        conn = get_connection()
        init_db(conn)
        with conn.cursor() as cursor:
            cursor.execute("INSERT INTO visitas () VALUES ()")
            conn.commit()
            cursor.execute("SELECT COUNT(*) FROM visitas")
            total_visitas = cursor.fetchone()[0]
        conn.close()

        return f"""
        <html>
            <head><title>Hola Mundo</title></head>
            <body style="font-family: Arial, sans-serif; text-align: center; margin-top: 80px;">
                <h1>¡Hola Mundo!</h1>
                <p>Aplicación web conectada exitosamente a MySQL.</p>
                <p><b>Base de datos:</b> {DB_NAME} en host {DB_HOST}</p>
                <p><b>Total de visitas registradas:</b> {total_visitas}</p>
            </body>
        </html>
        """
    except Exception as e:
        return f"""
        <html>
            <body style="font-family: Arial, sans-serif; text-align: center; margin-top: 80px;">
                <h1>¡Hola Mundo!</h1>
                <p style="color: red;">Error al conectar con la base de datos: {e}</p>
            </body>
        </html>
        """


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
