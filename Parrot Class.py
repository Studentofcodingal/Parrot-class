class Parrot:

    # class attribute
    species = "bird"
    # instance attribute
    def __init__(self, name, age):
        self.name = name
        self.age = age

# instance the Parrot class
Bluey = Parrot("Bluey", 10)
Bingo = Parrot("Bingo", 8)

# access the class attribute
print("Bluey is a {}".format(Bluey.species))
print("Bingo is also a {}".format(Bingo.species))

# access the instance attribute
print("{} is {} years old".format( Bluey.name, Bluey.age))
print("{} is {} years old".format( Bingo.name, Bingo.age)) 