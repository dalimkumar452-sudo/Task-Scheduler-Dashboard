import heapq
import csv
import os

class Task:
    def __init__(self, task_id, name, duration, deadline, priority, profit):
        self.task_id = task_id
        self.name = name
        self.duration = duration
        self.deadline = deadline
        self.priority = priority
        self.profit = profit

    # For Max-Heap based on priority/profit (Python heapq is Min-Heap by default)
    def __lt__(self, other):
        if self.priority == other.priority:
            return self.profit > other.profit
        return self.priority > other.priority 

    def __repr__(self):
        return f"{self.name} (Deadline: {self.deadline}, Profit: {self.profit})"

class TaskScheduler:
    def __init__(self):
        self.tasks = []
        self.scheduled_tasks = []
        self.missed_tasks = []
        self.total_profit = 0
        self.timeline = []

    def add_task(self, task):
        if task.duration > 0 and task.deadline >= task.duration:
            self.tasks.append(task)
        else:
            print(f"Warning: Task {task.name} is invalid and was dropped.")

    def optimize_schedule(self):
        # Sort tasks by deadline (earliest first)
        self.tasks.sort(key=lambda x: x.deadline)
        
        time_slots = [] # Max-Heap to track the tasks we've committed to
        current_time = 0

        for task in self.tasks:
            # Try to schedule the task
            current_time += task.duration
            heapq.heappush(time_slots, (-task.profit, task)) # Max-heap by profit
            
            # If we exceed the deadline, we must drop the least profitable task
            if current_time > task.deadline:
                # Pop the least profitable task (which is the largest value in our negative max-heap)
                # Wait, to pop least profitable, we need a min-heap of accepted tasks based on profit.
                pass 
                
        # Let's implement a classic Greedy Deadline Scheduler using disjoint sets / array tracking
        # Maximum possible deadline establishes our timeline size
        max_deadline = max((t.deadline for t in self.tasks), default=0)
        
        # Timeline array representing time slots (1 unit each). -1 means empty.
        slots = [-1] * (max_deadline + 1) 
        
        # Sort by Profit (Descending) to prioritize high-value tasks
        self.tasks.sort(key=lambda x: x.profit, reverse=True)
        
        for task in self.tasks:
            is_scheduled = False
            # Find a free slot starting from its deadline backwards
            for j in range(min(max_deadline, task.deadline), 0, -1):
                # Simple version: Assuming each task takes 1 unit of time for pure theoretical scheduling.
                # For variable duration, we check if a contiguous block is free.
                can_fit = True
                if j - task.duration < 0:
                    can_fit = False
                else:
                    for k in range(j - task.duration + 1, j + 1):
                        if slots[k] != -1:
                            can_fit = False
                            break
                
                if can_fit:
                    for k in range(j - task.duration + 1, j + 1):
                        slots[k] = task.task_id
                    
                    self.scheduled_tasks.append((task, j - task.duration, j))
                    self.total_profit += task.profit
                    is_scheduled = True
                    break
            
            if not is_scheduled:
                self.missed_tasks.append(task)

        # Sort scheduled tasks chronologically for the timeline
        self.scheduled_tasks.sort(key=lambda x: x[1])

    def generate_report(self):
        print("\n" + "="*50)
        print("🚀 OPTIMIZED EXECUTION TIMELINE")
        print("="*50)
        for task, start, end in self.scheduled_tasks:
            print(f"[{start}:00 - {end}:00] -> {task.name} (Profit: {task.profit})")
            
        print("\n" + "="*50)
        print("❌ MISSED TASKS (Constraints Not Met)")
        print("="*50)
        for task in self.missed_tasks:
            print(f"- {task.name} (Needed {task.duration}h by {task.deadline}:00)")

        print("\n" + "="*50)
        print(f"💰 TOTAL OPTIMIZED PROFIT: {self.total_profit}")
        print("="*50 + "\n")

    def export_to_csv(self):
        os.makedirs('outputs', exist_ok=True)
        with open('outputs/schedule_report.csv', mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(['Task ID', 'Task Name', 'Start Time', 'End Time', 'Profit'])
            for task, start, end in self.scheduled_tasks:
                writer.writerow([task.task_id, task.name, start, end, task.profit])
        print("✅ Report successfully exported to outputs/schedule_report.csv")


if __name__ == "__main__":
    scheduler = TaskScheduler()
    
    # Sample Dataset: (ID, Name, Duration, Deadline, Priority, Profit)
    scheduler.add_task(Task("T1", "Database Migration", 2, 4, 1, 100))
    scheduler.add_task(Task("T2", "API Integration", 1, 2, 2, 50))
    scheduler.add_task(Task("T3", "UI Dashboard Setup", 2, 6, 3, 70))
    scheduler.add_task(Task("T4", "Write Unit Tests", 1, 3, 2, 20))
    scheduler.add_task(Task("T5", "Fix Security Bug", 1, 1, 1, 200))
    
    print("Running Task Scheduler Optimization...\n")
    scheduler.optimize_schedule()
    scheduler.generate_report()
    scheduler.export_to_csv()