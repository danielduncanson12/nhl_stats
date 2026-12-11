import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df = pd.read_csv('all_teams.csv')


df_playoffs = df[df['playoffGame'] == 1]

df1 = df[df['playoffGame'] == 0].copy()
df1 = df1[df1['situation'] == 'all']
df1 = df1.sort_values(['team', 'gameDate'])
df1 = df1[['team', 'opposingTeam', 'gameDate', 'goalsFor', 'goalsAgainst']]

wins_mat = np.zeros((2,20))
losses_mat = np.zeros((2,20))


prev_team = 'yap'
for row in df1.itertuples():
    team = row.team
    if team != prev_team:
        win_streak = 0
        loss_streak = 0

    wins_mat[0][win_streak] += 1
    losses_mat[0][loss_streak] += 1

    if row.goalsFor > row.goalsAgainst:
        wins_mat[1][win_streak] += 1
        win_streak += 1
        loss_streak = 0

    if row.goalsFor < row.goalsAgainst:
        losses_mat[1][loss_streak] += 1
        win_streak = 0
        loss_streak += 1
        
    prev_team = team

       
print(wins_mat)
print(losses_mat)
win_pct = []
loss_pct = []

for i in range(20):
    win_pct.append(wins_mat[1][i] / wins_mat[0][i])
    loss_pct.append(losses_mat[1][i] / losses_mat[0][i])


streak_lengths = [_ for _ in range(20)]

plt.plot(streak_lengths, win_pct, label='Winning pct after winning streak')
plt.plot(streak_lengths, loss_pct, label='Losing pct after losing streak')
plt.grid(True)
plt.legend()
plt.xlabel('Streak length')
plt.ylabel('Win percentage')
plt.title('Winning/losing percentages after x-game winning and losing streaks')
plt.show()