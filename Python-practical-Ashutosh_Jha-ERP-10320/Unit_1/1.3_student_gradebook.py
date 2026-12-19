# Name: Ashutosh Jha
# Roll Number: ERP-10320
# Unit: 1
# Question: 1.3

students = []
n = int(input("Enter number of students: "))

for i in range(n):
    print(f"\nStudent {i + 1}")
    roll_no = input("Roll number: ")
    name = input("Name: ")
    marks = tuple(float(input(f"Marks in subject {j + 1}: ")) for j in range(4))
    students.append((roll_no, name, marks))

print("\n--- STUDENT RESULTS ---")
results = []
subject_totals = [0, 0, 0, 0]
pass_all = 0

for roll, name, marks in students:
    total = sum(marks)
    percentage = total / 4
    grade = ("A" if percentage >= 80 else
             "B" if percentage >= 70 else
             "C" if percentage >= 60 else
             "D" if percentage >= 40 else "F")
    if all(mark >= 33 for mark in marks):
        pass_all += 1
    for j in range(4):
        subject_totals[j] += marks[j]
    results.append((name, percentage, total, grade))
    print(f"{roll} | {name} | Total: {total:.1f}/400 | "
          f"Percentage: {percentage:.2f}% | Grade: {grade}")

if students:
    topper = max(results, key=lambda x: x[1])
    lowest = min(results, key=lambda x: x[1])
    ranked = tuple(item[0] for item in sorted(results, key=lambda x: x[1], reverse=True))
    print("\nClass topper:", topper[0], f"({topper[1]:.2f}%)")
    print("Lowest scorer:", lowest[0], f"({lowest[1]:.2f}%)")
    print("Subject-wise averages:", tuple(round(x / n, 2) for x in subject_totals))
    print("Students passing all subjects:", pass_all)
    print("Ranked names:", ranked)
else:
    print("No student records were entered.")
