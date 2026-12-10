import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('shots_2021-2025.csv')


df = df[df['shotOnEmptyNet'] == 0]

df_playoffs = df[df['isPlayoffGame'] == 1]
df_reg_season = df[df['isPlayoffGame'] == 0]


def prob_by_distance(df, interval_size):
    """
    Creates a small dataframe and plot, showing the chance of scoring on a shot from each distance. 
    Distances binned according to interval_size.
    """

    bins  = [interval_size * i for i in range(int(100 / interval_size + 1))]
    print(bins)

    df_small = df[['shotDistance', 'goal']]

    df_small['distanceIntervals'] = pd.cut(df_small['shotDistance'], bins=bins)


    distance_groups = df_small.groupby(['distanceIntervals'])
    distance_means = distance_groups.mean()
    x = distance_means['shotDistance']
    y = distance_means['goal']

    return x, y


def prob_by_angle(df, interval_size):
    """
    Creates a small dataframe and plot, showing the chance of scoring on a shot from each distance. 
    Distances binned according to interval_size.
    """

    bins  = [interval_size * i for i in range(-90,90,interval_size)]
    print(bins)

    df_small = df[['shotAngle', 'goal']]

    df_small['angleIntervals'] = pd.cut(df_small['shotAngle'], bins=bins)


    distance_groups = df_small.groupby(['angleIntervals'])
    distance_means = distance_groups.mean()
    x = distance_means['shotAngle']
    y = distance_means['goal']

    return x, y


x1, y1 = prob_by_angle(df_playoffs, 5)
x2, y2 = prob_by_angle(df_reg_season, 5)


plt.plot(x1, y1, label='playoffs')
plt.plot(x2, y2, label='regular season')
plt.legend()
plt.grid(True)
plt.title('Goal chance percentage for shots from each angle (bin size = 5)')
plt.xlabel('Angle (degrees)')
plt.ylabel('Chance of goal on a shot')
plt.show()

