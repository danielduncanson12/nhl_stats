import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('shots_2021-2025.csv')




x = df[['shotDistance']]
y = df[['goal']]


#plt.plot(x,y)
#plt.show()
interval_size = 2
bins  = [interval_size * i for i in range(int(100 / interval_size + 1))]
print(bins)

df_small = df[['shotDistance', 'goal']]

df_small['distanceIntervals'] = pd.cut(df_small['shotDistance'], bins=bins)


distance_groups = df_small.groupby(['distanceIntervals'])
distance_means = distance_groups.mean()

plt.plot(distance_means['shotDistance'], distance_means['goal'])
plt.grid(True)
plt.title(f'Goal chance percentage for shots from each distance (bin size = {interval_size})')
plt.xlabel('Distance (ft)')
plt.ylabel('Chance of goal on a shot')
plt.show()



