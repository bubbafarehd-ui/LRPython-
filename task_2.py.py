# Данные задачи
disk_capacity_mb = 1.44  # объем дискеты в Мб
pages_per_book = 100  # количество страниц в книге
lines_per_page = 50  # число строк на странице
chars_per_line = 25  # количество символов в строке
bytes_per_char = 4  # байт на символ

# 1. Рассчитаем количество символов в одной книге
chars_per_page = lines_per_page * chars_per_line
total_chars_per_book = chars_per_page * pages_per_book

# 2. Рассчитаем объем одной книги в байтах
book_size_bytes = total_chars_per_book * bytes_per_char

# 3. Переведем объем дискеты из Мб в байты
# 1 Мб = 1024 Кб, 1 Кб = 1024 байт
disk_capacity_bytes = disk_capacity_mb * 1024 * 1024

# 4. Найдем количество книг, которые поместятся на дискете
books_on_disk = disk_capacity_bytes // book_size_bytes

print("Количество книг, помещающихся на дискету:", int(books_on_disk))
