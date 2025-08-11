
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
        INSERT INTO користувачі (ім_я, email, телефон) VALUES 
        ('Іван Петренко', 'ivan@example.com', '+380501234567'),
        ('Марія Сидоренко', 'maria@example.com', '+380671234568');
    """)


    cursor.execute("""
        INSERT INTO заходи (назва, дата, місце, ціна) VALUES 
        ('Концерт Океану Ельзи', '2023-12-15', 'Палац Спорту', 1200.00),
        ('Вистава "Лісова пісня"', '2023-11-20', 'Театр ім. Франка', 450.00);
    """)


    cursor.execute("""
        INSERT INTO квитки (id_користувача, id_заходу, дата_покупки, кількість) VALUES 
        (1, 1, '2023-10-01', 2),
        (2, 2, '2023-10-02', 1);
    """)

    conn.commit()
    print(" Дані успішно додано!")

except psycopg2.Error as e:
    print(f" Помилка при додаванні даних: {e}")
finally:
    if conn:
        cursor.close()
        conn.close()