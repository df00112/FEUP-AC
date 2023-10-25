features that might matter

number of teams per year influences the algorithms

players_teams:
~~    - "playerID"            - n       ~~
~~    - "year"                - y       ~~
~~    - "stint"               -         ~~
~~    - "tmID"                - y       ~~
~~    - "lgID"                - n       ~~
~~    - "GP"                  - n, games played         ~~
~~    - "GS"                  - n, games started        ~~
~~    - "minutes"             - n?      ~~
~~    - "points"              - y?      ~~
~~    - "oRebounds"           - y       ~~
~~    - "dRebounds"           - y       ~~
~~    - "rebounds"            - n       ~~
~~    - "assists"             - y?      ~~
~~    - "steals"              - y?      ~~
~~    - "blocks"              - y?      ~~
~~    - "turnovers"           - y       ~~
~~    - "PF"                  - Y? PLAYER fouls         ~~
~~    - "fgAttempted"         - y? field goal attempt       ~~
~~    - "fgMade"              - y? %        ~~
~~    - "ftAttempted"         - y? %        ~~
~~    - "ftMade"              - y? %        ~~
~~    - "threeAttempted"      - y? %        ~~
~~    - "threeMade"           - y? %        ~~
~~    - "dq"                  - y, disqualification         ~~
~~    - "PostGP"                    ~~
~~    - "PostGS"        ~~
~~    - "PostMinutes"       ~~
~~    - "PostPoints"        ~~
~~    - "PostoRebounds"         ~~
~~    - "PostdRebounds"         ~~
~~    - "PostRebounds"      ~~
~~    - "PostAssists"       ~~
~~    - "PostSteals"        ~~
~~    - "PostBlocks"        ~~
~~    - "PostTurnovers"         ~~
~~    - "PostPF"        ~~
~~    - "PostfgAttempted"       ~~
~~    - "PostfgMade"        ~~
~~    - "PostftAttempted"       ~~
~~    - "PostftMade"        ~~
~~    - "PostthreeAttempted"        ~~
~~    - "PostthreeMade"         ~~
~~    - "PostDQ" ~~

players:
~~    - "bioID"           - nao interessa, necessario para juntar dados         ~~
~~    - "pos"             - nao interessa       ~~
~~    - "firstseason"     - nao interessa, 0 em todos       ~~
~~    - "lastseason"      - nao interessa, 0 em todos       ~~
~~    - "height"          - nao interessa/media dos jogadores da equipa num ano         ~~
~~    - "weight"          - nao interessa/media dos jogadores da equipa num ano         ~~
~~    - "college"         - n?      ~~
~~    - "collegeOther"    - n?      ~~
~~    - "birthDate"       - nao interessa       ~~
~~    - "deathDate"       - nao interessa ~~


awards_players:        
~~    - "playerID"        - nao interessa, mas necessario para reconhecer awards_players        ~~
~~    - "award"           - contar quantas awards uma equipa teve       ~~
~~    - "year"            - para juncao de dados        ~~
~~    - "lgID"            - para juncao de dados ~~
