from abc import abstractmethod, ABC
import pickle

all_books = []
all_users = []


def check_for_input():
    while True:
        text = input("Вводите: ")
        if len(text) != 0:
            return text
        else:
            print("Вы ничего не ввели")


def choice_user():
    while True:
        print("Вводите имя пользователей без ошибок (если вы хотите выйти — введите 'quit')")
        name = check_for_input()
        if name.lower() == "quit":
            return "quit_system"
        for user in all_users:
            if name == user.name:                          
                print(f"Пользователь {user.name} выбран")
                return user
        print("Пожалуйста, вводите имя без ошибок")


def react_file_for_user(list_for_file):
    with open("users_for_user.txt", "w", encoding="UTF-8") as file:
        if len(list_for_file) == 0:
            file.write("------------------------------\n")
            file.write("ДАННЫЕ В СИСТЕМЕ НЕ ОБНАРУЖЕНЫ\n")
            file.write("------------------------------\n")
        else:
            file.write("---------------------------------\n")
            file.write("ДАННЫЕ ВСЕХ ПОЛЬЗОВАТЕЛЕЙ СИСТЕМЫ\n")
            file.write("---------------------------------\n")
            count = 0
            for user in list_for_file:                     
                count += 1
                file.write(f"{count} - {user.name}")       
                if len(user.books) != 0:                    
                    file.write("\n")
                    file.write("----------------------\n")
                    file.write("ВСЕ КНИГИ ПОЛЬЗОВАТЕЛЯ\n")
                    file.write("----------------------\n\n")
                    count_for_book = 0
                    for book in user.books:                 
                        count_for_book += 1
                        file.write(f"{count_for_book} - {book.name}, {book.author}\n")
                file.write("\n")


def react_file_for_book(list_for_file):
    with open("book_for_user.txt", "w", encoding="UTF-8") as file:
        if len(list_for_file) == 0:
            file.write("------------------------------\n")
            file.write("ДАННЫЕ В СИСТЕМЕ НЕ ОБНАРУЖЕНЫ\n")
            file.write("------------------------------\n")
        else:
            file.write("---------------\n")
            file.write("ДАННЫЕ ВСЕХ КНИГ В СИСТЕМЫ\n")
            file.write("---------------\n")
            count = 0
            for book in list_for_file:
                count += 1
                enable_book = "Доступно" if book.enable else "Недоступно"
                file.write(f"{count} - {book.name}, {book.author} ({enable_book})\n")


def react_file(list_for_file, name_file):
    with open(name_file, 'wb') as file:
        pickle.dump(list_for_file, file)


def read_files(name_file):
    try:
        with open(name_file, 'rb') as file:
            return pickle.load(file)
    except Exception:
        return []


class Book:
    def __init__(self, name, author, enable):
        self.name = name
        self.author = author
        self.enable = enable


class ViewBookInterface(ABC):
    @abstractmethod
    def view_book(self):
        pass


class Person:
    def __init__(self, name):
        self.__name = name          

    @property
    def name(self):                 
        return self.__name


class User(Person, ViewBookInterface):
    def __init__(self, name):
        super().__init__(name)     
        self.__list_book = []      

    @property
    def books(self):                
        return list(self.__list_book)

    
    def view_book(self):
        print("\n-------------------")
        print("Все доступные книги")
        print("-------------------\n")
        count = 0
        for book in all_books:
            if book.enable:
                count += 1
                print(f"{count} - {book.name}, {book.author}")
        print()

    
    def get_book(self, name, author):
        for book in all_books:
            if book.name == name and book.author == author:
                if book.enable:
                    self.__list_book.append(book)
                    book.enable = False
                    print("Книга получена пользователем\n")
                    return
                else:
                    print("Книга сейчас находится у другого пользователя")
                    return
        print("----------------")
        print("Книга не найдена")
        print("----------------\n")

    
    def give_book(self, name, author):
        for book in self.__list_book:
            if book.name == name and book.author == author:
                self.__list_book.remove(book)
                book.enable = True
                print("Книга успешно отдана, спасибо что вернули\n")
                return

        print("-------------------------------------------------------")
        print("Такой книги либо не существует, либо сейчас нет доступа")
        print("-------------------------------------------------------\n")

    
    def view_my_books(self):
        print("----------------------")
        print("Все взятые вами книги:")
        print("----------------------\n")
        if len(self.__list_book) != 0:
            count = 0
            for book in self.__list_book:
                count += 1
                print(f"{count} - {book.name} - {book.author}")
        else:
            print("У вас нет книг\n")


