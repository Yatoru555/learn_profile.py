
# Создание профиля игрока
# Изминение профиля
# Функции: создать профиль, выбор класса, изменить профиль
# выйти

player_profile ={
    "user": "",
    "age": "",
    "hero": ""
}
hero = {
    "воин": {"hp": 80, "damage": 16},
    "маг": {"hp": 120, "damage": 10},
    "разбойник": {"hp": 90, "damage": 12},
    "жрец": {"hp": 110, "damage": 11},
    "берсерк": {"hp": 140, "damage": 9}
}


# функция создания профиля
def create_profile(player):
    input("нажмите - Enter, чтобы продолжить")


    while True:
        user = input("придумайте уникальный юзернейм:-> ")
        if user.replace (" ", "").isalpha():
            player["user"] = user
            break
        else:
            print("ошибка. попробуйте еще раз!")


    while True:
        age = input("введите ваш возраст:-> ")
        if age.isdigit():
            player["age"] = age
            break
        else:
            print("ошибка. попробуйте еще раз!")

    return player


# функуция выбора героя
def choice_hero(player):
    input("нажмите - Enter, чтобы выбрать героя:-> ")
    while True:
        print("\n== Герои ==")
        print("1. воин")
        print("2. маг")
        print("3. разбойник")
        print("4. жрец")
        print("5. берсерк")
        print("6. выйти, выбрать позже")

        choice_hero = input("выберите героя:-> ")

        if  not choice_hero.isdigit():
            print("ошибка. попробуйте еще раз!")
            continue
        choice_hero = int(choice_hero)

        
        if choice_hero == 1:
            player["hero"] = "воин"
            break

        elif choice_hero == 2:
            player["hero"] = "маг"
            break

        elif choice_hero == 3:
            player["hero"] = "разбойник"
            break

        elif choice_hero == 4:
            player["hero"] = "жрец"
            break

        elif choice_hero == 5:
            player["hero"] = "берсерк"
            break

        elif choice_hero == 6:
            print("выйти")
            break
        else:
            print("ошибка. попробуйте еще раз!")

    return player


# редактировать профиль
def edit_profile(player): 
    if player["user"] == "" or player["age"] == "":
        print("сначала создайте профиль")
        return player
    
    print("\n== что хотите изменить ==")
    print("1. user ")
    print("2. age ")
    print("3. ничего. выйти")

    choice = input("выберите действие:-> ")

    if not choice.isdigit():
        print("ошибка. попробуйте еще раз!")
        return player
    
    choice = int(choice)

    if choice == 1:

        while True:
            new_name = input("придумайте новый юзер:-> ")
            if new_name.replace(" ", "").isalpha():
                player["user"] = new_name
                break
            else:
                print("ошибка. попробуйте ввести еще раз!")
    
    elif choice == 2:

        while True:
            new_age = input("введите ваш возраст:-> ")
            if new_age.isdigit():
                player["age"] = new_age
                break
            else:
                print("ошибка. попробуйте ввести еще раз!")

    elif choice == 3:
        print("ничего не изменили, выход")
    else:
        print("неверный выбор, возврат в меню")
        return player
    



while True:
    print("\n== Меню ==")
    print("1. создать профиль")
    print("2. выбрать героя")
    print("3. изменить профиль")
    print("4. профиль")
    print("5. выйти ")

    choice = input("выберите действие в меню:-> ")

    if not choice.isdigit():
        print("ошибка. попробуйте еще раз!")
        continue

    choice = int(choice)

    if choice == 1:
        create_profile(player_profile)

    elif choice == 2:
        choice_hero(player_profile)

    elif choice == 3:
        edit_profile(player_profile)

    elif choice == 4:
        if player_profile["user"] == "" or player_profile["hero"] == "":
            print("сначала создайте профиль и выберите героя!")
        else:
            print("Ваш профиль:")
            print(player_profile["user"])
            print(player_profile["age"])
            print(player_profile["hero"])

    elif choice == 5:
        print("выйти")
        break
    else:
        print("ошибка. попробуйте еще раз!")