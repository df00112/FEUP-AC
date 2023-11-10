# RANDOM

# First try
Random best params
{'algorithm': 'ball_tree', 'n_neighbors': 64, 'weights': 'distance'}
Year=9
Random accuracy
0.6428571428571429
Random best params
{'algorithm': 'ball_tree', 'n_neighbors': 64, 'weights': 'distance'}
Year=10
Random accuracy
0.6153846153846154

# Second try
Random best params
{'algorithm': 'kd_tree', 'n_neighbors': 42, 'weights': 'distance'}
Year=9
Random accuracy
0.6428571428571429
Random best params
{'algorithm': 'ball_tree', 'n_neighbors': 64, 'weights': 'distance'}
Year=10
Random accuracy
0.6153846153846154

# Third try
year:  9
Random best params
{'algorithm': 'brute', 'n_neighbors': 42, 'weights': 'distance'}
Random accuracy
0.6428571428571429
year:  10
Random best params
{'algorithm': 'brute', 'n_neighbors': 52, 'weights': 'uniform'}
Random accuracy
0.6153846153846154


# QUarta
year:  9
Random best params
{'algorithm': 'kd_tree', 'n_neighbors': 1, 'weights': 'uniform'}
Random accuracy
0.6428571428571429
year:  10
Random best params
{'algorithm': 'brute', 'n_neighbors': 3, 'weights': 'distance'}
Random accuracy
0.5384615384615384

# Quinta
year:  9
Random best params
{'weights': 'uniform', 'n_neighbors': 3, 'algorithm': 'auto'}
Random accuracy
0.8571428571428571
year:  10
Random best params
{'weights': 'distance', 'n_neighbors': 3, 'algorithm': 'auto'}
Random accuracy
0.5384615384615384


# Sexta
year:  9
Random best params
{'weights': 'uniform', 'n_neighbors': 3, 'algorithm': 'auto'}
Random accuracy
0.8571428571428571
year:  10
Random best params
{'weights': 'uniform', 'n_neighbors': 3, 'algorithm': 'auto'}
Random accuracy
0.5384615384615384
~


# GRID

##
year:  9
Grid best params
{'algorithm': 'auto', 'n_neighbors': 5, 'weights': 'uniform'}
Grid accuracy
0.7857142857142857
year:  10
Grid best params
{'algorithm': 'auto', 'n_neighbors': 5, 'weights': 'distance'}
Grid accuracy
0.6153846153846154

##
year:  9
Grid best params
{'algorithm': 'auto', 'n_neighbors': 56, 'weights': 'uniform'}
Grid accuracy
0.5714285714285714
year:  10
Grid best params
{'algorithm': 'auto', 'n_neighbors': 5, 'weights': 'distance'}
Grid accuracy
0.6153846153846154

##
year:  9
Grid best params
{'algorithm': 'auto', 'n_neighbors': 31, 'weights': 'distance'}
Grid accuracy
0.6428571428571429
year:  10
Grid best params
{'algorithm': 'auto', 'n_neighbors': 5, 'weights': 'distance'}
Grid accuracy
0.6153846153846154

##
year:  9
Grid best params
{'algorithm': 'auto', 'n_neighbors': 22, 'weights': 'uniform'}
Grid accuracy
0.5714285714285714
year:  10
Grid best params
{'algorithm': 'auto', 'n_neighbors': 22, 'weights': 'distance'}
Grid accuracy
0.6153846153846154


##
year:  9
Grid best params
{'algorithm': 'auto', 'leaf_size': 73, 'metric': 'chebyshev', 'n_neighbors': 5, 'p': 1, 'weights': 'uniform'}
Grid accuracy
0.8571428571428571
year:  10
Grid best params
{'algorithm': 'auto', 'leaf_size': 73, 'metric': 'minkowski', 'n_neighbors': 5, 'p': 1.5, 'weights': 'distance'}
Grid accuracy
0.6153846153846154

##
MODEL knn
year:  10
Grid best params
{'algorithm': 'auto', 'leaf_size': 68, 'metric': 'minkowski', 'n_neighbors': 9, 'p': 5, 'weights': 'distance'}
Grid accuracy
0.6923076923076923

##
year:  10
Grid best params
{'algorithm': 'auto', 'leaf_size': 12, 'metric': 'minkowski', 'n_neighbors': 9, 'p': 5, 'weights': 'distance'}
Grid accuracy
0.6923076923076923

##
MODEL knn
year:  10
Grid best params
{'algorithm': 'auto', 'leaf_size': 77, 'metric': 'minkowski', 'n_neighbors': 9, 'p': 5, 'weights': 'distance'}
Grid accuracy
0.6923076923076923

##
MODEL knn
year:  10
Grid best params
{'algorithm': 'auto', 'leaf_size': 10, 'metric': 'minkowski', 'n_neighbors': 9, 'p': 5, 'weights': 'distance'}
Grid accuracy
0.6923076923076923



# ADAM

##
Random best params
{'activation': 'relu', 'alpha': 0.7072114131472232, 'beta_1': 0.46225890010208287, 'beta_2': 0.0265875439832727, 'early_stopping': True, 'epsilon': 2.3102018878452947e-09, 'hidden_layer_sizes': 11, 'learning_rate_init': 0.012229467525390598, 'max_iter': 1000, 'n_iter_no_change': 100, 'solver': 'adam'}
Random accuracy
0.6153846153846154

##
Random best params
{'activation': 'relu', 'alpha': 0.7072114131472232, 'beta_1': 0.46225890010208287, 'beta_2': 0.0265875439832727, 'early_stopping': True, 'epsilon': 2.3102018878452947e-09, 'hidden_layer_sizes': 9, 'learning_rate_init': 0.012229467525390598, 'max_iter': 1000, 'n_iter_no_change': 100, 'solver': 'adam'}
Random accuracy
0.46153846153846156



##
Random best params
{'activation': 'relu', 'alpha': 0.025207959530489182, 'beta_1': 0.36155430052619303, 'beta_2': 0.17455373320742623, 'early_stopping': True, 'epsilon': 7.342626543103222e-08, 'hidden_layer_sizes': 80, 'learning_rate_init': 0.37941763991827915, 'max_iter': 1000, 'n_iter_no_change': 100, 'solver': 'adam'}
Random accuracy
0.6153846153846154

##
Random best params
{'activation': 'relu', 'alpha': 9.853225172032552e-05, 'beta_1': 0.14721156283824446, 'beta_2': 0.5957439284389197, 'early_stopping': True, 'epsilon': 7.061953034236642e-08, 'hidden_layer_sizes': 68, 'learning_rate_init': 0.9017737913320416, 'max_iter': 1000, 'n_iter_no_change': 100, 'solver': 'adam'}
Random accuracy
0.6153846153846154