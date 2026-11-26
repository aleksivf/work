#       обьектно - ориентированное прграммирование
#                    инкапсуляция

class Student() :
    # surname = ""
    # name = ""
    # age = 0
    # group = ""

    def __init__(self, aSurname, aName, aAge, aGroup):
        self.surname = aSurname
        self.name = aName
        self.age = aAge 
        self.group = aGroup

    def whoami(self):
        print(self.surname, self.name, self.group)

class Student1 :
    surname = "Ivanov"
    name = "Ivan"
    age = 18
    group = "Б26-511"

class Student2 :
    surname = "Petrov"
    name = "Petr"
    age = 17
    group = "Б26-511"

if __name__ == "__main__":
    
    student1 = Student("Sidorov", "Debek", 19, "Б25-521")
    # print(student1.surname, student1.name, student1.age, student1.group)
    student1.whoami()

    print(Student1.surname, Student1.name, Student1.group)
    print(Student2.surname, Student2.name, Student2.group)
    print()


#сериализация

# print(student1.json())
# d = student1.json()
# print(d["Age"])