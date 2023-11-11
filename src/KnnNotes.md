
## year:  9
Grid best params
{'feature_selection__k': 15, 'knn__algorithm': 'ball_tree', 'knn__metric': 'chebyshev', 'knn__n_neighbors': 9, 'knn__p': 1, 'knn__weights': 'distance'}
Selected Feature Names: Index(['playoffWins_pastYear', 'o_dreb_pastYear', 'o_reb_pastYear',
       'o_asts_pastYear', 'PostPoints_pastYear', 'PostoRebounds_pastYear',
       'PostdRebounds_pastYear', 'PostAssists_pastYear', 'PostSteals_pastYear',
       'PostBlocks_pastYear', 'PostTurnovers_pastYear', 'PostPF_pastYear',
       'win%_pastYear', 'away%_pastYear', 'conf%_pastYear'],
      dtype='object')
0.7142857142857143
## 

## 

## 

## 


# KNN Defaualt
## YEAR 9
Best K: 9
Best Features: ['playoffWins_pastYear', 'PostPoints_pastYear', 'PostoRebounds_pastYear', 'PostdRebounds_pastYear', 'PostAssists_pastYear', 'PostSteals_pastYear', 'PostTurnovers_pastYear', 'PostPF_pastYear', 'away%_pastYear']
Best Accuracy: 0.8571428571428571

## YEAR 10
Best K: 11
Best Features: ['playoffWins_pastYear', 'PostPoints_pastYear', 'PostoRebounds_pastYear', 'PostdRebounds_pastYear', 'PostAssists_pastYear', 'PostSteals_pastYear', 'PostTurnovers_pastYear', 'PostPF_pastYear', 'win%_pastYear', 'away%_pastYear', 'conf%_pastYear']
Best Accuracy: 0.7692307692307693

## Melhor RESULTADO dos 2 de cima
chosen_params =  ['playoffWins_pastYear', 'PostPoints_pastYear', 'PostoRebounds_pastYear', 'PostdRebounds_pastYear', 'PostAssists_pastYear', 'PostSteals_pastYear', 'PostTurnovers_pastYear', 'PostPF_pastYear', 'win%_pastYear', 'away%_pastYear', 'conf%_pastYear']
Year: 9
Accuracy WITH BEST PARAMETS: 0.7142857142857143
Year: 10
Best Accuracy: 0.7692307692307693


## NEW BEST KNN ACCURACY MÉDIA
chosen_params =  ['playoffWins_pastYear', 'PostPoints_pastYear', 'PostoRebounds_pastYear', 'PostdRebounds_pastYear', 'PostAssists_pastYear', 'PostSteals_pastYear', 'PostTurnovers_pastYear', 'PostPF_pastYear', 'win%_pastYear', 'away%_pastYear', 'conf%_pastYear']
YEAR 10:
Accuracy WITH BEST PARAMETS: 0.7692307692307693
Best Accuracy: 0.6153846153846154
Best Params: {'weights': 'uniform', 'p': 8, 'n_neighbors': 20, 'metric': 'euclidean', 'leaf_size': 100, 'algorithm': 'ball_tree'}
Accuracy WITH BEST PARAMETS FOR YEAR 9: 0.7857142857142857
## 




## 

## 
