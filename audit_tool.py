import pandas as pd

df = pd.read_csv('users.csv')
print('Total users:', len(df))

if 'last_login_days' in df.columns:
    dormant = df[df['last_login_days'] > 90]
    print('Dormant accounts:', len(dormant))
