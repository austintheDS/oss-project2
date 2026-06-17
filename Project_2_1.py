import pandas as pd

data = pd.read_csv('2019_kbo_for_kaggle_v2.csv')

for y in range(2015, 2019):
    temp = data[data['year'] == y]
    print('\nYear:', y)

    print('\ntop 10 players in hits')
    print(temp.sort_values('H', ascending=False).head(10)[['batter_name', 'H']])

    print('\ntop 10 players in batting average')
    print(temp.sort_values('avg', ascending=False).head(10)[['batter_name', 'avg']])

    print('\ntop 10 players in homerun')
    print(temp.sort_values('HR', ascending=False).head(10)[['batter_name', 'HR']])

    print('\ntop 10 players in on-base percentage')
    print(temp.sort_values('OBP', ascending=False).head(10)[['batter_name', 'OBP']])

data_2018 = data[data['year'] == 2018]
pos_list = ['포수', '1루수', '2루수', '3루수', '유격수', '좌익수', '중견수', '우익수']

print('\n2018 highest war by position')

for p in pos_list:
    pos_data = data_2018[data_2018['cp'] == p]
    result = pos_data.loc[pos_data['war'].idxmax()]
    print(p, result['batter_name'], result['war'])

cols = ['R', 'H', 'HR', 'RBI', 'SB', 'war', 'avg', 'OBP', 'SLG']
corr = data[cols + ['salary']].corr()['salary'].drop('salary')

print('\ncorrelation with salary')
print(corr)

answer = corr.abs().idxmax()
print('\nhighest:', answer, corr[answer])