import heapq
class Node:
    def __init__(self,name,age,date,severity):
        self.name = name
        self.age = age
        self.date = date
        self.severity = severity

    def __repr__(self):
        return f"Node(name={self.name}, age={self.age}, date={self.date}, severity={self.severity})"


class Pqueue:
    def __init__(self):
        self.pq = []
    def addpat(self,patient):
        priority = (patient.name,-patient.age,-patient.severity)
        heapq.heappush(self.pq,(priority,patient))
        print(f"Added: {patient}")

    def peek(self):
        if not self.pq:
            print("Priority queue is empty")
            return None
        _, patient = self.pq[0]
        print(f"Next patient in line:\n"
          f"   Name: {patient.name}\n"
          f"   Age: {patient.age}\n"
          f"   Date: {patient.date}\n"
          f"   Severity: {patient.severity}")
        return patient
    

    def delete(self):
        if not self.pq:
            print("No patients in the queue.")
            return None
        priority, patient = heapq.heappop(self.pq)
        print(f"Next patient: {patient}")
        return patient

    def display(self):
        sorted_patients = sorted(self.pq, key=lambda x: x[0])
        print("Current patient list (priority order):")
        for _, patient in sorted_patients:
            print(f"-{patient}")

min1 = Pqueue()
while True:
    print("\n--- Priority Queue Menu ---")
    print("1 = Insert patient")
    print("2 = Delete patient")
    print("3 = Peek next patient")
    print("4 = Display all patients")
    print("5 = Exit")

    choice = int(input("Enter your choice: "))
    if choice == 1:
        name = input("Enter patient name: ")
        age = int(input("Enter patient age: "))
        date = input("Enter arrival date: ")
        severity = int(input("Enter severity (1-10): "))
        patient = Node(name, age, date, severity)
        min1.addpat(patient)
    elif choice == 2:
        min1.delete()
    elif choice == 3:
        min1.peek()
    elif choice == 4:
        min1.display()
    elif choice == 5:
        print("Exiting...")
        break
    else:
        print("Invalid choice")

'''def peek(self):
        if not self.pq:
            print('priority queue is empty' )
            return None
        priority, patient = self.pq[0]
        print(f"Next patient in line is {patient}")
        return patient'''


#circular queue task manager 
'''from collections import deque
class Task:
    def __init__(self,name,deadline):
        self.name = name
        self.deadline = deadline

    def __repr__(self):
        return f"Task(name={self.name}, deadline={self.deadline})"
        
class circular_queue:
    def __init__(self,size):
        self.size = size
        self.q = deque(maxlen = size)#circular queue
    def enqueue(self,task):
        if len(self.q)==self.size:
            print("queue is full. Cannot insert.")
        else:
            self.q.append(task)
            print(f" {task} inserted")

    def dequeue(self):
        if len(self.q)==0:
            print("queue is empty. No tasks are left to complete.")
        else:
            remove = self.q.popleft()
            print(f" {remove} is completed")

    def peek(self):
        if len(self.q) == 0:
            print("Queue is empty")
            return None
        print(f"Next task: {self.q[0]}")
        return self.q[0] 

    def display(self):
        if len(self.q)==0:
            print("queue is empty")
        else:
            print("current task left to complete: ")
            for task in list(self.q):
                print(f"   - {task}")

            

cq = circular_queue(int(input("enter no. of tasks: ")))
while True:
    print("\n--- Priority Queue Menu ---")
    print("1 = Insert task")
    print("2 = Complete task")
    print("3 = view task")
    print("4 = Display all task")
    print("5 = Exit")

    choice = int(input("Enter your choice: "))
    if choice == 1:
        name = input("enter task name: ")
        deadline = int(input("enter deadline: "))
        task = Task(name, deadline)
        cq.enqueue(task)
    elif choice == 2:
        cq.dequeue()
    elif choice == 3:
        cq.peek()
    elif choice == 4:
        cq.display()
    elif choice == 5:
        print("Exiting...")
        break
    else:
        print("Invalid choice")'''
