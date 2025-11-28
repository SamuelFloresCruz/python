import psycopg2

try:
    conexion = psycopg2.connect(
        host="localhost",
        database="Sistema_clinico",
        user="postgres",
        password="FLORES67"  9
    )

    print("✅ Conexión exitosa a PostgreSQL")

    cursor = conexion.cursor()
    cursor.execute("SELECT table_name FROM information_schema.tables WHERE table_schema = 'public';")
    tablas = cursor.fetchall()
    
    print("📋 Tablas:")
    for t in tablas:
        print("   -", str(t[0]))

    cursor.close()

except Exception as e:
    print("⚠️ Error en la conexión:", e)

finally:
    if 'conexion' in locals() and conexion:
        conexion.close()
