import sqlite3

conn = sqlite3.connect("coffee.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS coffee(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    description TEXT,
    votes INTEGER DEFAULT 0,
               rating REAL DEFAULT 0,
    image TEXT
)
""")

cursor.execute("""
INSERT OR IGNORE INTO coffee(id,name,description,votes,rating,image)
VALUES
(1,'Cappuccino','Rich espresso with steamed milk',0,4.8,'https://images.unsplash.com/photo-1509042239860-f550ce710b93'),
(2,'Latte','Creamy milk coffee',0,4.6,'https://images.unsplash.com/photo-1495474472287-4d71bcdd2085'),
(3,'Mocha','Chocolate flavored coffee',0,4.5,'https://images.unsplash.com/photo-1511920170033-f8396924c348'),
(4,'Espresso','Strong black coffee',0,4.9,'https://images.unsplash.com/photo-1510707577719-ae7c14805e3a'),
(5,'Americano','Espresso with hot water',0,4.4,'https://images.unsplash.com/photo-1497636577773-f1231844b336'),
(6,'Macchiato','Espresso topped with milk foam',0,4.7,'https://images.unsplash.com/photo-1461023058943-07fcbe16d735'),
(7,'Flat White','Smooth espresso with velvety milk',0,4.6,'https://images.unsplash.com/photo-1447933601403-0c6688de566e'),
(8,'Cold Brew','Slow brewed cold coffee',0,4.3,'https://images.unsplash.com/photo-1494314671902-399b18174975'),
(9,'Irish Coffee','Coffee with cream',0,4.8,'https://images.unsplash.com/photo-1495474472287-4d71bcdd2085'),
(10,'Affogato','Vanilla ice cream with espresso',0,4.9,'https://images.unsplash.com/photo-1459755486867-b55449bb39ff')
""")
cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE,
    email TEXT UNIQUE,
    password TEXT
)
""")
cursor.execute("""
CREATE TABLE IF NOT EXISTS reviews(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    coffee_id INTEGER,
    username TEXT,
    review TEXT
)
""")

conn.commit()
conn.close()

print("Database Created Successfully")