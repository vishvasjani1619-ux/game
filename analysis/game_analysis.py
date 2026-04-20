import pandas as pd
import sqlite3

conn = sqlite3.connect('../database/games_analytics.db')
query = "SELECT g.game_name, COUNT(DISTINCT e.player_id) AS active_players, IFNULL(SUM(p.amount),0) AS revenue FROM games g LEFT JOIN gameplay_events e ON g.game_id = e.game_id LEFT JOIN purchases p ON g.game_id = p.game_id GROUP BY g.game_name"
df = pd.read_sql(query, conn)
print(df)
