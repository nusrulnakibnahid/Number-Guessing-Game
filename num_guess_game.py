import random

RandomNumber = random.randrange(1,100)

UserInput = int(input("Guess the number: "))


if UserInput > RandomNumber:
    print(RandomNumber)
    print("The number is too high")

elif UserInput < RandomNumber:
    print(RandomNumber)
    print("The number is low")

else:
    print(RandomNumber)
    print("Yes,the number is match")