#Traffic Signal Control System using Queue
'''from collections import deque

car_queue = deque()
signal    = "GREEN"
cleared   = 0

def show_signal():
    icon = "GREEN [GO]" if signal == "GREEN" else "RED [STOP]"
    print(f"  Signal: {icon}  |  Cars waiting: {len(car_queue)}  |  Cleared: {cleared}")

def add_car(plate):
    car_queue.append(plate)
    print(f"  Car {plate} joined the queue.")

def release_car():
    global cleared
    if signal == "RED":
        print("  Signal is RED — cars cannot move. Waiting for pedestrian to finish.")
        return
    if not car_queue:
        print("  No cars waiting.")
        return
    plate = car_queue.popleft()
    cleared += 1
    print(f"  [GO] {plate} passed through. ({len(car_queue)} cars still waiting)")

def pedestrian_cross():
    global signal
    if signal == "RED":
        print("  Pedestrian already crossing. Please wait.")
        return
    signal = "RED"
    print("  Pedestrian crossing — signal turned RED. Cars must stop.")
    input("  (Press Enter when pedestrian has finished crossing...)")
    signal = "GREEN"
    print("  Pedestrian done — signal back to GREEN.")

def display_queue():
    if not car_queue:
        print("  No cars in queue.")
    else:
        print("  Car queue (front -> rear):", " -> ".join(car_queue))

print("\n=== Traffic Signal (One-Way Road) ===\n")

while True:
    show_signal()
    print("1 = Car arrives  2 = Release next car  3 = Pedestrian crossing  4 = View queue  5 = Exit")
    choice = input("Choice: ").strip()

    if choice == "1":
        plate = input("  Car plate: ").strip().upper()
        add_car(plate)
    elif choice == "2":
        release_car()
    elif choice == "3":
        pedestrian_cross()
    elif choice == "4":
        display_queue()
    elif choice == "5":
        print("Exiting Traffic System.")
        break
    else:
        print("  Invalid choice.")'''
        
#Online Food Order Processing System
'''from collections import deque

orders    = deque()
delivered = []
order_id  = 1

def place_order():
    global order_id
    customer = input("  Customer name: ").strip()
    item     = input("  Item ordered: ").strip()
    orders.append({"id": order_id, "customer": customer, "item": item, "status": "Placed"})
    print(f" Order #{order_id} placed — {customer} ordered '{item}'")
    order_id += 1

def process_next():
    if not orders:
        print("  No orders to process.")
        return

    o = orders[0]

    if o["status"] == "Placed":
        o["status"] = "Preparing"
        print(f" Order #{o['id']} ({o['item']}) is now being prepared...")

    elif o["status"] == "Preparing":
        o["status"] = "Ready"
        print(f" Order #{o['id']} ({o['item']}) is READY!")

    elif o["status"] == "Ready":
        o["status"] = "Delivered"
        delivered.append(orders.popleft())
        print(f" Order #{o['id']} ({o['item']}) delivered to {o['customer']}!")

def view_queue():
    if not orders:
        print("  No active orders.")
        return
    print(f"\n  Active orders ({len(orders)}):")
    for o in orders:
        print(f"    #{o['id']} | {o['customer']} | {o['item']} | {o['status']}")

def view_delivered():
    if not delivered:
        print("  No deliveries yet.")
        return
    print(f"\n  Delivered orders ({len(delivered)}):")
    for o in delivered:
        print(f"    #{o['id']} | {o['customer']} | {o['item']}")

#MENU
print("=== Food Order System ===\n")

while True:
    print("\n1 = Place order")
    print("2 = Process next order")
    print("3 = View active orders")
    print("4 = View delivered orders")
    print("5 = Exit")

    choice = input("\nChoice: ").strip()

    if choice == "1":
        place_order()
    elif choice == "2":
        process_next()
    elif choice == "3":
        view_queue()
    elif choice == "4":
        view_delivered()
    elif choice == "5":
        print("Exiting. Goodbye!")
        break
    else:
        print("  Invalid choice.")'''


