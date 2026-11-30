tasks = []

while True:
    task = input("Add task (or type 'quit'): ")
    if task == 'quit':
        break
    tasks.append(task)

print("\nYour tasks:")
for t in tasks:
    print(f"- {t}")
