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
    INNER JOIN players_teams as pt ON p.bioID= pt.playerID
    LEFT JOIN awards_players as ap ON p.bioID= ap.playerID AND pt.year= ap.year
'''
cursor.execute(create_table_query)


get_table_query = '''
    SELECT * FROM merged_players
'''

merged_players = pd.read_sql_query(get_table_query, conn)

merged_players.info()

# group the columns by team and year and obtain the mean of the points of the players in that team
points= merged_players.groupby(['tmID','year'])['points'].mean()
oRebounds= merged_players.groupby(['tmID','year'])['oRebounds'].mean()
dRebounds=merged_players.groupby(['tmID','year'])['dRebounds'].mean()
assists=merged_players.groupby(['tmID','year'])['assists'].mean()
steals=merged_players.groupby(['tmID','year'])['steals'].mean()
blocks=merged_players.groupby(['tmID','year'])['blocks'].mean()
turnovers=merged_players.groupby(['tmID','year'])['turnovers'].mean()
pf = merged_players.groupby(['tmID','year'])['PF'].mean()
dq = merged_players.groupby(['tmID','year'])['dq'].mean()
# new column fg% and ft% and three% defined as the ratio between the made and attempted shots

merged_players['fg%'] = (merged_players['fgMade']/merged_players['fgAttempted']).fillna(0)
merged_players['ft%'] = (merged_players['ftMade']/merged_players['ftAttempted']).fillna(0)
merged_players['three%'] = (merged_players['threeMade']/merged_players['threeAttempted']).fillna(0)

fg=merged_players.groupby(['tmID','year'])['fg%'].mean()
ft=merged_players.groupby(['tmID','year'])['ft%'].mean()
three=merged_players.groupby(['tmID','year'])['three%'].mean()

# replicate above for POST SEASON
points_post= merged_players.groupby(['tmID','year'])['PostPoints'].mean()
oRebounds_post= merged_players.groupby(['tmID','year'])['PostoRebounds'].mean()
dRebounds_post=merged_players.groupby(['tmID','year'])['PostdRebounds'].mean()
assists_post=merged_players.groupby(['tmID','year'])['PostAssists'].mean()
steals_post=merged_players.groupby(['tmID','year'])['PostSteals'].mean()
blocks_post=merged_players.groupby(['tmID','year'])['PostBlocks'].mean()
turnovers_post=merged_players.groupby(['tmID','year'])['PostTurnovers'].mean()

# new column fg% and ft% and three% defined as the ratio between the made and attempted shots
merged_players['fgPost%'] = (merged_players['PostfgMade']/merged_players['PostfgAttempted']).fillna(0)
merged_players['ftPost%'] = (merged_players['PostftMade']/merged_players['PostftAttempted']).fillna(0)
merged_players['threePost%'] =(merged_players['PostthreeMade']/merged_players['PostthreeAttempted']).fillna(0)

fg_post=merged_players.groupby(['tmID','year'])['fgPost%'].mean()
ft_post=merged_players.groupby(['tmID','year'])['ftPost%'].mean()
three_post=merged_players.groupby(['tmID','year'])['threePost%'].mean()

postPF = merged_players.groupby(['tmID','year'])['PostPF'].mean()
postDQ = merged_players.groupby(['tmID','year'])['PostDQ'].mean()

height = merged_players.groupby(['tmID','year'])['height'].mean()
weight = merged_players.groupby(['tmID','year'])['weight'].mean()

numOfAwards = merged_players.groupby(['tmID','year'])['award'].count()


#join everything into teams table joining on team and year
teamsData = pd.merge(teamsData,points,how='left',on=['tmID','year'])
# teamsData['playersPoints']=points
# do the same for all the other columns
teamsData = pd.merge(teamsData,oRebounds,how='left',on=['tmID','year'])
teamsData = pd.merge(teamsData,dRebounds,how='left',on=['tmID','year'])
teamsData = pd.merge(teamsData,assists,how='left',on=['tmID','year'])
teamsData = pd.merge(teamsData,steals,how='left',on=['tmID','year'])
teamsData = pd.merge(teamsData,blocks,how='left',on=['tmID','year'])
teamsData = pd.merge(teamsData,turnovers,how='left',on=['tmID','year'])
teamsData = pd.merge(teamsData,pf,how='left',on=['tmID','year'])
teamsData = pd.merge(teamsData,dq,how='left',on=['tmID','year'])
teamsData = pd.merge(teamsData,fg,how='left',on=['tmID','year'])
teamsData = pd.merge(teamsData,ft,how='left',on=['tmID','year'])
teamsData = pd.merge(teamsData,three,how='left',on=['tmID','year'])
teamsData = pd.merge(teamsData,points_post,how='left',on=['tmID','year'])
teamsData = pd.merge(teamsData,oRebounds_post,how='left',on=['tmID','year'])
teamsData = pd.merge(teamsData,dRebounds_post,how='left',on=['tmID','year'])
teamsData = pd.merge(teamsData,assists_post,how='left',on=['tmID','year'])
teamsData = pd.merge(teamsData,steals_post,how='left',on=['tmID','year'])
teamsData = pd.merge(teamsData,blocks_post,how='left',on=['tmID','year'])
teamsData = pd.merge(teamsData,turnovers_post,how='left',on=['tmID','year'])
teamsData = pd.merge(teamsData,postPF,how='left',on=['tmID','year'])
teamsData = pd.merge(teamsData,postDQ,how='left',on=['tmID','year'])
teamsData = pd.merge(teamsData,fg_post,how='left',on=['tmID','year'])
teamsData = pd.merge(teamsData,ft_post,how='left',on=['tmID','year'])
teamsData = pd.merge(teamsData,three_post,how='left',on=['tmID','year'])



#print(teamsData[['year','tmID','points']].head(20))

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

print(train_data.info())
# print(train_data['college'].head(20))

# check if there are object type columns

#print(train_data.select_dtypes(include=['object']).columns)

# since there are object type columns, we need to convert them to numeric values

'''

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