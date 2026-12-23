#Analyzing best-selling-books data set to find meaningful connections and learn to analyze a data set.
import pandas as pd
import matplotlib.pyplot as plt

books=pd.read_csv('best-selling-books.csv')

print(books)

print(books.shape)

print(books.columns)

print(books.dtypes)

print(books.describe(include="all"))

print(books["Original language"].value_counts())

print(books.isna().sum())

language_counts= books["Original language"].value_counts()

language_counts.plot(
    kind="bar",
    figsize=(10, 6),
    color="lightblue",
)

plt.xticks(rotation=90)
plt.title("Number of Books by Original Language")
plt.ylabel("Number of books")
plt.tight_layout()
plt.show()

print(books.sort_values(
    "Approximate sales in millions",
    na_position="last",
)
)

print(books["First published"].head())

year_counts=books["First published"].value_counts()

print(year_counts.sort_values(ascending=False).head())

top10years=year_counts.nlargest(10)
print(top10years)

colors = ["steelblue", "seagreen", "salmon"]
bar_colors = [colors[index % len(colors)] for index in range(len(top10years))]

plt.bar(top10years.index.astype(str), top10years.values, color=bar_colors)
plt.xticks(rotation=90)
plt.ylabel("Number of books")
plt.title("Top 10 Publication Years")
plt.tight_layout()
plt.show()

print(books["First published"].dtype)
print(books["Approximate sales in millions"].dtype)

plt.scatter(books["First published"], books["Approximate sales in millions"],)

plt.xlabel("Publication year")
plt.ylabel("Approximate sales (millions)")
plt.title("Books sales by publication year")
plt.tight_layout()
plt.show()

print(books["Approximate sales in millions"].describe())

print(
    (books["Approximate sales in millions"] == 200)
    .sum()
)

#My top 10 favorite books from this data set.
print(books["Book"].unique())

my_top_10=[
    "The Book Thief",
    "The Shadow of the Wind (La sombra del viento)",
    "The Catcher in the Rye",
    "The Hobbit",
    "Harry Potter and the Philosopher's Stone",
    "War and Peace (Война и мир)",
    "Harry Potter and the Prisoner of Azkaban",
    "The Godfather",
    "The Divine Comedy (La Divina Commedia)",
    "A Tale of Two Cities",
]

print(books.loc[books["Book"].isin(my_top_10), "Book"])

favorite_rows = (
    pd.Index(books["Book"])
    .get_indexer(my_top_10)
)

missing_titles = [
    title
    for title, row in zip(my_top_10, favorite_rows)
    if row == -1
]
print(missing_titles)  

favorites_df = (
    books.iloc[favorite_rows]
    .copy()
    .loc[:, ["Book", "First published", "Approximate sales in millions"]]
)
favorites_df.index = range(len(favorites_df))

print(favorites_df)