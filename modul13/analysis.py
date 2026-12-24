import pandas as pd
import numpy as np
#e lexon ne cs qikjo read
df=pd.read_csv('avgIQpercountry (1).csv',index_col='Rank')
print(df.head())
print(df['Country'])
print(df.info())
print(df[df['HDI (2021)'].isna()])

#per mos me qit null ntabela kur i marrum files diku tgatshme
print('-----------------------------------------------')
print(df.sample(7))
print(df['Continent'].unique())
print(df[df['Continent']=='Central America'])
print(df[df['Continent']=='Africa'])
africa_df=df[df['Continent']=='Africa']
#africa_df.to_csv('./africa_country_details.csv')
#to csv e qet qata qe po dojna na ne csv




africa_df['Population - 2023']=africa_df['Population - 2023'].astype('float64')
print(africa_df['Population - 2023'].mean())



clever=df[df['Average IQ']>85]
#clever.to_csv('./clever.csv')

print(clever.groupby('Continent').size().sort_values(ascendig=False))


#ascending= false i renis prje at madhes dei tema e vogla
#e true e renis prej mat vogla deri ma tmdhaja


print(df.duplicated().sum())

df.drop_duplicates(keep='first',inplace=True)
print(f'duplicate safter dropping',df.duplicated().sum())



print(df[['Average IQ','Literacy Race','Noel Prices','Mean years of schooling - 2021', 'Population - 2023']].corr())
