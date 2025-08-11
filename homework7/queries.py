
import psycopg2


DB_NAME = "продаж_квитків"
USER = "your_user"
PASSWORD = "your_password"
HOST = "localhost"
PORT = 5432

try:
    conn = psycopg2.connect(
        dbname=DB_NAME,
        host=HOST,
        user=USER,
        password=PASSWORD,
        port=PORT
    )
    cursor = conn.cursor()

   
    cursor.execute("""
        SELECT кв.id, з.назва, к.ім_я, кв.дата_покупки, кв.кількість, з.ціна
        FROM квитки кв
        JOIN заходи з ON кв.id_заходу = з.id
        JOIN користувачі к ON кв.id_користувача = к.id;
    """)
    print("📋 Список квитків:")
    for row in cursor.fetchall():
        print(row)

   
    cursor.execute("""
        SELECT з.id, з.назва, SUM(кв.кількість) AS всього_квитків
        FROM заходи з
        JOIN квитки кв ON з.id = кв.id_заходу
        GROUP BY з.id, з.назва
        HAVING SUM(кв.кількість) > 5;
    """)
    print("\n🔥 Популярні заходи:")
    for row in cursor.fetchall():
        print(row)

    
    cursor.execute("""
        SELECT DISTINCT к.id, к.ім_я, к.email
        FROM користувачі к
        JOIN квитки кв ON к.id = кв.id_користувача
        JOIN заходи з ON кв.id_заходу = з.id
        WHERE з.ціна > 500;
    """)
    print("\n💰 Покупці дорогих квитків:")
    for row in cursor.fetchall():
        print(row)

except psycopg2.Error as e:
    print(f"❌ Помилка при виконанні запитів: {e}")
finally:
    if conn:
        cursor.close()
        conn.close()