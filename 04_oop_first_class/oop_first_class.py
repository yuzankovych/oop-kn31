class BookCard:
    total_books = 0

    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages
        BookCard.total_books += 1

    @property
    def short_info(self):
        return f"{self.author} - {self.title}"

    def is_long(self):
        return self.pages >= 300

    def save_to_file(self, filename="books.txt"):
        with open(filename, "a", encoding="utf-8") as f:
            f.write(f"{self.title} | {self.author} | {self.pages} стор.\n")

    def __str__(self):
        return f"Книга: {self.title}, автор: {self.author}, {self.pages} стор."


# Очищаємо файл перед новим запуском
with open("books.txt", "w", encoding="utf-8") as f:
    f.write("Список книг (Юра Занкович, КН-31)\n")

books = [
    BookCard("Кобзар", "Тарас Шевченко", 420),
    BookCard("Python для всіх", "Чарльз Северанс", 250),
    BookCard("Комп'ютерні мережі", "Ендрю Таненбаум", 960),
]

for book in books:
    book.save_to_file()
    print(book)
    print(f"Коротко: {book.short_info} | Об'ємна: {book.is_long()}")

print(f"\nУсього створено об'єктів: {BookCard.total_books}")
