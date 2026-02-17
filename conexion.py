import mysql.connector

def conectar():
    try:
        conexion = mysql.connector.connect(
            host="localhost",
            user="oscar",
            password="1234",
            database="provedores_cosco"
        )
        print("✅ Conectado a MySQL")
        return conexion
    except Exception as e:
        print("Error:", e)
        return None



