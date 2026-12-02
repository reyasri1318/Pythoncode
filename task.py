import numpy as np
import pandas as pd

#Task 1

df=pd.read_csv(r"C:\Users\Administrator\Downloads\TitanicDatabase.csv")
# print(df.to_string())

print(df.head(10).to_string())

print(df.tail(5).to_string())

print(df.shape)

print(df.columns)

print(df.info())

print(df.describe().to_string())

#Task 2

df1=df[["Name","Age","Sex"]]
print(df1.to_string())

print(df1.head(20).to_string())

print(df1.iloc[10:25])

df2=df[["PassengerId","Pclass","Survived"]]
print(df2)

df3=df[["Name","Fare"]]
print(df3.head(10).to_string())

#Task 3

df4=df[(df["Sex"]=="male")&(df["Survived"]==0)]
print(df4)

df5=df[(df["Sex"]=="female")&df["Survived"]==1]
print(df5)

df6=df[(df["Survived"]==0)]
print(df6)

df7=df[(df["Survived"]==1)]
print(df7)

df8=df[(df["Age"]>30)]
print(df8)

#Task 4

miss=df.isnull().sum()
print(miss)

age=df["Age"].isnull().sum()
print(age)

dup=df.duplicated().sum()
print(dup)

age=df["Age"].notnull()
print(age)

#Task 5

avg=df["Age"].mean()
print(avg)

ma=df["Fare"].max()
print(ma)

mi=df["Fare"].min()
print(mi)

aver=np.mean(df['Fare'])
print(aver)

sur=[(df["Survived"]==1).sum()]
print(sur)

sur=[(df["Survived"]==1).mean()]
print(sur)

#Task 6

female=df[(df["Sex"]=="female")&(df["Survived"]==1)&(df["Age"]>25)]
print(female)

male=df[(df["Sex"]=="male")&(df["Fare"]>50)&(df["Survived"]==0)]
print(male)
