import pandas as pd
import numpy  as np

df = pd.read_excel('Churn_Unclean_Project.xlsx')
print (df.info())
print (df.describe())
print (df.shape)
print (df.isnull().sum())
print (df.duplicated().sum())
df.drop_duplicates(inplace=True)
print (df.duplicated().sum())
print(df.shape)
df.replace(['N/A','NULL','',' '],np.nan,inplace=True)
print (df.isnull().sum())
df=df.apply(lambda x:x.str.strip() if x.dtype=="object" else x)
print (df)
print(df["Subscription_Type"].value_counts())
df["Customer_Name"]=df["Customer_Name"].str.title()
df["State"]=df["State"].str.title()
df["City"]=df["City"].str.title()
df["Subscription_Type"]=df["Subscription_Type"].str.title()
df["Contract_Type"]=df["Contract_Type"].str.title()
print(df["Subscription_Type"].value_counts())
print(df["Churn"].value_counts())
df["Churn"]=df["Churn"].str.title()
print(df["Churn"].value_counts())
print(df["Gender"].value_counts())
df["Gender"]=df["Gender"].str.title()
print(df["Gender"].value_counts())
cols=["Age","Tenure_Months","Monthly_Charges","Total_Charges"]

for c in cols:
    df[c]=pd.to_numeric(df[c],errors="coerce")

df = df[(df['Age']>=18)&(df['Age']<=100)]
print(df['Age'])
print(df.describe())
df = df [(df["Monthly_Charges"]>=0)&(df["Total_Charges"]>=0)]
print(df.describe())
print (df.shape)
df["Last_Interaction_Date"]= pd.to_datetime(df["Last_Interaction_Date"],errors='coerce')
df["Tech_Support"].fillna("No")
df["Payment_Method"].fillna("Unknown")
df["Monthly_Charges"].fillna(df["Monthly_Charges"].mean())
df["Tenure_Months"].fillna(df["Tenure_Months"].mean())
df["Age"] = df["Age"].fillna(df["Age"].mean())
df['Customer_Value']=df["Monthly_Charges"]*df["Tenure_Months"]
print(df.head())
df["Monthly_Revenue"]=df["Monthly_Charges"]
bins =[0,12,24,48,72]
label = labels=["0-12 month","13-24 month","25-48 month","49-72 month"]
df['Tenure_Group']=pd.cut(df["Tenure_Months"],bins=bins,labels=label)
print(df.head())
df["Senior_Flag"]=np.where(df["Age"]>=60,"Senior","Adult")
print(df.head())
df["churn_Flag"]=df["Churn"].map({"Yes":1,"No":0})
print(df.head())
print(df.info)
df["Last_Interaction_Date"]=df["Last_Interaction_Date"].fillna(df["Last_Interaction_Date"].median())
print(df.info())
print(df.describe())
print(df.isnull().sum())
df.to_csv("Churn_Unclean_Project.csv",index=False)

from sqlalchemy import create_engine

engine=create_engine("mysql+pymysql://root:shekhar#007@localhost/churndb")

df.to_sql(
        name="customer_churn",
        con=engine,
        if_exists="replace",
        index=False
)
print (df)