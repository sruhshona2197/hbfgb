
class CinemaTicket:
    def __init__(self, movie, price):
        self.movie = movie
        self.price = price
        self.is_booked = False

    def book(self):
        if self.is_booked:
            print("Allaqachon band")
        else:
            self.is_booked = True
            print("Chipta band qilindi")

    def cancel(self):
        self.is_booked = False
        print("Band qilish bekor qilindi")


class EmployeeSalary:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def increase(self, percent):
        self.salary += self.salary * percent / 100

    def show_salary(self):
        print(f"Yangi oylik: {int(self.salary)}$")


class GameCharacter:
    def __init__(self, name, health):
        self.name = name
        self.health = health

    def attack(self, damage):
        self.health -= damage
        if self.health < 0:
            self.health = 0
        print(f"{self.name} zarar oldi: {self.health} HP qoldi")

    def heal(self, amount):
        self.health += amount
        print(f"Tiklandi: {self.health} HP")
