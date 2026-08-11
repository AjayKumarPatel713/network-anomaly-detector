import pandas as pd
from sklearn.ensemble import IsolationForest
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score

df=pd.read_csv('data/clean_data.csv')

le=LabelEncoder()

df['protocol_type']=le.fit_transform(df['protocol_type'])
df['service']=le.fit_transform(df['service'])
df['flag']=le.fit_transform(df['flag'])


X=df.drop('label' , axis=1)
Y=df['label']

X_train , X_test , Y_train , Y_test =train_test_split(X , Y , test_size=0.2 ,random_state =42)

model=IsolationForest(contamination=0.5 , random_state = 42)
model.fit(X_train)

Y_pred=model.predict(X_test)
print(Y_pred)

Y_pred_binary= [0 if x==1 else 1 for x in Y_pred]
accuracy=accuracy_score(Y_test,Y_pred_binary)
print(f"Model Accuracy : {accuracy*100:.2f}%")