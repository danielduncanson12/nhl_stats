import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df = pd.read_csv('all_teams.csv')


df_playoffs = df[df['playoffGame'] == 1]

df1 = df[df['playoffGame'] == 0].copy()
df1 = df1[df1['situation'] == 'all']
df1 = df1.sort_values(['team', 'gameDate'])
df1 = df1[['team', 'season', 'opposingTeam', 'gameDate', 'goalsFor', 'goalsAgainst']]



def streakcounter(df):

    wins_mat = np.zeros((2,30))
    losses_mat = np.zeros((2,30))

    prev_team = 'yap'
    prev_season = 'yapyap'

    for row in df.itertuples():
        team = row.team
        season = row.season
        if team != prev_team or season != prev_season:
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
        prev_season = season


    win_pct = []
    loss_pct = []

    for i in range(30):
        if wins_mat[0][i] > 0:
            win_pct.append(float(np.round(wins_mat[1][i] / wins_mat[0][i], decimals=5)))
        else:
            win_pct.append(np.nan)
        if losses_mat[0][i] > 0:        
            loss_pct.append(float(np.round((losses_mat[1][i] / losses_mat[0][i]), decimals = 5)))
        else:
            loss_pct.append(np.nan)

    
    return win_pct, loss_pct



shuffledwins = []
shuffledlosses = []
for n in range(50):
    df2 = df1.groupby(['team', 'season']).sample(frac = 1)
    winlist, losslist = streakcounter(df2)
    shuffledwins.append(winlist)
    shuffledlosses.append(losslist)

win_pct_avg = []
loss_pct_avg = []
for i in range(30):
    win_pct_avg.append(float(np.round(np.nanmean([row[i] for row in shuffledwins]), decimals=5)))
    loss_pct_avg.append(float(np.round(np.nanmean([row[i] for row in shuffledlosses]), decimals=5)))

print(win_pct_avg)
print(loss_pct_avg)

"""
win_pct = []
loss_pct = []

for i in range(20):
    win_pct.append(float(np.round((wins_mat[1][i] / wins_mat[0][i]), decimals = 5)))
    loss_pct.append(float(np.round((losses_mat[1][i] / losses_mat[0][i]), decimals = 5)))



print(win_pct)
print(loss_pct)
"""

streak_lengths = [_ for _ in range(30)]

plt.plot(streak_lengths, win_pct_avg, label='Winning pct after winning streak')
plt.plot(streak_lengths, loss_pct_avg, label='Losing pct after losing streak')
plt.grid(True)
plt.legend()
plt.xlabel('Streak length')
plt.ylabel('Win/loss percentage')
plt.title('Win/loss pct after x game streaks, game dates shuffled, average of 50 trials')
plt.show()

