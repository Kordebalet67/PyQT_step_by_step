import pandas as pd

lis = []
df = pd.read_csv('dateText.csv', index_col='Date')
allText = df.loc[9]
a = allText['Text']
for i in range(0, len(a)):
    print(a[i])
# print(a[0])
# print(lis)