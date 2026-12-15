import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import curve_fit

df = pd.read_csv('all_teams.csv')


df_playoffs = df[df['playoffGame'] == 1]

df1 = df[df['playoffGame'] == 0].copy()
df1 = df1[df1['situation'] == 'all']
df1 = df1.sort_values(['team', 'gameDate'])
df1 = df1[['team', 'season', 'xGoalsPercentage', 'opposingTeam', 'gameDate', 'goalsFor', 'goalsAgainst']]

biglist = []
total_goals = df1['goalsFor'] + df1['goalsAgainst']
valid_totals = df1[total_goals > 0].copy()

y = valid_totals['goalsFor'] / (valid_totals['goalsFor'] + valid_totals['goalsAgainst'])
x = valid_totals['xGoalsPercentage']



def r2(y_real, y_pred):
    y_mean = np.mean(y_real)
    ss_res = np.sum((y_real - y_pred) ** 2)
    ss_tot = np.sum((y_real - y_mean) ** 2)
    return float(1 - (ss_res/ss_tot))


def rmse(y_real, y_pred):
    return float(np.sqrt(np.mean((y_real - y_pred) ** 2)))


slope, intercept = np.polyfit(x, y, deg=1)
y_lin = intercept + slope * x

c2, c1, c0 = np.polyfit(x, y, deg=2)
y_quad = c0 + c1 * x + c2 * (x**2)


def logistic(x, a, b):
    return 1.0 / (1.0 + np.exp(-(a + b * x)))

popt, _ = curve_fit(logistic, x, y)
y_log = logistic(x, *popt)



# Dependence metrics
pearson_r = np.corrcoef(x, y)[0, 1]

for name, y_pred in [('Linear', y_lin), ('Quadratic', y_quad), ('Logistic', y_log)]:
    print(f'{name:10s} | R^2: {r2(y, y_pred):.14f} | RMSE: {rmse(y, y_pred):.14f}')

print(f'Pearson r: {pearson_r:.4f} (r^2 = {pearson_r**2:.4f})')
print(f'Linear params: intercept={intercept:.4f}, slope={slope:.4f}')
print(c2, c1, c0)