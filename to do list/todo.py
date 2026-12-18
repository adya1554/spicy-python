checklist = ["T1","T2","T3","T4","T5"]
completed_tasks = []
incompleted_tasks = []
is_done = 1
for i in checklist:
    print(f"did you compited {i}")
    is_done = input("True=1 false= 0: ")
    if is_done == '1':
        completed_tasks.append(i)
    else:
        incompleted_tasks.append(i)
print(f"complted tasks of the day : {completed_tasks}")
print(f"incomplite task of the day : {incompleted_tasks}")

