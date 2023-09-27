import sqlite3

conn = sqlite3.connect('database/database.db')

cursor = conn.cursor()

create_table_query = '''
    SELECT COUNT(*) FROM teams WHERE year = 9
'''
cursor.execute(create_table_query)

results = cursor.fetchall()
print(results)