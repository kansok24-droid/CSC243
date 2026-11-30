# Study Task Planner

class StudyTask:
    def __init__(self, task_id, course, priority, estimate, completed=False):
        self.task_id = task_id
        self.course = course
        self.priority = priority
        self.estimate = estimate
        self.completed = completed
        self.sessions = []
# Store the task details and start with an empty list of study sessions

    def add_session(self, minutes):
        if minutes <= 0:
            return False
        self.sessions.append(minutes)
        return True
# Only record sessions with a positive duration

    def actual(self):
        return sum(self.sessions)
# Add up the minutes from all recorded sessions

    def __str__(self):
        return (f'ID {self.task_id}, {self.course}, priority {self.priority}, '
                f'estimated {self.estimate}, actual {self.actual()}, completed: {self.completed}')
# Format the task details for display

# Manages collection of tasks, daily plans, course summaries, and file storage
class StudyPlanner:
    def __init__(self):
        self.tasks = {}

    def add_task(self, task_id, course, priority, estimate):
        if task_id in self.tasks:
            return 'Task ID already exists.'
        if priority < 1 or priority > 3 or estimate <= 0:
            return 'Priority must be 1 to 3 and minutes must be more than 0.'
        self.tasks[task_id] = StudyTask(task_id, course, priority, estimate)
        return 'Task added.'
# Check that the ID is unique and that priority and estimate are valid

    def edit_task(self, task_id, priority, estimate):
        if task_id not in self.tasks:
            return 'Task not found.'
        if priority < 1 or priority > 3 or estimate <= 0:
            return 'Priority must be 1 to 3 and minutes must be more than 0.'
        self.tasks[task_id].priority = priority
        self.tasks[task_id].estimate = estimate
        return 'Task updated.'
# Find the existing task and validate the new values before updating
        
    def search(self, course):
        found = []
        for task in self.tasks.values():
            if task.course == course:
                found.append(task)
        return found
# Collect all tasks whose course matches the search

    def record_session(self, task_id, minutes):
        if task_id not in self.tasks:
            return 'Task not found.'
        if not self.tasks[task_id].add_session(minutes):
            return 'Minutes must be more than 0.'
        return f'Total actual minutes: {self.tasks[task_id].actual()}'
# Record a session for an existing task and report its updated total

    def complete_task(self, task_id):
        if task_id not in self.tasks:
            return 'Task not found.'
        self.tasks[task_id].completed = True
        return 'Task completed.'
# Mark task as completed

    def make_plan(self, budget):
        plan = []
        for priority in range(1, 4):
            for task_id in sorted(self.tasks):
                task = self.tasks[task_id]
                if not task.completed and task.priority == priority and task.estimate <= budget:
                    plan.append(task)
                    budget -= task.estimate
        return plan
 # Consider priority 1 first and use ascending task ID within each priority
 
    def summary(self):
        result = {}
        for task in self.tasks.values():
            if task.course not in result:
                result[task.course] = {'done': 0, 'left': 0, 'estimated': 0, 'actual': 0}
            row = result[task.course]
            if task.completed:
                row['done'] += 1
                row['estimated'] += task.estimate
                row['actual'] += task.actual()
            else:
                row['left'] += 1
        return result
# Create a separate set of counts and time totals for each course

    def save(self, filename):
        file = open(filename, 'w')
        for task in self.tasks.values():
            file.write(f'{task.task_id},{task.course},{task.priority},{task.estimate},{task.completed}')
            for minutes in task.sessions:
                file.write(f',{minutes}')
            file.write('\n')
        file.close()
        return 'Tasks saved.'
# Overwrite the file

    def load(self, filename):
        try:
            file = open(filename, 'r')
        except FileNotFoundError:
            return 'File not found. Nothing was loaded.'
        self.tasks = {}
        for line in file:
            parts = line.strip().split(',')
            task = StudyTask(int(parts[0]), parts[1], int(parts[2]), int(parts[3]), parts[4] == 'True')
            for minutes in parts[5:]:
                task.sessions.append(int(minutes))
            self.tasks[task.task_id] = task
        file.close()
        return 'Tasks loaded.'
# Load the file

def main():
    planner = StudyPlanner()
    choice = ''
    while choice != '0':
        print('\n1. Add task\n2. Edit task\n3. Search by course\n4. Record study session'
              '\n5. Mark task completed\n6. Daily plan\n7. Course summary\n8. Save\n9. Load\n0. Exit')
        choice = input('Choice: ')
        try:
            if choice == '1':
                task_id = read_int('Task ID: ')
                course = input('Course: ').upper()
                priority = read_int('Priority (1-3): ')
                estimate = read_int('Estimated minutes: ')
                print(planner.add_task(task_id, course, priority, estimate))
            elif choice == '2':
                task_id = int(input('Task ID: '))
                priority = int(input('New priority (1-3): '))
                estimate = int(input('New estimated minutes: '))
                print(planner.edit_task(task_id, priority, estimate))
            elif choice == '3':
                found = planner.search(input('Course: ').upper())
                if len(found) == 0:
                    print('No tasks found.')
                for task in found:
                    print(task)
            elif choice == '4':
                task_id = int(input('Task ID: '))
                print(planner.record_session(task_id, int(input('Minutes studied: '))))
            elif choice == '5':
                print(planner.complete_task(int(input('Task ID: '))))
            elif choice == '6':
                budget = int(input('Daily budget in minutes: '))
                if budget <= 0:
                    print('Budget must be more than 0.')
                for task in planner.make_plan(budget):
                    print(task)
            elif choice == '7':
                for course, row in planner.summary().items():
                    print(f"{course}: {row['done']} completed, {row['left']} unfinished, "
                          f"estimated {row['estimated']}, actual {row['actual']}, "
                          f"difference {row['actual'] - row['estimated']}")
            elif choice == '8':
                print(planner.save('tasks.txt'))
            elif choice == '9':
                print(planner.load('tasks.txt'))
            elif choice != '0':
                print('Invalid choice.')
        except ValueError:
            print('Please enter a whole number.')

def read_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print('Please enter a whole number.')

if __name__ == "__main__":
    main()
