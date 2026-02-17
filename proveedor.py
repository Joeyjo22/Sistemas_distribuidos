
from conexion import conectar
import json



#------------SELECCIONAR VALORES (SELECT *)

def select_todo_proveedor():
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("SELECT * FROM Proveedor")
    resultados = cursor.fetchall()

    for fila in resultados:
        print(fila)

    cursor.close()
    conexion.close()
select_todo_proveedor()


# ----------EXPORTAR-----------------
# guardar en json archivos provedores

def exportar_proveedores_json():
    conexion = conectar()

    cursor = conexion.cursor(dictionary=True)

    cursor.execute("SELECT * FROM Proveedor")
    resultados = cursor.fetchall()

    with open("proveedores.json", "w", encoding="utf-8") as archivo:
        json.dump(resultados, archivo, indent=4, ensure_ascii=False)

    print("✅ Archivo proveedores.json creado correctamente")

    cursor.close()

#-------IMPORTAR-------------

def importar_proveedores_json():
    conexion = conectar()
    cursor = conexion.cursor()

    with open("proveedores.json", "r", encoding="utf-8") as archivo:
        datos = json.load(archivo)

    sql = """
        INSERT INTO Proveedor 
        (ID_Proveedor, Nombre_Empresa, RFC, Direccion_Fiscal, Telefono, Correo_Contacto, Terminos_Pago)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """

    for proveedor in datos:
        valores = (
            proveedor["ID_Proveedor"],
            proveedor["Nombre_Empresa"],
            proveedor["RFC"],
            proveedor["Direccion_Fiscal"],
            proveedor["Telefono"],
            proveedor["Correo_Contacto"],
            proveedor["Terminos_Pago"]
        )

        try:
            cursor.execute(sql, valores)
        except:
            print(f"⚠ El proveedor {proveedor['ID_Proveedor']} ya existe.")

    conexion.commit()
    cursor.close()
    conexion.close()

    print("✅ Datos importados correctamente")
#importar_proveedores_json()