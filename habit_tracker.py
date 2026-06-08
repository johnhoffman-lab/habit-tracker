"""
Personal Habit Tracker
A simple command-line habit tracking tool with streak calculation, statistics, and JSON persistence.

Weekly programming project - Week 1
Built as part of weekly Python programming challenges
"""

from datetime import date, timedelta
import json
from pathlib import Path

class Habit:
    """
    Represents the individual habits a user wishes to track.
    Attributes:
        name (str): Name of the habit
        frequency (str): How often the habit should be practiced, defaulting to daily
        completions (set): Set of date objects representing days the user has completed the habit
    """
    def __init__(self, name, frequency = "daily"):
        self.name = name
        self.frequency = frequency
        self.completions = set()

    def mark_complete(self, completion_date = None):
        if completion_date is None: #Default arguments check on import. Setting date.today() as the default argument might cause problems if the user leaves the program running when the day rolls over.
            completion_date = date.today()
        self.completions.add(completion_date)

    def is_completed_on(self, check_date):
        return check_date in self.completions
    
    def get_current_streak(self):
        """
        Calculates the current consecutive streak for this habit
        
        Returns:    int: Number of consecutive days completed, including today. Returns 0 if habit has not been completed today
        """
        if date.today() not in self.completions:
            return 0
        streak = 1
        current_date = date.today() - timedelta(days=1)
        while current_date:
            if self.is_completed_on(current_date):
                streak += 1
                current_date = current_date - timedelta(days=1)
            else:
                break
        return streak


    
class Tracker:
    """
    Manages a collection of habits, handles user updates to the tracker, handles saving/loading using JSON, and calculates and displays streaks and statistics.
    Attributes:
        filename (Path): Full path to the JSON save file
        habits (dict): Maps habit names (str) to Habit object instances
    """
    def __init__(self, filename = "habits.json"):
        script_dir = Path(__file__).parent.resolve()
        self.filename = script_dir / filename
        self.habits = {}
        self.load_habits()

    def add_habit(self, name, frequency = "daily"):
        clean_name = name.strip()
        if clean_name in self.habits:
            print("Habit already exists")
        else:
            self.habits[clean_name] = Habit(clean_name, frequency)

    def mark_complete(self, habit_name, completion_date = None):
        clean_name = habit_name.strip()
        if clean_name in self.habits:
            self.habits[clean_name].mark_complete(completion_date)
        else:
            print("Habit not found")

    def list_habits(self):
        """
        Displays a compact list of habit names to reduce user error in inputting a habit name for updating.
        
        Returns:    None
        """
        if not self.habits:
            print("No habits found")
        else:
            print("Current habits:")
            for habit in self.habits.values():
                print(habit.name)

    def show_habits(self):
        if not self.habits:
            print("No habits found")
            return
        
        print("Habit Tracker\n\nCurrent Habits:")
        for habit in self.habits.values():
            streak = habit.get_current_streak()
            print(f"\nHabit: {habit.name} ({habit.frequency})\nCompletions: {', '.join(sorted(completion.isoformat() for completion in habit.completions)) if habit.completions else "None yet"}\nCurrent streak: {streak} day{"s" if streak > 1 or streak == 0 else ""}")
        
    def show_statistics(self):
        """
        Calculates and displays a compact summary of habit statistics: Total habits tracked, today's completions, today's completion rate, longest streak, and the average streak
        
        Returns:    None
        """
        if not self.habits:
            print("No habits yet")
            return
        completions_today = 0
        longest_streak_habit = None
        longest_streak = 0
        total_streak = 0
        for habit in self.habits.values():
            current_streak = habit.get_current_streak()
            if current_streak > longest_streak: #Gives priority to the first habit added, the logic being that is the most important habit to the user to maintain. An argument could be made for >= to prioritize the latest habit added, as that's the most pressing one at the current time.
                longest_streak_habit = habit
                longest_streak = current_streak
            total_streak += current_streak
            if current_streak > 0:
                completions_today += 1
        print(f"""Habit Tracker - Statistics

Total habits: {len(self.habits)}
Habits completed today: {completions_today}
Overall completion rate today: {(completions_today / len(self.habits)) * 100:.1f}%

Longest current streak: {f"{longest_streak_habit.name} ({longest_streak} day{"s" if longest_streak != 1 else ""})" if longest_streak_habit is not None else "No current streak!"}

Average streak: {total_streak / len(self.habits):.2f} days""")

    def save_habits(self):
        try:
            habit_dict = {}
            for habit in self.habits.values():
                habit_dict[habit.name] = {"name": habit.name, "frequency": habit.frequency, "completions": [completion.isoformat() for completion in sorted(habit.completions)]}
            with open(self.filename, "w") as habit_file:
                json.dump(habit_dict, habit_file, indent=2)
        except Exception as e:
            print("Unable to save habits ", e)
            return
        print(f"Data saved to {self.filename}")

    def load_habits(self):
        if Path(self.filename).exists():
            try:
                with open(self.filename, "r") as habit_file:
                    habit_dict = json.load(habit_file)
                    for habit in habit_dict.values():
                        self.add_habit(habit["name"], habit["frequency"])
                        for completion_date in habit["completions"]:
                            self.mark_complete(habit["name"], date.fromisoformat(completion_date))
            except Exception as e:
                print(f"Could not load habits: {e}. Starting fresh.")
        
if __name__ == "__main__":
    tracker = Tracker()
    while True:
        print("""
================================
     Personal Habit Tracker
================================
1. View all habits
2. View statistics
3. Add new habit
4. Mark habit complete
5. Quit
""")
        user_selection = input("Enter your choice: ")
        print()
        match user_selection:
            case "1":
                tracker.show_habits()
            case "2":
                tracker.show_statistics()
            case "3":
                new_habit = input("Please enter the name of the new habit: ")
                new_frequency = input("Please enter the frequency (press enter for daily): ")
                if new_frequency == "":
                    tracker.add_habit(new_habit)
                else:
                    tracker.add_habit(new_habit, new_frequency)
            case "4":
                tracker.list_habits()
                completed_habit = input("\nWhich habit did you complete? ")
                if completed_habit in tracker.habits:
                    completed_date = input("When did you complete it? Press enter for today's date or use YYYY-MM-DD for a different date. ")
                    try:
                        if completed_date == "":
                            tracker.mark_complete(completed_habit)
                        else:
                            tracker.mark_complete(completed_habit, date.fromisoformat(completed_date))
                    except ValueError:
                        print("Invalid date")
                else:
                    print("Habit not found")
            case "5":
                valid_input = False
                user_input = input("Are you sure you want to quit? (Y)es or (N)o ")
                while not valid_input:
                    if user_input.lower() in ["y", "yes", "n", "no"]:
                        valid_input = True
                    else:
                        user_input = input("Please enter (Y)es to quit or (N)o to continue. ")
                if user_input.lower() in ["y", "yes"]:
                    tracker.save_habits()
                    break
                else:
                    continue
            case _:
                print("Please enter a valid option.")