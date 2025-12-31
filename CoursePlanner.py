# December 2025
# Sahasra Chityala
# This Program Calculates A Daily Course Load Planner


class Course:
    def __init__(self, name, total_hours, days_left):
        # this stores the course name
        self.name = name

        # stores how many total hours are left for the course
        self.total_hours = total_hours

        # stores how many days are left until the deadline
        self.days_left = days_left

    def daily_need(self):
        # Calculates how urgent the course is
        # courses with more hours and fewer days are more urgent
        return self.total_hours / self.days_left


class StudyPlanner:
    def __init__(self):
        # this list will store all the course objects
        self.courses = []

    # this adds a course object to the list
    def add_course(self, course):
        self.courses.append(course)

    def calculate_today_hours(self, available_hours):
        urgency_list = []

        # this calculates which course is more urgent then the others
        for course in self.courses:
            urgency_list.append(course.daily_need())

        #adds up all urgency values
        total_urgency = sum(urgency_list)

        daily_plan = []

        # this loop splits today's study hours based on urgency
        for i in range(len(self.courses)):

            #this finds the fraction of urgency for the course
            portion = urgency_list[i] / total_urgency

            #calculates how many hours the course gets today
            hours_today = round(portion * available_hours, 2)

            # this stores the result as a tuple (course name, hours)
            daily_plan.append((self.courses[i].name, hours_today))

        return daily_plan

    # now finally output the final study plan
    def display_plan(self, daily_plan):
        print("\nStudy Plan for Today:")
        for course_name, hours in daily_plan:
            print(f"- {course_name}: {hours} hours")


def main():
    #create the study planner object
    planner = StudyPlanner()


    print("Daily Course Load Planner")
    print("--------------------------")

    # get all required information from the user
    num_courses = int(input("How many courses do you have? "))

    # create a loop to get multiple course inputs
    for i in range(num_courses):
        print(f"\nCourse {i + 1}")
        name = input("Course name: ")
        total_hours = float(input("Total hours remaining: "))
        days_left = int(input("Days remaining: "))

        # this creates a course object
        course = Course(name, total_hours, days_left)
        # this adds the course to the planner
        planner.add_course(course)

    # ask how many hours the user can study today
    available_hours = float(input("\nHow many hours can you study today? "))

    #fiannly calculate and display how many hours spent studying is required today
    daily_plan = planner.calculate_today_hours(available_hours)
    planner.display_plan(daily_plan)


#close and run the program
main()
