#Задание 2.1
fullname = "Иванов Иван Иванович"
name = fullname.split()
final = f"{name[0]} {name[1][0]}.{name[2][0]}."
print(final)


#Задание 2.2
full = "We are python learners"
words = full.split()
print("Количество слов:", len(words))


#Задание 2.3
full = "We are python learners"
print("Обратная строка:", full[::-1])


#Задание 2.4
full = "We are python learners"
words = full.split()
print("Без пробелов:","".join(words))


#Задание 2.5
full = "We are python learners"
word1 = "e"
word2 = "*"
final = full.replace(word1, word2)
print("Результат:", final)


#Задание 3.1
Name = "Glen"
Age = 27
Height = 1.72
HaveSubscribe = True
print(f"Имя пользователя: {Name}, Тип: {type(Name)}")
print(f"Возраст: {Age}, Тип: {type(Age)}")
print(f"Рост: {Height}, Тип: {type(Height)}")
print(f"Статус подписки: {HaveSubscribe}, Тип: {type(HaveSubscribe)}")


#Задание 3.2
coffee_price = 250
croissant_price = 180
coffee_count = 2
croissant_count = 3
discount = 0.1
check = coffee_price * coffee_count + croissant_price * croissant_count
final_discount = check * discount
total = check - final_discount
print(total)

#Задание 3.3
num_1 = "15"
num_2 = "4.5"
final = float(num_1) + float(num_2)
print(final)


#Задание 4.1
shopping_list = ["молоко", "хлеб", "яблоки", "сыр"]
print(shopping_list[0], shopping_list[-1])
shopping_list[1] = "батон"
shopping_list.append("кофе")
print(shopping_list)


#Задание 4.2
guests = ["Анна", "Иван", "Анна", "Олег", "Иван", "Мария"]
print(set(guests), len(set(guests)))


#Задание 4.3
product = {"brand":"Huawei", "model":"HZ2", "price":3300, "in_stock":True}
print(product["model"], product["price"])
product["price"] = product["price"] + 1500
product["color"] = "Black"
print(product)