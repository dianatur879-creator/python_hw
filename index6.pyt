# Суперкласс
class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def info(self):
        return f"Животное: {self.name}, возраст: {self.age} лет"

    def sound(self):
        return "Животное издает звук"


# Подкласс Млекопитающие
class Mammal(Animal):
    def __init__(self, name, age, wool):
        super().__init__(name, age)
        self.wool = wool  # есть ли шерсть
    
    def info(self):
        return f"Млекопитающее: {self.name}, возраст: {self.age}, шерсть: {self.wool}"
    
    def sound(self):
        return "Млекопитающее издает свой звук"


# Подкласс Пресмыкающиеся
class Reptile(Animal):
    def __init__(self, name, age, venomous):
        super().__init__(name, age)
        self.venomous = venomous  # ядовитое или нет
    
    def info(self):
        return f"Пресмыкающееся: {self.name}, возраст: {self.age}, ядовитое: {self.venomous}"
    
    def sound(self):
        return "Шшшш..."


# Дополнительные
class ZooShow:
    def __init__(self):
        self.shows = {
            "Львы": {"price": 500, "description": "Выступление львов с дрессировщиком"},
            "Крокодилы": {"price": 400, "description": "Показ трюков с крокодилами"},
            "Обезьяны": {"price": 300, "description": "Забавные номера с обезьянами"}
        }

    def show_info(self):
        print("Виды шоу в зоопарке:")
        for name, details in self.shows.items():
            print(f"{name}: {details['description']} (Цена: {details['price']} сом)")

    def buy_ticket(self, show_name):
        if show_name in self.shows:
            details = self.shows[show_name]
            print(f"Вы выбрали шоу '{show_name}'. Цена билета: {details['price']} сом.")
            print(f"Как проходит шоу: {details['description']}")
        else:
            print("Такого шоу нет.")