class Librarian(Person, ViewBookInterface):
    def __init__(self, name):
        super().__init__(name)

    def add_book(self, name, author):
        for book in all_books:
            if book.name == name and book.author == author:
                print("Такая книга уже есть в системе\n")
                return
        if len(name) != 0 and len(author) != 0:
            all_books.append(Book(name, author, True))
            print("Книга добавлена в систему\n")
        else:
            print("Параметры для добавления заполнены некорректно\n")

    def del_book(self, name):
        count = 0
        for book in all_books:
            if book.name == name:
                print(f"Книга «{book.name}» удалена из системы и у всех пользователей\n")
                for user in all_users:
                    # удаляем у пользователей через публичный метод
                    user.give_book(book.name, book.author)
                all_books.remove(book)
                count += 1
        if count == 0:
            print("Книга не найдена. Попробуйте ещё раз\n")

    def add_user(self, name):
        if len(name) != 0:
            all_users.append(User(name))
            print(f"Пользователь {name} успешно добавлен\n")
        else:
            print("Параметры для добавления заполнены некорректно\n")

    def check_all_users(self):
        print("\n---------------------------------")
        print("СПИСОК ВСЕХ ПОЛЬЗОВАТЕЛЕЙ СИСТЕМЫ")
        print("---------------------------------\n")
        if len(all_users) != 0:
            for user in all_users:
                print(f"Имя — {user.name}, книги:")      
                if len(user.books) != 0:                   
                    for book in user.books:
                        print(f"  {book.name} — {book.author}")
                else:
                    print("  Книг нет\n")
        else:
            print("Пользователей нет\n")

    def view_book(self):
        print("------------------------------------------")
        print("Абсолютно все книги которые есть в системе")
        print("------------------------------------------")
        if len(all_books) != 0:
            for book in all_books:
                status = "Доступно" if book.enable else "Недоступно"
                print(f"Название — {book.name}, автор — {book.author} -- {status}")
        else:
            print("Список пуст")


name_for_file_book = "books_sys.pkl"
name_for_file_user = "users_sys.pkl"

all_books = read_files(name_for_file_book)
all_users = read_files(name_for_file_user)

print("----------------------------------------")
print("Добро пожаловать в приложение библиотеки")
print("----------------------------------------\n")

OK = True
while OK:
    print("----------------------------------------")
    print("1. Войти как библиотекарь\n2. Войти как пользователь\n3. Выйти из приложения")
    print("----------------------------------------\n")
    choose = input("Введите цифру от 1-3: ")

    match choose:
        case "1":
            librarian = Librarian("admin1")
            print("\nВы вошли как библиотекарь\n")
            while True:
                print("\n1 — Добавить книгу\n2 — Удалить книгу")
                print("3 — Добавить пользователя\n4 — Все пользователи\n5 — Все книги\n0000 — Выход")
                choice_lib = input("Введите цифру: ")
                match choice_lib:
                    case "1":
                        print("\nВведите название книги")
                        name = check_for_input()
                        print("Введите автора книги")
                        author = check_for_input()
                        librarian.add_book(name, author)        
                    case "2":
                        print("\nВведите название книги")
                        name = check_for_input()
                        librarian.del_book(name)                
                    case "3":
                        print("\nВведите имя пользователя")
                        login = check_for_input()
                        librarian.add_user(login)               
                    case "4":
                        librarian.check_all_users()             
                    case "5":
                        librarian.view_book()                   
                    case "0000":
                        print("Переход в главное меню")
                        break
                    case _:
                        print("\nКоманда не найдена\n")

        case "2":
            if len(all_users) != 0:
                print("\nЗа какого пользователя вы хотите зайти?\n")
                count = 0
                for u in all_users:
                    count += 1
                    print(f"{count} - {u.name}")                
                user = choice_user()

                if user != "quit_system":
                    print(f"\n{user.name}, добро пожаловать!\n") 
                    while True:
                        print("\n1 — Доступные книги\n2 — Взять книгу")
                        print("3 — Вернуть книгу\n4 — Мои книги\n0000 — Выход")
                        choice_u = check_for_input()
                        match choice_u:
                            case "1":
                                user.view_book()                
                            case "2":
                                print("\nВведите название книги")
                                name = check_for_input()
                                print("Введите автора книги")
                                author = check_for_input()
                                user.get_book(name, author)     
                            case "3":
                                print("\nВведите название книги")
                                name = check_for_input()
                                print("Введите автора книги")
                                author = check_for_input()
                                user.give_book(name, author)    
                            case "4":
                                user.view_my_books()            
                            case "0000":
                                print("\nВыход в главное меню")
                                break
                            case _:
                                print("Вводите доступные команды")
            else:
                print("\nНет пользователей. Обратитесь к библиотекарю\n")

        case "3":
            print("\nВыход из приложения, всего хорошего\n")
            react_file_for_user(all_users)
            react_file_for_book(all_books)
            react_file(all_books, name_for_file_book)
            react_file(all_users, name_for_file_user)
            OK = False

        case _:
            print("\nКоманда не распознана\n")