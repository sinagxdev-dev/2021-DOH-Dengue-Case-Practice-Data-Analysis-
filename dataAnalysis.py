import pandas as pd 
import numpy as num
import plotly.express as px


df = pd.read_csv('2021doh_dengue.csv')
col_name = df.rename(columns={'Region':'Region','Province':'Province','City/Municipality':'City/Municipality','Barangay':'Barangay','Week':'Week','Year':'Year','Cases':'Cases'})
print(df.head(20))