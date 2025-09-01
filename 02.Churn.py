import pandas as pd
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression

label_encoder = LabelEncoder()
df = pd.read_csv("Churn.csv")

columns_to_keep= ["gender",  "SeniorCitizen", "Partner", "Dependents","tenure","PhoneService","MultipleLines", "Contract", "TotalCharges", "Churn"]

df = df[columns_to_keep]

categorical_cols =["gender", "Partner", "Dependents","PhoneService","MultipleLines", "Contract", "Churn"]

for col in categorical_cols:
    df[col]= label_encoder.fit_transform(df[col])



# Now split the columns for testing and training

X = df.drop('Churn', axis=1)
Y = df['Churn']

x_train,x_test,y_train,y_test = train_test_split(X,Y, test_size=0.2, random_state=42)

x_train['TotalCharges']= pd.to_numeric(x_train['TotalCharges'], errors="coerce")
x_test['TotalCharges'] = pd.to_numeric(x_test['TotalCharges'], errors="coerce")
x_train['TotalCharges']=  x_train['TotalCharges'].fillna(0).astype('int')
x_test['TotalCharges']=  x_test['TotalCharges'].fillna(0).astype('int')

# applying features scaling 

scaler = StandardScaler()

x_train = scaler.fit_transform(x_train)
x_test = scaler.fit_transform(x_test)


# adding logistic regression and trian our modle now

lg = LogisticRegression()
lg.fit(x_train,y_train)

y_predict = lg.predict(x_test)


print(y_predict)

