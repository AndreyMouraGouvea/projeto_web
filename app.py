import streamlit as st
import pandas as pd
import plotly.express as px

#kaggle - database
#streamlit run app.py
#https://docs.streamlit.io/

# st
st.set_page_config(layout="wide")

df_reviews = pd.read_csv('datasets/customer reviews.csv')
df_top_100_books = pd.read_csv('datasets/Top-100 Trending Books.csv')

#df_top_100_books[df_top_100_books["book price"] < 50]

price_max = df_top_100_books["book price"].max()
price_min = df_top_100_books["book price"].min()

price_max = st.sidebar.slider("Price Range", price_min, price_max, 25.00)
df_books = df_top_100_books[df_top_100_books["book price"]<=price_max]
df_books


df_books["year of publication"].value_counts()

#plotly - graphics

figure = px.bar(df_books["year of publication"].value_counts())
figure2 = px.histogram(df_books["book price"])

#separe the page in 2 columns

column1, column2= st.columns(2) 
column1.plotly_chart(figure)
column2.plotly_chart(figure2)




