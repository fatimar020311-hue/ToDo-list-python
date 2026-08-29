# """
# To-Do List App
# A simple command-line task manager built with OOP.
# Supports adding, viewing, completing, and deleting tasks.
# """




class Task:
    def __init__(self , title , priority_level):
        self.title = title
        self.priority_level = priority_level
        self.is_completed = False
    def completed(self):
        self.is_completed = True
    def __str__(self):
        status = "🥳" if self.is_completed else "❌"
    
        if self.priority_level == "high":
            priority_emoji = "🔴"
        elif self.priority_level == "medium":
            priority_emoji = "🟡"
        else:
            priority_emoji = "🟢"
    
        return f"{status} {self.title} {priority_emoji} ({self.priority_level})"

class ToDoList:
    def __init__(self):
        self.tasks = []                          # empty list to add task to it
    def add_task(self, title , priority_level ):
            task = Task(title , priority_level)
            self.tasks.append(task)
    def show_task(self):
         if not self.tasks:                    # it means that if the list is empty
              print("No task yet. Add one!")
              return
         for i, task in enumerate(self.tasks , start = 1):
            print(f"{i}, {task}")
    def mark_done(self , index):
         if 0 <= index < len(self.tasks):       # it means that the number of task must be grater then 0 and less than the largest number of task in list
              self.tasks[index].completed()
              print(f"Marked Done:{self.tasks[index]} ")
    def delete_task(self , index):
         if 0 <= index < len(self.tasks):
              removed = self.tasks.pop(index)
              print(f"Deleted: {removed.title}")
         else:
              print("Invalid task number.")

# main program to connect all the classes and functions
def main():
         manager =  ToDoList()

         while True:
              print("1. Add task")
              print("2. Show tasks")
              print("3. Mark done")
              print("4 Delete task")
              print("5 Exit")
              choice = input("choose: ")
              if choice == "1":
                   title = input("Enter task title: ").strip() #Return a copy of the string with leading and trailing whitespace removed.
                   priority_level = input("Enter priority level (high/medium/low): ").strip()
                   manager.add_task(title , priority_level)
              elif choice == "2":
                   manager.show_task()
              elif choice == "3":               
                   manager.show_task()     # we call show task again so we can see the tasks and also mark done the taks
                   try:
                        index = int(input("Enter task number to markk done: ")) -1
                        manager.mark_done(index)
                   except ValueError:
                        print("Please enter a valid number: ")
              elif choice == "4":
                   manager.show_task()
                   try:
                        index = int(input("Enter task number to delete: ")) -1
                        manager.delete_task(index)
                   except:
                        print("Please enter a valid number: ")
              elif choice == "5":
                   print("Good Bye👋👋")
                   break
              else:
                   print("Invalid Choice: Try again")
if __name__ == "__main__":
    main()      

