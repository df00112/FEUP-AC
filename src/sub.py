import numpy as np
import pandas as pd
import sqlite3
from sklearn.preprocessing import LabelEncoder
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.neural_network import MLPClassifier
from sklearn.ensemble import HistGradientBoostingClassifier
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

# Changing Tables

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

# turning the columns 'firstRound', 'semis' and 'finals' into one column
def calculate_wins(row):
    if row['finals'] == 'W' :
        return 3
    elif row['finals'] == 'L':
        return 2
    elif row['semis'] == 'L':
        return 1
    elif row['firstRound'] == 'L':
        return 0
    return -1
    
teamsData.insert(9, 'playoffWins', teamsData.apply(calculate_wins, axis=1))
teamsData.drop(['firstRound'], axis=1, inplace=True)
teamsData.drop(['semis'], axis=1, inplace=True)
teamsData.drop(['finals'], axis=1, inplace=True)

# Filling the null values in the columns 'tpW' ,'tpL','spW' and 'spL' with -1
#teamsData['tpW'].fillna(-1, inplace=True)
#teamsData['tpL'].fillna(-1, inplace=True)
#teamsData['spW'].fillna(-1, inplace=True)
#teamsData['spL'].fillna(-1, inplace=True)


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

# Filling the null values in the columns 'tpW' ,'tpL','spW' and 'spL' with -1 to indicate that we don't have the info for that player
update_table_query = '''
    update merged_Teams set tpW=-1,tpL = -1,spW=-1,spL=-1 where tpL is NULL AND tpW is NULL AND spW is NULL AND spL is NULL ; 
'''

cursor.execute(update_table_query)
conn.commit()
get_table_query = '''
    SELECT * FROM merged_teams
'''
train_data = pd.read_sql_query(get_table_query, conn)

conn.close()

#print(train_data.info())
#print(train_data['college'].head(20))

# check if there are object type columns

#print(train_data.select_dtypes(include=['object']).columns)

# since there are object type columns, we need to convert them to numeric values



le = LabelEncoder()

objList = train_data.select_dtypes(include=['object']).columns

for feat in objList:
    train_data[feat] = le.fit_transform(train_data[feat].astype(str))

#print(df.select_dtypes(include=['object']).columns)

#print(train_data['round'].head(20))

input_names=list(train_data.columns)

""" 
input_data=train_data[train_data['year']<=8]

input_data.remove('playoff')
 """


for i in range(4,10):
    x_train = train_data[train_data['year']<=i]
    y_train = x_train['playoff']

    x_train.drop('playoff',axis=1)

    x_test = train_data[train_data['year']==i+1]
    y_test = x_test['playoff']
    x_test.drop('playoff',axis=1)

    clf= DecisionTreeClassifier(criterion='entropy', min_weight_fraction_leaf=0.01)


    clf.fit(x_train, y_train)

    predictions = clf.predict(x_test)
    print("MODEL - Dtree")
    print("year: ",i+1)
    print(accuracy_score(y_test,predictions)) 
    #print("Importance features")
    #print(pd.DataFrame(clf.feature_importances_,index=x_train.columns).sort_values(0,ascending=False).head(10))


    rc = HistGradientBoostingClassifier(learning_rate=1)
    rc.fit(x_train, y_train)
    predictions = rc.predict(x_test)
    print("MODEL gradient boost")
    print(accuracy_score(y_test,predictions))
   

'''
(training_inputs,
 testing_inputs,
 training_classes,
 testing_classes) = train_test_split(all_inputs, all_labels, test_size=0.25, random_state=1)
'''


'''
equipa e ano - keys essenciais
jogador nao e mt relevante, mas as estatisticas das equipas
modelos e valores -1
'''