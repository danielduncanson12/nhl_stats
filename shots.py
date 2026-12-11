import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('shots_2021-2025.csv')


df = df[df['shotOnEmptyNet'] == 0]
df = df[df['awayPenalty1TimeLeft'] == 0]
df = df[df['homePenalty1TimeLeft'] == 0]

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
    Creates a small dataframe and plot, showing the chance of scoring on a shot from each angle. 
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


def prob_by_type(df):
    """
    Creates a small dataframe and plot, showing the chance of scoring on a shot for each shot type. 
    Distances binned according to interval_size.
    """


    df_small = df[['shotType', 'goal']]

    type_groups = df_small.groupby(['shotType'])
    type_means = type_groups.mean()
    x = type_means.index
    y = type_means['goal']

    return x, y


def prob_by_time(df, interval_size):
    """
    Creates a small dataframe and plot, showing the chance of scoring on a shot at any time. 
    Distances binned according to interval_size.
    """

    bins  = [i for i in range(0,61,interval_size)]

    df_small = df[['time', 'goal']]
    df_small['time'] = df_small['time'] / 60

    df_small['timeIntervals'] = pd.cut(df_small['time'], bins=bins)


    distance_groups = df_small.groupby(['timeIntervals'])
    distance_means = distance_groups.mean()
    x = distance_means['time']
    y = distance_means['goal']

    return x, y


def prob_by_toi(df, interval_size):
    """
    Creates a small dataframe and plot, showing the chance of scoring on a shot for various times on ice. 
    Distances binned according to interval_size.
    """

    bins  = [i for i in range(0,150,interval_size)]

    toi_cols = ['shooterTimeOnIce', 'shootingTeamAverageTimeOnIce',
                   'defendingTeamAverageTimeOnIce', 'defendingTeamAverageTimeOnIceOfDefencemen', 
                   'defendingTeamAverageTimeOnIceOfForwards']

    df_small = df[toi_cols + ['goal']].copy()

    for toi in toi_cols:
 
        df_small[f'{toi}Interval'] = pd.cut(df_small[toi], bins=bins)

        distance_groups = df_small.groupby(f'{toi}Interval', observed=False)
        distance_means = distance_groups.mean(numeric_only=True)

        x = distance_means[toi]
        y = distance_means['goal']
        plt.plot(x, y, label = f'{toi}')

    plt.grid(True)
    plt.title(f'Goal chance percentage for each TOI (bin size = {interval_size}s)')
    plt.xlabel('TOI')
    plt.ylabel('Chance of goal on a shot')
    plt.legend()
    plt.show()
    
prob_by_toi(df_reg_season, 5)

"""
x1, y1 = prob_by_time(df_playoffs, 5)
x2, y2 = prob_by_time(df_reg_season, 5)

plt.plot(x1, y1, label='Playoffs')
plt.plot(x2, y2, label='Regular Season')
plt.grid(True)
plt.title('Goal chance percentage at each time (bin size = 5 min)')
plt.xlabel('Shot time')
plt.ylabel('Chance of goal on a shot')
plt.legend()
plt.show()

"""
