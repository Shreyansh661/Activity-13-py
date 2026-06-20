import sqlite3
import pandas

conn = sqlite3.connect('database.db')


table = pandas.read_sql_query("""SELECT * FROM sqlite_master WHERE type='table';""",conn)

print(table)

salesmans = pandas.read_sql_query("""SELECT * FROM salesmans;""",conn)

print(salesmans)

print(salesmans.head())

salesmans.info()

conn.close()