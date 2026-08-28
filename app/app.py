from flask import Flask
import mysql.connector
import os

app = Flask(__name__)


def get_db_connection():
    return mysql.connector.connect(
        host=os.getenv("MYSQL_HOST", "db"),
        user=os.getenv("MYSQL_USER", "root"),
        password=os.getenv("MYSQL_PASSWORD", "root123"),
        database=os.getenv("MYSQL_DATABASE", "hola_mundo")
    )


@app.route("/")
def index():
    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT mensaje FROM mensajes ORDER BY id DESC LIMIT 1"
    )

    result = cursor.fetchone()

    cursor.close()
    connection.close()

    mensaje = result[0] if result else "¡Hola Mundo!"

    return f"""
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Hola Mundo</title>

        <style>
            body {{
                font-family: Arial, sans-serif;
                background: #f2f4f8;
                display: flex;
                justify-content: center;
                align-items: center;
                min-height: 100vh;
                margin: 0;
            }}

            .card {{
                background: white;
                padding: 40px;
                border-radius: 16px;
                box-shadow: 0 8px 25px rgba(0,0,0,0.12);
                text-align: center;
                max-width: 600px;
            }}

            h1 {{
                color: #2563eb;
                font-size: 40px;
            }}

            p {{
                color: #444;
                font-size: 18px;
            }}

            .status {{
                display: inline-block;
                margin-top: 15px;
                padding: 8px 14px;
                background: #dcfce7;
                color: #166534;
                border-radius: 20px;
            }}
        </style>
    </head>

    <body>
        <div class="card">
            <h1>{mensaje}</h1>

            <p>
                Aplicación web creada con Flask,
                MySQL y Docker.
            </p>

            <div class="status">
                ✓ MySQL conectado correctamente
            </div>
        </div>
    </body>
    </html>
    """


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)