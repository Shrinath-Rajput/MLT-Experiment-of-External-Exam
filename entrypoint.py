import os

print("\n===== MLT EXPERIMENT MENU =====")
print("1. Experiment 1")
print("2. Experiment 2")
print("3. Experiment 3")
print("4. Experiment 4")
print("5. Experiment 5")

choice = input("\nEnter experiment number: ")

mapping = {
    "1": "Exp1.py",
    "2": "Exp2.py",
    "3": "Exp3.py",
    "4": "Exp4.py",
    "5": "Exp5.py"
}

if choice in mapping:
    os.system(f"python {mapping[choice]}")
else:
    print("Invalid choice")
