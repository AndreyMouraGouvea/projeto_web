import streamlit as st
import pandas as pd
import time

st.set_page_config(layout="wide")

df_reviews = pd.read_csv('datasets/customer reviews.csv')
df_top_100_books = pd.read_csv('datasets/Top-100 Trending Books.csv')

#separing for unique values
books = df_top_100_books["book title"].unique()

#st.selectbox
book = st.sidebar.text_input("Book name")
#showing data analysed
df_top_100_books[df_top_100_books["book title"] == book]
df_book = df_top_100_books
st.divider()

#getting data - loading bar
on = st.sidebar.toggle("Select Author")
if on: 
    with st.status("Downloading data...", expanded=True) as status:
        time.sleep(0.5)
        authors = df_top_100_books["author"].unique()
        author = st.sidebar.selectbox("Author", authors)
        
     #showing on the screen
    df_top_100_books[df_top_100_books["author"] == author]
    df_author = df_top_100_books
    
#getting data
#showing
on = st.sidebar.toggle("Select Genre")

if on:
    genres = df_top_100_books["genre"].unique()
    genre = st.sidebar.selectbox("Genre", genres)
    df_top_100_books[df_top_100_books["genre"] == genre]
    df_genre = df_top_100_books


#SHOW SELECT BOOK    
# on = st.sidebar.toggle("Select Book")
# if on: 
    
books = df_top_100_books["book title"].unique()
book = st.sidebar.selectbox("Book name", books)
    #showing data analysed
df_book = df_top_100_books[df_top_100_books["book title"] == book]
df_review = df_reviews[df_reviews["book name"] == book]


    #creating the page data show
book_title = df_book["book title"].iloc[0] #get pos. 0 from object
book_genre = df_book["genre"].iloc[0] #get pos. 0 from object
book_price = f"${df_book["book price"].iloc[0]}" #get pos. 0 from object
book_rating = df_book["rating"].iloc[0] #get pos. 0 from object
book_year = df_book["year of publication"].iloc[0] #get pos. 0 from object

st.title(book_title)
st.subheader(book_genre)
column1, column2, column3 = st.columns(3)
column1.metric("Price", book_price)
column2.metric("Rating", book_rating)
column3.metric("Year of Publication", book_year)
st.divider()

for row in df_review.values:
    message = st.chat_message(f"{row[2]}") #pass as string pos.2 
    message.write(f"**{row[2]}**")
    message.write(row[5])

