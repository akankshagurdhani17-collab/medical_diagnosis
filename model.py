from sklearn.tree import DecisionTreeClassifier
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
from sklearn.preprocessing import LabelEncoder
import pickle

df=pd.read_csv(r"D:\anaconda\medical_diagnosis_1200rows_training.csv")

colm=df.columns
for col in colm:
    n=df[col].isnull().sum()


m=df['Disease'].mode()
df['Disease']=df['Disease'].fillna(m[0])
# print(df['Disease'].isnull().sum())

le=LabelEncoder()

df.FamilyHistory=le.fit_transform(df.FamilyHistory)
df.Smoking=le.fit_transform(df.Smoking)
df.Alcohol=le.fit_transform(df.Alcohol)
df.StressLevel=le.fit_transform(df.StressLevel)
df.Disease=le.fit_transform(df.Disease)

x=df[['Age', 'BP_systolic', 'Cholesterol', 'Weight_kg', 'BMI',
       'BloodSugar', 'FastingSugar', 'ExerciseHours_Week', 'FamilyHistory',
       'Smoking', 'Alcohol', 'StressLevel']]
y=df['Disease']

x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.2,random_state=42)
model=DecisionTreeClassifier()
model.fit(x_train,y_train)
y_pred=model.predict(x_test)
accuracy=accuracy_score(y_test,y_pred)
print('accuracy',accuracy*100)


fh=open('model.pkl','wb')
pickle.dump(model,fh)
fh.close()