#CPU Scheduling Simulator (FCFS using Queue)
'''from collections import deque

class Process:
    def __init__(self, pid, instruction):
        self.pid         = pid
        self.instruction = instruction   # e.g. "ADD 5 3"

    def __repr__(self):
        return f"Process(pid={self.pid}, instruction='{self.instruction}')"


class CPUSimulator:
    def __init__(self):
        self.ready_queue = deque()
        self.completed   = []

    #QUEUE OPERATIONS

    def enqueue(self, process):
        self.ready_queue.append(process)
        print(f"  Loaded into ready queue: {process}")

    def peek(self):
        if not self.ready_queue:
            print("  Ready queue is empty.")
            return None
        print(f"  Next process: {self.ready_queue[0]}")
        return self.ready_queue[0]

    def display(self):
        if not self.ready_queue:
            print("  Ready queue is empty.")
            return
        print("  Ready queue (front → rear):")
        for p in self.ready_queue:
            print(f"    - {p}")

    #FETCH → DECODE → EXECUTE

    def fetch(self, process):
        print(f"\n  [FETCH]   Retrieved '{process.pid}' from memory.")
        print(f"            Instruction: '{process.instruction}'")
        return process.instruction

    def decode(self, instruction):
        parts = instruction.strip().split()
        op    = parts[0].upper()
        args  = parts[1:]
        print(f"  [DECODE]  Operation = {op}, Operands = {args}")
        return op, args

    def execute(self, op, args):
        print(f"  [EXECUTE] Running {op} on {args}...")

        try:
            if op == "ADD":
                result = sum(int(a) for a in args)
                print(f"            Result: {' + '.join(args)} = {result}")

            elif op == "SUB":
                result = int(args[0]) - int(args[1])
                print(f"            Result: {args[0]} - {args[1]} = {result}")

            elif op == "MUL":
                result = int(args[0]) * int(args[1])
                print(f"            Result: {args[0]} x {args[1]} = {result}")

            elif op == "DIV":
                if int(args[1]) == 0:
                    print("            Error: Division by zero!")
                else:
                    result = int(args[0]) / int(args[1])
                    print(f"            Result: {args[0]} / {args[1]} = {result}")

            elif op == "PRINT":
                print(f"            Output: {' '.join(args)}")

            else:
                print(f"            Unknown operation '{op}' — skipping.")

        except (ValueError, IndexError):
            print("            Error: Invalid operands.")

    def run_next(self):
        if not self.ready_queue:
            print("  Ready queue is empty. Nothing to run.")
            return

        process = self.ready_queue.popleft()
        print(f"\n--- Running {process.pid} ---")

        instruction      = self.fetch(process)
        op, args         = self.decode(instruction)
        self.execute(op, args)

        self.completed.append(process)
        print(f"  [DONE]    {process.pid} completed.\n")

    def show_completed(self):
        if not self.completed:
            print("  No processes completed yet.")
            return
        print(f"  Completed processes ({len(self.completed)}):")
        for p in self.completed:
            print(f"    - {p}")


#MAIN MENU

cpu = CPUSimulator()

print("=== CPU Simulator ===")
print("Instruction examples:  ADD 5 3 | SUB 10 4 | MUL 6 7 | DIV 20 4 | PRINT Hello")

while True:
    print("\n--- CPU FCFS Menu ---")
    print("1 = Load process into queue")
    print("2 = Run next process (Fetch → Decode → Execute)")
    print("3 = Peek next process")
    print("4 = Display ready queue")
    print("5 = View completed processes")
    print("6 = Exit")

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        pid         = input("  Process ID (e.g. P1): ").strip()
        instruction = input("  Instruction (e.g. ADD 5 3): ").strip()
        cpu.enqueue(Process(pid, instruction))

    elif choice == "2":
        cpu.run_next()

    elif choice == "3":
        cpu.peek()

    elif choice == "4":
        cpu.display()

    elif choice == "5":
        cpu.show_completed()

    elif choice == "6":
        print("Exiting CPU Simulator.")
        break

    else:
        print("  Invalid choice.")'''
