import json
from abc import ABC,abstractmethod
from pathlib import Path

file_name="school_db.json"
data={"student":[],"teacher":[]}
if Path(file_name).exists():
    with open(file_name,'r') as file:
        content=file.read()
        if content:
            data= json.loads(content)

def save():
    with open(file_name,'w') as file:
        json.dump(data,file,indent=4) 
    print("Data Save Successfuly")

class Person(ABC):

    @abstractmethod
    def registation (self):
        pass
    
    @abstractmethod
    def show_ditels(self):
        pass

    @abstractmethod
    def get_role(self):
        pass
    
    @staticmethod
    def verifyEmail(email:str):
        return '@' in email   and '.' in  email  



class Student(Person):
    
    def registation(self):
        name=input("Entrt your Name: ")
        age=int(input("Entrt your age: "))
        email=input("Entrt your Email: ")
        role_no=int(input("Entrt your Role No: "))
        if not self.verifyEmail(email):
            print(" Invalid E-mail ")
            return
        for i in data["student"] :
            if i["role_no"]==role_no:
                print("Student already register ")
                return 

        data["student"].append({
            "name":name,
            "age":age,
            "email":email,
            "role_no":role_no,
            "greades":[]
        })
        save()
        
    def show_ditels(self):
        print(data["student"])
        return data["student"]
    def get_by_info(self):
        role_no=int(input("Entrt your Role No:"))
        for i in data["student"] :
            if i["role_no"]==role_no:
                print(i)
                return i
        else:
            print("Student Not Found")

    def add_greage(self):
        role_no=int(input("Entrt your Role No: "))
        for i in data["student"] :
            if i["role_no"]==role_no:
                sub=input("Enter Name of Subject: ")
                makes=float(input("Enter Makes of Subject: "))
                i["greades"].append({
                    "sub":sub,
                    "makes":makes
                })
                
        else:
            print("Student Not Found")
    def get_role():
            return "student"

class Teacher(Person):
    
    def registation(self):
            name=input("Entrt your Name: ")
            age=int(input("Entrt your age: "))
            email=input("Entrt your Email: ")
            sub=input("Entrt your Subject: ")
            id=int(input("Entrt your Id : "))
            if not self.verifyEmail(email):
                print(" Invalid E-mail ")
                return
            for i in data["teacher"] :
                if i["id"]==id:
                    print("teacher already register ")
                    return 
    
            data["teacher"].append({
                "name":name,
                "age":age,
                "email":email,
                "id":id,
                "sub":sub
            })
            save()
        
    def show_ditels(self):
        print(data["teacher"])
        return data["teacher"]
    def get_by_info(self):
        role_no=int(input("Entrt your Id:"))
        for i in data["teacher"] :
            if i["id"]==id:
                print(i)
                return i
        else:
            print("Teacher Not Found")
    def get_role():
        return "teacher"


def __main__():
    teacher=Teacher()
    student=Student()
    massage="""
Please Give Your Input Base on the Menu:
    1. Register Student
    2. Register Teacher
    3. Get All Student
    4. Get All Teacher
    5. Get Student by Roll No
    6. Get Teacher by Id
    7. add Greade to Student
    8. Exit.
Give your Input :  
    """
    flow=True
    while flow:
        option=int(input(massage))
        if option ==1:
            student.registation()
        elif option ==2:
            teacher.registation()
        elif option ==3:
            student.show_ditels()
        elif option ==4:
            teacher.show_ditels()
        elif option ==5:
            student.get_by_info()
        elif option ==6:
            teacher.get_by_info()
        elif option ==7:
                student.add_greage()
        elif option ==8:
            flow=False
        else:
            print("Invalidate Input")
__main__()