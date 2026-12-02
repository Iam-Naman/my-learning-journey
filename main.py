import os
os.system('cls' )

import json
import os

chapters = {
    "Physics": [
        "Units and Measurements",
        "Motion in a Straight Line",
        "Motion in a Plane",
        "Laws of Motion",
        "Work, Energy and Power",
        "System of Particles",
        "Gravitation"
    ],

    "Chemistry": [
        "Some Basic Concepts of Chemistry",
        "Structure of Atom",
        "Classification of Elements",
        "Chemical Bonding",
        "Thermodynamics",
        "Organic Chemistry",
        "Hydrocarbons"
    ],

    "Mathematics": [
        "Sets",
        "Relations and Functions",
        "Trigonometric Functions",
        "Complex Numbers",
        "Linear Inequalities",
        "Permutations and Combinations",
        "Binomial Theorem",
        "Sequences and Series"
    ]
}

# Load previously saved progress
if os.path.exists("progress.json"):
    with open("progress.json", "r") as file:
        progress = json.load(file)
else:
    progress = {}


# Function to save progress
def save_progress():
    with open("progress.json", "w") as file:
        json.dump(progress, file, indent=4)


print("===== CHAPTER TRACKER =====")

print("\nAvailable Subjects:")

for subject in chapters:
    print("-", subject)

subject = input("\nEnter your subject: ").title()

if subject in chapters:

    if subject not in progress:
        progress[subject] = {}

    print("\n===== CHAPTER CHECKLIST =====")

    for chapter in chapters[subject]:

        old_status = progress[subject].get(chapter, False)

        if old_status:
            print(f"\n{chapter} [Previously Completed]")
        else:
            print(f"\n{chapter} [Not Completed]")

        answer = input("Completed? (Y/N): ").upper()

        while answer not in ["Y", "N"]:
            answer = input("Please enter Y or N: ").upper()

        progress[subject][chapter] = (answer == "Y")

        # Save after every answer
        save_progress()

    # Display progress
    completed = sum(progress[subject].values())
    total = len(chapters[subject])

    print("\n===== YOUR PROGRESS =====")

    for chapter in chapters[subject]:
        if progress[subject].get(chapter, False):
            print("[✓]", chapter)
        else:
            print("[ ]", chapter)

    print("\nCompleted:", completed)
    print("Total Chapters:", total)
    print("Remaining:", total - completed)

else:
    print("Invalid subject!")
