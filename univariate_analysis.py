import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
plt.style.use('ggplot')
pd.set_option('display.max_columns', 200)

df = pd.read_csv('data/imports/renewable-energy/renewable-energy.csv')

print(df.columns)

print()

print(df.dtypes)

print()

print("-------------------------------")

print()

print(df['Country'].value_counts())

print()

print("-------------------------------")

print()

print(df['ISO2'].value_counts())

print("-------------------------------")

print()

print(df['CTS_Name'].value_counts())

print()

print("-------------------------------")

print()

print(df['CTS_Full_Descriptor'].value_counts())

print()

print("-------------------------------")

print()

print(df['Indicator'].value_counts())

print()

print("-------------------------------")

print()

print(df['Technology'].value_counts())

print()

print("-------------------------------")

print()

print(df['Energy_Type'].value_counts())

print()

print("-------------------------------")

print()

technology_plot = df['Technology'].value_counts().plot(kind = 'bar')

print(technology_plot)

plt.show()