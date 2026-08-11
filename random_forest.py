import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score , confusion_matrix
from sklearn.model_selection import train_test_split
import joblib


df=pd.read_csv('data/clean_data.csv')

encoders = {}
for col in ['protocol_type', 'service', 'flag']:
    le = LabelEncoder()
    df[col] = le.fit_transform(df[col])
    encoders[col] = le

X=df.drop('label' , axis=1)
Y=df['label']
feature_columns = list(X.columns)

X_train , X_test , Y_train , Y_test =train_test_split(X ,Y , test_size=0.2 , random_state=42)

model=RandomForestClassifier(n_estimators=100 , random_state=42)
model.fit(X_train , Y_train)

Y_pred=model.predict(X_test)

accuracy=accuracy_score(Y_test , Y_pred)


print(f"Model_Accuracy : {accuracy*100:.2f}%")
print(f"Confusion_Matrix : {confusion_matrix(Y_test , Y_pred)}")

joblib.dump(model , 'model/random_forest_model.pkl')
joblib.dump(encoders, 'model/label_encoders.pkl')
joblib.dump(feature_columns, 'model/feature_columns.pkl')
print("model saved!")
