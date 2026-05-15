# Пример
# Для каждого файла с расширением .txt выведите
# его имя, количество строк и эти строки
# Пояснение:
# Сначала фильтруются .txt файлы, затем обрабатываются строки в каждом.
# Повторение N222
#1) read() — читает весь файл как одну строку
#2) readline() — читает только одну строку
#3) readlines() — возвращает список всех строк
#4) Перебирает строки в цикле построчно:
    # with open("input.txt", "r") as f:
    #     for line in f:
    #         print(line)
import os
with open("объединено.txt", "w", encoding="utf-8") as out:
    for file in os.listdir():
        if file.endswith(".txt"):
            with open(file, "r", encoding="utf-8") as f:
                a = f.readlines()
                f.seek(0) #Переместить указатель для чтения в начало файла
                b = f.read()
                out.write(f" Файл  {file} состоит из {len(a)} стр. " +"\n" )
                out.write(f" Файл  {file} состоит из {len(b)} симв. " + "\n")
                out.write(f" Его содержимое после readlines(): \n {a} \n")
                out.write(f" Его содержимое после read(): \n {b} \n \n")