import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
plt.style.use('ggplot')
pd.set_option('display.max_columns', 200)

df = pd.read_csv('Data/imports/renewable-energy/renewable-energy.csv')

print(df.shape)

print(df.head(100))

print(df.columns)

print(df.dtypes)

print(df.describe())