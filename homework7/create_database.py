
import psycopg2
from psycopg2 import sql


DB_NAME = "продаж_квитків"
USER = "your_user"
PASSWORD = "your_password"
HOST = "localhost"
PORT = 5432


try:
    conn = psycopg2.connect(
        host=HOST,
        user=USER,
        password=PASSWORD,
        port=PORT
    )
    conn.autocommit = True  
    cursor = conn.cursor()

    
    cursor.execute(sql.SQL("CREATE DATABASE {}").format(sql.Identifier(DB_NAME)))
    print(f" Базу даних '{DB_NAME}' створено успішно!")

except psycopg2.Error as e:
    print(f" Помилка при створенні БД: {e}")
finally:
    if conn:
        cursor.close()
        conn.close()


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
        CREATE TABLE користувачі (
            id SERIAL PRIMARY KEY,
            ім_я VARCHAR(100) NOT NULL,
            email VARCHAR(100) UNIQUE NOT NULL,
            телефон VARCHAR(20)
        );
    """)

  
    cursor.execute("""
        CREATE TABLE заходи (
            id SERIAL PRIMARY KEY,
            назва VARCHAR(200) NOT NULL,
            дата DATE NOT NULL,
            місце VARCHAR(200) NOT NULL,
            ціна DECIMAL(10, 2) NOT NULL
        );
    """)


    cursor.execute("""
        CREATE TABLE квитки (
            id SERIAL PRIMARY KEY,
            id_користувача INTEGER NOT NULL REFERENCES користувачі(id),
            id_заходу INTEGER NOT NULL REFERENCES заходи(id),
            дата_покупки DATE NOT NULL,
            кількість INTEGER NOT NULL DEFAULT 1
        );
    """)

    conn.commit()
    print(" Таблиці створено успішно!")

except psycopg2.Error as e:
    print(f" Помилка при створенні таблиць: {e}")
finally:
    if conn:
        cursor.close()
        conn.close()