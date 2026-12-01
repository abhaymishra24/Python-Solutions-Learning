
import random
import json
import os
from tabulate import tabulate


class Issue:

    def __init__(self, issue_id, faculty, classroom, describe, priority="High", staff="Unassigned", status="Pending"):
        self.id = issue_id
        self.faculty = faculty
        self.classroom = classroom
        self.describe = describe
        self.priority = priority
        self.staff = staff
        self.status = status

    def to_dict(self):
        return {
            "id": self.id,
            "faculty": self.faculty,
            "classroom": self.classroom,
            "describe": self.describe,
            "priority": self.priority,
            "staff": self.staff,
            "status": self.status
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            data["id"],
            data["faculty"],
            data["classroom"],
            data["describe"],
            data["priority"],
            data["staff"],
            data["status"]
        )


class ClassCare:

    FILE_PATH = "issues.json"

    staff_members = [
        "Billu Mistri",
        "Papu Electrican",
        "Alankriti",
        "Aarchi",
        "Akshit"
    ]

    def __init__(self):
        self.issues = self.load_issues()

    def load_issues(self):
        if os.path.exists(self.FILE_PATH):
            try:
                with open(self.FILE_PATH, "r") as file:
                    data = json.load(file)

                return [Issue.from_dict(item) for item in data]

            except (json.JSONDecodeError, KeyError, TypeError) as error:
                print("Unable to load issue data:", error)
                return []

        return []

    def save_issues(self):
        with open(self.FILE_PATH, "w") as file:
            json.dump(
                [issue.to_dict() for issue in self.issues],
                file,
                indent=4
            )

    def generate_issue_id(self):
        while True:
            issue_id = random.randint(1000, 9999)

            if not any(issue.id == issue_id for issue in self.issues):
                return issue_id

    def report_new_issues(self):
        faculty = input("Enter your name: ")
        classroom = input("Enter the room number: ")
        describe = input("Describe the issue: ")

        issue = Issue(
            self.generate_issue_id(),
            faculty,
            classroom,
            describe,
            priority="High",
            staff=random.choice(self.staff_members),
            status="Pending"
        )

        self.issues.append(issue)
        self.save_issues()

        print("\nIssue Reported Successfully!")
        print("Issue ID:", issue.id)
        print("Faculty:", issue.faculty)
        print("Classroom:", issue.classroom)
        print("Description:", issue.describe)
        print("Assigned Staff:", issue.staff)
        print("Status:", issue.status)

    def view_all_issues(self):
        if len(self.issues) == 0:
            print("No issues registered yet.")
            return

        table = []

        for issue in self.issues:
            table.append([
                issue.id,
                issue.faculty,
                issue.classroom,
                issue.describe,
                issue.priority,
                issue.staff,
                issue.status
            ])

        headers = [
            "Issue ID",
            "Faculty",
            "Classroom",
            "Description",
            "Priority",
            "Assigned Staff",
            "Status"
        ]

        print("\nALL REGISTERED ISSUES\n")
        print(tabulate(table, headers=headers, tablefmt="grid"))

    def update_issues(self):
        if len(self.issues) == 0:
            print("No issues are registered yet!")
            return

        try:
            search_id = int(input("Enter the Issue ID: "))
        except ValueError:
            print("Please enter a valid numeric Issue ID!")
            return

        issue = None

        for item in self.issues:
            if item.id == search_id:
                issue = item
                break

        if issue is None:
            print("Issue ID not found!")
            return

        print("Issue Found!")

        while True:
            print("""
------------------------------
        UPDATE ISSUE
------------------------------
1. Update Description
2. Update Priority
3. Update Status
4. Back to Main Menu
------------------------------
""")

            try:
                ope = int(input("Enter your choice: "))
            except ValueError:
                print("Please enter a valid number-")
                continue

            if ope == 1:
                issue.describe = input("Enter New Description: ")
                self.save_issues()
                print("Description Updated Successfully!")

            elif ope == 2:
                priority = input("Enter New Priority (High/Medium/Low): ").capitalize()

                if priority in ["High", "Medium", "Low"]:
                    issue.priority = priority
                    self.save_issues()
                    print("Priority Updated Successfully!")
                else:
                    print("Invalid priority!")

            elif ope == 3:
                status = input("Enter New Status (Pending/In Progress/Resolved): ").title()

                if status in ["Pending", "In Progress", "Resolved"]:
                    issue.status = status
                    self.save_issues()
                    print("Status Updated Successfully!")
                else:
                    print("Invalid status!")

            elif ope == 4:
                break

            else:
                print("Invalid choice!")

    def main(self):
        while True:
            print("""
    --------------------------------------------------------------
                            CLASS CARE
    --------------------------------------------------------------

    1. Report New Issues
    2. View All Issues
    3. Update Issue
    4. Exit

    --------------------------------------------------------------
""")

            try:
                ope = int(input("Enter the Choice: "))
            except ValueError:
                print("Please enter a valid number!")
                continue

            if ope == 4:
                print("""
====================================================
        Thank you for using Class Care
====================================================
""")
                break

            elif ope == 1:
                self.report_new_issues()

            elif ope == 2:
                self.view_all_issues()

            elif ope == 3:
                self.update_issues()

            else:
                print("Invalid option. Please choose a valid input.")


if __name__ == "__main__":
    app = ClassCare()
    app.main()
