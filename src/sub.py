import numpy as np
import pandas as pd
import sqlite3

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

# see if there are null values
print(awardsPlayersData.isnull().sum())
print(coachesData.isnull().sum())
print(playersData.isnull().sum())
print(teamsData.isnull().sum())
print(playersTeamsData.isnull().sum())
print(seriesPostData.isnull().sum())
print(teamsPostData.isnull().sum())


conn = sqlite3.connect('../database/database.db')

teamsData.to_sql('teams', conn, if_exists='replace', index=False)

conn.close()
