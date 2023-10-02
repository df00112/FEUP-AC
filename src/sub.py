import numpy as np
import pandas as pd
import sqlite3

# data import

awardsPlayersPath="../datasets/awards_players.csv"
coachesPath="../datasets/coaches.csv"
playersPath="../datasets/players.csv"
teamsPath="../datasets/teams.csv"
playersTeamsPath="../datasets/players_teams.csv"
seriesPostPath="../datasets/series_post.csv"
teamsPostPath="../datasets/teams_post.csv"

awardsPlayersData=pd.read_csv(awardsPlayersPath)
coachesData=pd.read_csv(coachesPath)
playersData=pd.read_csv(playersPath)
teamsData=pd.read_csv(teamsPath) # main data
playersTeamsData=pd.read_csv(playersTeamsPath)
seriesPostData=pd.read_csv(seriesPostPath)
teamsPostData=pd.read_csv(teamsPostPath)

# rename a column in playersTeamsData
playersTeamsData.rename(columns={'stint':'playerstint'}, inplace=True)
playersTeamsData.rename(columns={'GP':'playersGP'}, inplace=True)
'''
# see if there are null values
print(awardsPlayersData.isnull().sum())
print(coachesData.isnull().sum())
print(playersData.isnull().sum())
print(teamsData.isnull().sum())
print(playersTeamsData.isnull().sum())
print(seriesPostData.isnull().sum())
print(teamsPostData.isnull().sum())

print("\n\n\n")

print(awardsPlayersData.isna().sum())
print(coachesData.isna().sum())
print(playersData.isna().sum())
print(teamsData.isna().sum())
print(playersTeamsData.isna().sum())
print(seriesPostData.isna().sum())
print(teamsPostData.isna().sum())

print("\n\n\n")
'''

# Deleting columns 

# we removed these columns because they didn't have any data
playersData.drop(['firstseason','lastseason'], axis=1, inplace=True)
teamsData.drop(["seeded","divID","tmORB","tmDRB","tmTRB","opptmORB","opptmDRB","opptmTRB"], axis=1, inplace=True)

# we removed the lgID columns because they were all the same value in all of the tables
playersTeamsData.drop(['lgID'], axis=1, inplace=True)
coachesData.drop(['lgID'], axis=1, inplace=True)
awardsPlayersData.drop(['lgID'], axis=1, inplace=True)
teamsData.drop(['lgID'], axis=1, inplace=True)
seriesPostData.drop(['lgIDWinner','lgIDLoser'], axis=1, inplace=True)
teamsPostData.drop(['lgID'], axis=1, inplace=True)



conn = sqlite3.connect('../sqlite/database.db')
# Tranfer data to sqlite
teamsData.to_sql('teams', conn, if_exists='replace', index=False)
playersData.to_sql('players', conn, if_exists='replace', index=False)
coachesData.to_sql('coaches', conn, if_exists='replace', index=False)
playersTeamsData.to_sql('players_teams', conn, if_exists='replace', index=False)
awardsPlayersData.to_sql('awards_players', conn, if_exists='replace', index=False)
seriesPostData.to_sql('series_post', conn, if_exists='replace', index=False)
teamsPostData.to_sql('teams_post', conn, if_exists='replace', index=False)


cursor = conn.cursor()

drop_table_query = '''
    DROP TABLE IF EXISTS merged_players;
'''

drop_table_query2 = '''
    DROP TABLE IF EXISTS merged_teams;
'''

cursor.execute(drop_table_query)
cursor.execute(drop_table_query2)

# Creating tables to make it easier to work with the data
create_table_query = '''
    CREATE TABLE IF NOT EXISTS merged_players AS
    SELECT p.pos, p.height, p.weight, p.college, p.collegeOther, p.birthDate, p.deathDate, pt.*, ap.award
    FROM players as p
    LEFT JOIN players_teams as pt ON p.bioID= pt.playerID
    LEFT JOIN awards_players as ap ON p.bioID= ap.playerID AND pt.year= ap.year
'''
cursor.execute(create_table_query)


create_table_query = '''
    CREATE TABLE IF NOT EXISTS merged_teams AS
    SELECT t.*,
    c.coachID,c.stint as cStint,c.won as cWon,c.lost as cLost,c.post_wins,c.post_losses,
    tp.W AS tpW,
    tp.L AS tpL,
    sp.round,sp.series,sp.tmIdWinner,sp.tmIdLoser,sp.W as spW,sp.L as spL,
    mp.*
    FROM teams as t
    LEFT JOIN coaches as c ON t.tmID= c.tmID AND t.year= c.year 
    LEFT JOIN teams_post as tp ON t.tmID= tp.tmID AND t.year= tp.year
    LEFT JOIN series_post as sp ON t.year= sp.year AND (t.tmID= sp.tmIDwinner OR t.tmID= sp.tmIDLoser)
    LEFT JOIN merged_players as mp ON t.tmID= mp.tmID AND t.year= mp.year
'''
cursor.execute(create_table_query)

drop_column_query = '''
    ALTER TABLE merged_teams
    DROP COLUMN 'year:1';
'''
cursor.execute(drop_column_query)

drop_column_query = '''
    ALTER TABLE merged_teams
    DROP COLUMN 'tmID:1';
'''
cursor.execute(drop_column_query)

get_table_query = '''
    SELECT * FROM merged_teams
'''
df = pd.read_sql_query(get_table_query, conn)

conn.close()

print(df.info())


# check if there are object type columns

print(df.select_dtypes(include=['object']).columns)

# since there are object type columns, we need to convert them to numeric values

from sklearn.preprocessing import LabelEncoder

le = LabelEncoder()

objList = df.select_dtypes(include=['object']).columns

for feat in objList:
    df[feat] = le.fit_transform(df[feat].astype(str))

print(df.select_dtypes(include=['object']).columns)

print(df['tmID'].head(50))
