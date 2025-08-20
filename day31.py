# print("Welcome( to the rollercoaster!")
# height = int(input("What is your height in cm?"))

# if height >= 120:
#     print("You can ride the rollercoaster")
# else:
#     print("Sorry you have to grow taller  before you can ride.")


# number_to_check = int(input("What is the number you want of check?"))

# if number_to_check % 2 ==0:
#     print("Even Number")
# else:
#     print("Odd Number")


# number_to_check = int(input("What is the number you want of check?"))

# if number_to_check % 2 ==0:
#     print("Even Number")
# else:
#     print("Odd Number")

""" import random 
friends = ["habib","ramjan","siam","sojib","azhar"]
print(random.choice(friends)) """

""" def my_function(name):
    print("Hello", name)
my_function("Habib")
my_function("Raju") """


""" def greet():
    message = "Assalamualikum"
    print(message)
greet() """

""" message = "Global Declare variable"

def greet():
    message = "Local Declare Variable"
    print("inside the function:", message)
greet()
print("Outside the function:", message) """

""" class person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def introduce(self):
        print(f"I'm {self.name}, age: {self.age}")

p1 = person("Habib",25)
p2 = person("Rahim", 29)

p1.introduce()
p2.introduce() """

""" from prettytable import PrettyTable
table = PrettyTable()
table.add_column("Pokemon Name", ["Pikachu", "Squirtle", "Charmander"])
table.add_column("Type", ["Electric", "Water", "Fire"])

print(table)
 """

from tkinter import * 

window = Tk()
window.title("My First GUI Program")
window.minsize(width=500, height=300)

my_label = Label(text="Ami Pagol", font=("Arial", 24, "bold"))
my_label.pack(side="bottom")

#button
""" button = Button(text="Click Me")
button.pack() """

def button_clicked():
    print("I got clicked")
    new_text = input.get()
    my_label.config(text=new_text)

button = Button(text="Click Me", command=button_clicked)
button.pack()



imput = Entry(width=10)
imput.pack()
print(input.get())











window.mainloop()

        

