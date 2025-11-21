class Product:
    def __init__(self, title, price, year):
        self.title = title
        self.price = price
        self.year = year


class Electronics(Product):
    def __init__(self, title, price, year, brand, power):
        super().__init__(title, price, year)
        self.brand = brand
        self.power = power

    def __str__(self):
        return f" {self.title} | Brand: {self.brand} | Price: {self.price}$ | Year: {self.year} | Power: {self.power}"


class Car(Product):
    def __init__(self, title, price, year, color, motor):
        super().__init__(title, price, year)
        self.color = color
        self.motor = motor

    def __str__(self):
        return f" {self.title} | Color: {self.color} | Motor: {self.motor} | Price: {self.price}$ | Year: {self.year}"


class Fruit(Product):
    def __init__(self, title, price, year, country, weight):
        super().__init__(title, price, year)
        self.country = country
        self.weight = weight

    def __str__(self):
        return f"{self.title} | Country: {self.country} | Weight: {self.weight}kg | Price: {self.price}$ | Year: {self.year}"


class Shop:
    def __init__(self, name):
        self.name = name
        self.electronics = []
        self.cars = []
        self.fruits = []

    def add_electronics(self):
        t = input("Title: ")
        p = float(input("Price: "))
        y = int(input("Year: "))
        b = input("Brand: ")
        pw = input("Power: ")

        item = Electronics(t, p, y, b, pw)
        self.electronics.append(item)
        print(" Elektronika qo‘shildi!\n")

    def add_car(self):
        t = input("Title: ")
        p = float(input("Price: "))
        y = int(input("Year: "))
        c = input("Color: ")
        m = input("Motor: ")

        item = Car(t, p, y, c, m)
        self.cars.append(item)
        print(" Mashina qo‘shildi!\n")

    def add_fruit(self):
        t = input("Title: ")
        p = float(input("Price: "))
        y = int(input("Year: "))
        ct = input("Country: ")
        w = input("Weight(kg): ")

        item = Fruit(t, p, y, ct, w)
        self.fruits.append(item)
        print(" Meva qo‘shildi!\n")

    def view_electronics(self):
        print('---Elektronikalar---')
        if not self.electronics:
            print('Elektronikalar hozircha bosh')
        for i, item in enumerate(self.electronics, 1):
            print(i, item)

    def view_cars(self):
        print('---Mashinalar---')
        if not self.cars:
            print('Mashinalar bosh')
        for i, item in enumerate(self.cars, 1):
            print(i, item)

    def view_fruits(self):
        print('---Mevalar---')
        if not self.fruits:
            print("Mevalar hozircha bo'sh")
        for i, item in enumerate(self.fruits, 1):
            print(i, item)

    def view_all(self):
        self.view_electronics()
        self.view_cars()
        self.view_fruits()

    def delete(self):
        print("\n--- O‘chirish ---")
        self.view_all()
        type_ = input("Qaysi tur? (e/m/f): ").lower()

        if type_ == "e":
            items = self.electronics
            self.view_electronics()
        elif type_ == "m":
            items = self.cars
            self.view_cars()
        elif type_ == "f":
            items = self.fruits
            self.view_fruits()
        else:
            print("Xato tur!")
            return

        if not items:
            print("Ro‘yxat bo‘sh! Avval element qo‘shing.")
            return

        try:
            idx = int(input("Raqamni kiriting: ")) - 1
            if idx < 0 or idx >= len(items):
                print("Tanlov noto‘g‘ri!")
                return
        except ValueError:
            print("Iltimos, raqam kiriting!")
            return

        removed = items.pop(idx)
        print(f"{removed.title} o‘chirildi!\n")

    def edit(self):
        self.view_all()
        type_ = input("Qaysi tur? (e/m/f): ").lower()

        if type_ == "e":
            if not self.electronics:
                print("Elektronikalar bo‘sh! Avval element qo‘shing.")
                return
            self.view_electronics()
            try:
                idx = int(input("Raqamni kiriting: ")) - 1
                if idx < 0 or idx >= len(self.electronics):
                    print("Tanlov noto‘g‘ri!")
                    return
            except ValueError:
                print("Iltimos, raqam kiriting!")
                return

            item = self.electronics[idx]

            while True:
                print("""
    --- Elektronika tahrirlash ---
    1. Title
    2. Price
    3. Year
    4. Brand
    5. Power
    0. Orqaga
    """)
                c = input("Tanlang: ")

                if c == "1":
                    item.title = input("Yangi title: ")
                    print("Title yangilandi!")
                elif c == "2":
                    item.price = float(input("Yangi price: "))
                    print("Price yangilandi!")
                elif c == "3":
                    item.year = int(input("Yangi year: "))
                    print("Year yangilandi!")
                elif c == "4":
                    item.brand = input("Yangi brand: ")
                    print("Brand yangilandi!")
                elif c == "5":
                    item.power = input("Yangi power: ")
                    print("Power yangilandi!")
                elif c == "0":
                    print("Asosiy menyuga qaytildi.\n")
                    break
                else:
                    print("Xato tanlov!")

        elif type_ == "m":
            if not self.cars:
                print("Mashinalar bo‘sh! Avval element qo‘shing.")
                return
            self.view_cars()
            try:
                idx = int(input("Raqamni kiriting: ")) - 1
                if idx < 0 or idx >= len(self.cars):
                    print("Tanlov noto‘g‘ri!")
                    return
            except ValueError:
                print("Iltimos, raqam kiriting!")
                return

            item = self.cars[idx]

            while True:
                print("""
    --- Mashina tahrirlash ---
    1. Title
    2. Price
    3. Year
    4. Color
    5. Motor
    0. Orqaga
    """)
                c = input("Tanlang: ")

                if c == "1":
                    item.title = input("Yangi title: ")
                    print("Title yangilandi!")
                elif c == "2":
                    item.price = float(input("Yangi price: "))
                    print("Price yangilandi!")
                elif c == "3":
                    item.year = int(input("Yangi year: "))
                    print("Year yangilandi!")
                elif c == "4":
                    item.color = input("Yangi color: ")
                    print("Color yangilandi!")
                elif c == "5":
                    item.motor = input("Yangi motor: ")
                    print("Motor yangilandi!")
                elif c == "0":
                    print("Asosiy menyuga qaytildi.\n")
                    break
                else:
                    print("Xato tanlov!")

        elif type_ == "f":
            if not self.fruits:
                print("Mevalar bo‘sh! Avval element qo‘shing.")
                return
            self.view_fruits()
            try:
                idx = int(input("Raqamni kiriting: ")) - 1
                if idx < 0 or idx >= len(self.fruits):
                    print("Tanlov noto‘g‘ri!")
                    return
            except ValueError:
                print("Iltimos, raqam kiriting!")
                return

            item = self.fruits[idx]

            while True:
                print("""
    --- Meva tahrirlash ---
    1. Title
    2. Price
    3. Year
    4. Country
    5. Weight
    0. Orqaga
    """)
                c = input("Tanlang: ")

                if c == "1":
                    item.title = input("Yangi title: ")
                    print("Title yangilandi!")
                elif c == "2":
                    item.price = float(input("Yangi price: "))
                    print("Price yangilandi!")
                elif c == "3":
                    item.year = int(input("Yangi year: "))
                    print("Year yangilandi!")
                elif c == "4":
                    item.country = input("Yangi country: ")
                    print("Country yangilandi!")
                elif c == "5":
                    item.weight = input("Yangi weight: ")
                    print("Weight yangilandi!")
                elif c == "0":
                    print("Asosiy menyuga qaytildi.\n")
                    break
                else:
                    print("Xato tanlov!")

        else:
            print("Noto‘g‘ri tur tanlandi!")

        print("Tahrirlash tugadi!\n")


def manager():
    shop = Shop("My Shop")

    while True:
        print("""
======== SHOP MANAGER ========
1. Elektronika qo‘shish
2. Mashina qo‘shish
3. Meva qo‘shish
4. Elektronikalarni ko‘rish
5. Mashinalarni ko‘rish
6. Mevalarni ko‘rish
7. Hammasini ko‘rish
8. O‘chirish
9. Tahrirlash
0. Chiqish
""")

        tanlov = input("Tanlang: ")

        if tanlov == "1":
            shop.add_electronics()
        elif tanlov == "2":
            shop.add_car()
        elif tanlov == "3":
            shop.add_fruit()
        elif tanlov == "4":
            shop.view_electronics()
        elif tanlov == "5":
            shop.view_cars()
        elif tanlov == "6":
            shop.view_fruits()
        elif tanlov == "7":
            shop.view_all()
        elif tanlov == "8":
            shop.delete()
        elif tanlov == "9":
            shop.edit()
        elif tanlov == "0":
            print("Dastur tugadi!")
            break
        else:
            print("Xato tanlov!\n")


manager()
