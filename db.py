import sqlite3
con = sqlite3.connect("words.db")
cur = con.cursor()

cur.execute("CREATE TABLE IF NOT EXISTS words (word TEXT, synonym TEXT)")
cur.execute("INSERT INTO words VALUES ('happy', 'glad')")
cur.execute("INSERT INTO words VALUES ('Brilliant', 'Shiny')")
cur.execute("INSERT INTO words VALUES ('Beautiful', 'Pretty')")
cur.execute("INSERT INTO words VALUES ('Elegant', 'Stylish')")
cur.execute("INSERT INTO words VALUES ('Friendly', 'Gentle')")



con.commit()
con.close()