class Course:
    def __init__(self, course: str):
        self.__course = course
        self.__credits = 0
        self.__grade = 0
    
    @property
    def course(self):
        return self.__course
    
    @course.setter
    def course(self, updated_course: str): #update course name
        if type(updated_course) == str:
            self.__course = updated_course
    
    @property
    def credits(self):
        return self.__credits
    
    @credits.setter 
    def credits(self, updated_credits: int): # update credits
        if updated_credits > self.__credits:
            self.__credits = updated_credits
    
    @property
    def grade(self):
        return self.__grade
    
    @grade.setter
    def grade(self, updated_grade: int): # update grade
        if updated_grade > self.__grade:
            self.__grade = updated_grade


class Record:
    def __init__(self):
        self.__courses = {} # store course objects in a dictionary
    
    def add_course(self): # add/update courses
        course = input("course: ")

        while True:
            try:
                grade = int(input("grade: "))
                credits = int(input("credits: "))
                break

            except ValueError:
                print("Grade and credits must be an integer!")
        
        if course not in self.__courses:
            new_course = Course(course)
            new_course.grade = grade
            new_course.credits = credits
            self.__courses[course] = new_course
        
        else:
            existing_course = self.__courses[course]

            if grade > existing_course.grade:
                self.__courses[course].grade = grade
            
            if credits > existing_course.credits:
                self.__courses[course].credits = credits
    
    def get_course_data(self): # print course grade & credits
        searched_course = input("course: ")
        
        if searched_course not in self.__courses:
            print("no entry for this course")
        
        else:
            course_name = self.__courses[searched_course].course
            course_credits = self.__courses[searched_course].credits
            course_grade = self.__courses[searched_course].grade

            print(f"{course_name} ({course_credits} cr) grade {course_grade}")
    
    def statistics(self): # print the num of completed courses, credits, and grade average
        courses_completed = len(self.__courses)
        total_credits = 0
        grades_added = 0

        if courses_completed > 0:
            for course in self.__courses:
                total_credits += self.__courses[course].credits

            for course in self.__courses:
                grades_added += self.__courses[course].grade
                average_grade = grades_added / courses_completed

        grade_distribution = {5: 0, 4: 0, 3: 0, 2: 0, 1: 0}

        for course in self.__courses:
            if self.__courses[course].grade == 1:
                grade_distribution[1] += 1
            
            elif self.__courses[course].grade == 2:
                grade_distribution[2] += 1
            
            elif self.__courses[course].grade == 3:
                grade_distribution[3] += 1
            
            elif self.__courses[course].grade == 4:
                grade_distribution[4] += 1

            elif self.__courses[course].grade == 5:
                grade_distribution[5] += 1


        print(f"{courses_completed} completed courses, a total of {total_credits} credits")
        print(f"mean {average_grade:.1f}")
        print("grade distribution")
        print(f"5: {"x" * grade_distribution[5]}")
        print(f"4: {"x" * grade_distribution[4]}")
        print(f"3: {"x" * grade_distribution[3]}")
        print(f"2: {"x" * grade_distribution[2]}")
        print(f"1: {"x" * grade_distribution[1]}")


class RecordApplication:
    def __init__(self):
        self.__record = Record() # creates an object of type Record

    def help(self): # shows commands
        print("1 add course")
        print("2 get course data")
        print("3 statistics")
        print("0 exit")
    
    def execute(self): # loop for user to use the commands
        self.help()
        while True:
            print("")
            command = input("command: ")

            if command == "0":
                break

            elif command == "1":
                self.__record.add_course()
            
            elif command == "2":
                self.__record.get_course_data()
            
            elif command == "3":
                self.__record.statistics()
            
            else:
                self.help()

application = RecordApplication()
application.execute()
