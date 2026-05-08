import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import os  # os 모듈 추가


os.chdir(os.path.dirname(os.path.abspath(__file__)))


df_a = pd.read_json('heart_failure_a.json')
df_b = pd.read_json('heart_failure_b.json')
df = df_a.merge(df_b, on='person_id', how='inner')

dropped_num = (len(df_a) - len(df)) + (len(df_b) - len(df))
st.write(dropped_num)

st.dataframe(df)

fig1 = sns.jointplot(data=df, x='ejection_fraction', y='age', hue='DEATH_EVENT')
st.pyplot(fig1)

fig2, ax2 = plt.subplots()
sns.violinplot(data=df, x='DEATH_EVENT', y='platelets', hue='smoking', split=True, ax=ax2)
st.pyplot(fig2)

fig3, ax3 = plt.subplots()
sns.histplot(data=df, x='time', bins=20, hue='DEATH_EVENT', ax=ax3)
st.pyplot(fig3)