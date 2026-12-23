#Analyzing Best-selling-books data set to find meaningful connections and learn to 
#analyze a data set. 
books<-read.csv("best-selling-books.csv")

head(books)
View(books)

dim(books)

names(books)

str(books)

summary(books)

colSums(is.na(books))

table(books$Original.language)

language_counts <- table(books$Original.language)
sort(language_counts, decreasing = TRUE)

barplot(sort(language_counts, decreasing = TRUE),
        las = 2,
        cex.names = 0.7,
        main = "Number of Books by Original Language",
        ylab="Number of books",
        col=c('lightblue'))

books[order(books$Approximate.sales.in.millions), ]

head(books$First.published)

year_counts<-table(books$First.published)

head(sort(year_counts, decreasing=TRUE))

top10years<-sort(year_counts,decreasing=TRUE)[1:10]
top10years
names(top10years)

barplot(top10years, las=2, ylab="Number of Books", main="Top 10 Publication Years", col=c("steelblue","seagreen", "salmon"))

str(books$First.published)

plot(books$First.published, books$Approximate.sales.in.millions, xlab="Publication year", ylab="Approximate sales (millions)", main="Books sales by publication year")
summary(books$Approximate.sales.in.millions)
sum(books$Approximate.sales.in.millions==200)

#My top 10 favorite books from this data set.
unique(books$Book)
Mytop10<-c("The Book Thief", "The Shadow of the Wind (La sombra del viento)",
           "The Catcher in the Rye",
           "The Hobbit",  
           "Harry Potter and the Philosopher's Stone",
           "War and Peace (Война и мир)",
           "Harry Potter and the Prisoner of Azkaban",
           "The Godfather",
           "The Divine Comedy (La Divina Commedia)", "A Tale of Two Cities" )

books$Book[books$Book %in% Mytop10]

favorite_rows <- match(Mytop10, books$Book)
favorites_df <- books[favorite_rows, ]
rownames(favorites_df) <- NULL

favorites_df

favorites_df <- books[
  favorite_rows,
  c("Book", "First.published", "Approximate.sales.in.millions")
]

rownames(favorites_df) <- NULL
favorites_df
