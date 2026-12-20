"""Save the Penny - Personal Expense Tracker (Version 2: one class holds everything)."""
import datetime

import matplotlib.pyplot as plt
import pandas as pd

import utils


class ExpenseTracker:
    """Keeps the budget, the expense list, Piggy's mood and the badges."""

    FILE_NAME = "expenses.csv"

    def __init__(self, budget):
        self.budget = budget
        self.expenses = []                 # list of dictionaries

    # ---------- file handling ----------
    def load(self):
        try:
            data = pd.read_csv(self.FILE_NAME)
        except FileNotFoundError:
            print("No earlier file found - starting a new month.")
            return
        except pd.errors.EmptyDataError:
            print("The file is empty - starting a new month.")
            return
        bad = 0
        for record in data.to_dict("records"):
            try:
                amount = float(record["amount"])
                category = str(record["category"]).strip().title()
                if amount <= 0 or category not in utils.CATEGORIES:
                    raise ValueError
                note = record.get("note", "")
                self.expenses.append({
                    "date": str(record["date"]),
                    "amount": amount,
                    "category": category,
                    "note": "" if pd.isna(note) else str(note),
                })
            except (KeyError, ValueError):
                bad += 1
        print(f"Loaded {len(self.expenses)} expense(s).", f"({bad} bad row(s) skipped)" if bad else "")

    def save(self):
        try:
            frame = pd.DataFrame(self.expenses, columns=["date", "amount", "category", "note"])
            frame.to_csv(self.FILE_NAME, index=False)
            print(f"Saved to {self.FILE_NAME}.")
        except OSError as err:
            print("Save failed:", err)

    # ---------- features ----------
    def add(self):
        amount = utils.read_amount("Enter amount: ")
        category = utils.read_category()
        note = input("Enter note: ").strip()
        today = datetime.date.today().strftime("%Y-%m-%d")
        self.expenses.append({"date": today, "amount": amount, "category": category, "note": note})
        print("Expense added.")

    def show(self):
        if len(self.expenses) == 0:
            print("Nothing to show yet.")
            return
        print("-" * 52)
        print(f"{'#':<3}{'Date':<12}{'Amount':>9}  {'Category':<9}Note")
        print("-" * 52)
        for number, item in enumerate(self.expenses, 1):
            print(f"{number:<3}{item['date']:<12}{utils.money(item['amount']):>9}  "
                  f"{item['category']:<9}{item['note']}")
        print("-" * 52)

    def total(self):
        return sum(item["amount"] for item in self.expenses)

    def percent(self):
        return self.total() / self.budget * 100

    def summary(self):
        print("Total spent :", utils.money(self.total()))
        print("Money left  :", utils.money(self.budget - self.total()))
        print(f"Budget used : {self.percent():g}%")
        if self.expenses:
            by_cat = pd.DataFrame(self.expenses).groupby("category")["amount"].sum()
            print("By category :", ", ".join(f"{c} {utils.money(v)}" for c, v in by_cat.items()))

    def mood(self):
        mood, message = utils.find_mood(self.percent())
        print(f"Piggy is {mood}: {message}")

    def badges(self):
        n = len(self.expenses)
        earned = []
        if n >= 1:
            earned.append("First Step")
        if n >= 10:
            earned.append("Record Keeper")
        if n >= 10 and self.percent() < 80:
            earned.append("Smart Saver")
        print("Badges:", ", ".join(earned) if earned else "No badges yet - add your first expense!")

    def pie(self):
        if not self.expenses:
            print("No data for a chart yet.")
            return
        totals = pd.DataFrame(self.expenses).groupby("category")["amount"].sum()
        fig, ax = plt.subplots(figsize=(6, 6))
        ax.pie(totals.values, labels=totals.index, autopct="%1.0f%%", startangle=140,
               wedgeprops={"edgecolor": "white"})
        ax.set_title("Where my money went")
        fig.savefig("pie_chart.png")
        print("Chart saved as pie_chart.png")
        plt.show()


def show_menu():
    print("\n===== SAVE THE PIGGY =====")
    print("1. Add expense")
    print("2. Show expenses")
    print("3. Summary")
    print("4. Piggy's mood")
    print("5. My badges")
    print("6. Pie chart")
    print("0. Save and exit")


def main():
    print("*** Save the Penny ***")
    tracker = ExpenseTracker(utils.read_amount("Enter monthly budget: "))
    tracker.load()
    running = True
    while running:
        show_menu()
        choice = input("Enter your choice: ").strip()
        if choice == "1":
            tracker.add()
        elif choice == "2":
            tracker.show()
        elif choice == "3":
            tracker.summary()
        elif choice == "4":
            tracker.mood()
        elif choice == "5":
            tracker.badges()
        elif choice == "6":
            tracker.pie()
        elif choice == "0":
            tracker.save()
            print("Bye! See you next month.")
            running = False
        else:
            print("Please choose a number from the menu (0-6).")


if __name__ == "__main__":
    main()
