class Students:
    def __init__(self,c_name,c_ch,c_en,c_math):
        self.name = c_name
        self.ch = c_ch
        self.en = c_en
        self.math = c_math
    
    def change(self, d_ch = None ,d_en = None ,d_math = None):
        if d_ch is not None:
           self.ch = d_ch
        if d_en is not None:
           self.en = d_en
        if d_math is not None:
           self.math = d_math

    def __str__(self):
        print(f"{self.name}")






class Edumanagement:
    def __init__(self):
        self.student = []

    def add_score(self):
        name = input("name:")
        for s in self.student:
            if s.name == name:
                return
        ch = int(input("ch:"))
        en = int(input("ne:"))
        math = int(input("math:"))
        if(0<=ch<=100 and 0<=en<=100 and 0<=math<=100):
            stu = Students(name, ch, en, math)
            self.student.append(stu)

    def change_score(self):
        name = input("name:")
        for s in self.student:
            if s.name != name:
                return
        ch = int(input("ch:"))
        en = int(input("ne:"))
        math = int(input("math:"))
        if(0<=ch<=100 and 0<=en<=100 and 0<=math<=100):
            stu = Students(name, ch, en, math)
            Students.change(stu)

    def del_score(self):
        name = input("name:")
        for s in self.student:
            if s.name == name:
                s.remove(s)

    def find_score(self):
        name = input("name:")
        for s in self.student:
            if s.name != name:
                return
            else:
                print(self)
        
        
    def all_score(self):
        for s in self.student:
            print(s)





    def run(self):
        while True:
            choice = int(input("num:"))
            match choice:
                case 1:
                    Edumanagement.add_score(self)
                case 2:
                    Edumanagement.change_score(self)
                case 3:
                    Edumanagement.del_score(self)
                case 4:
                    Edumanagement.find_score(self)
                case 5:
                    Edumanagement.all_score(self)
                case _:
                    print("Again!")
                




edu = Edumanagement()
edu.run()

        
            

































