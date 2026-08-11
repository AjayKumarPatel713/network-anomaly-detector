import pandas as pd

columns=['duration', 'protocol_type', 'service', 'label'] 

df=pd.read_csv('data/kddcup.csv', names=columns)

print(df.shape)

pd.set_option('display.max_columns',10)

print(df.head())

print(df['label'].value_counts())