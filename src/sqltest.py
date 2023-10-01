import sqlite3

conn = sqlite3.connect('../sqlite/database.db')

cursor = conn.cursor()

drop_table_query = '''
    DROP TABLE IF EXISTS merged_players;
'''

drop_table_query2 = '''
    DROP TABLE IF EXISTS merged_teams;
'''

cursor.execute(drop_table_query)
cursor.execute(drop_table_query2)

create_table_query = '''
    CREATE TABLE IF NOT EXISTS merged_players AS
    SELECT * 
    FROM players as p
    LEFT JOIN players_teams as pt ON p.bioID= pt.playerID
    LEFT JOIN awards_players as ap ON p.bioID= ap.playerID AND pt.year= ap.year
'''
cursor.execute(create_table_query)


create_table_query = '''
    CREATE TABLE IF NOT EXISTS merged_teams AS
    SELECT * 
    FROM teams as t
    LEFT JOIN coaches as c ON t.tmID= c.tmID AND t.year= c.year 
    LEFT JOIN teams_post as tp ON t.tmID= tp.tmID AND t.year= tp.year
    LEFT JOIN series_post as sp ON t.year= sp.year AND (t.tmID= sp.tmIDwinner OR t.tmID= sp.tmIDLoser)
    LEFT JOIN merged_players as mp ON t.tmID= mp.tmID AND t.year= mp.year
'''
cursor.execute(create_table_query)

#for result in results:
    #print(result)


conn.close()