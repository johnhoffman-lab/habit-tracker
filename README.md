# Personal Habit Tracker

A simple, persistent command-line habit tracking tool built in Python.

## Features

- Add and track daily habits with support for past dates
- Automatic current streak calculation
- Statistics dashboard (completion rate, longest streak, average streak)
- Persistent storage using JSON
- Clean interactive menu with input validation and confirmation

## How to Run

1. Clone the repository
2. Navigate to the project folder
3. Run the script: 

```bash
python3 habit_tracker.py
```

## Project Overview & Reflection

I built this project as part of a 6-day weekly programming challenge to move beyond short, daily exercises and create more complete, usable applications. This project gave me valuable practice with object-oriented design, JSON persistence, and date handling with datetime. I struggled with converting those date objects into a JSON-usable format and back again, as it was something I had to learn specifically for this project, but now I better understand how to handle date objects and JSON persistence. I'm particularly happy with my streak calculation logic and my reasoning for how to prioritize habits with the same streak length.

## Technologies Used

- Python 3
- Standard library: datetime, json, pathlib

## Future Enhancements

- Case-insensitive habit names
- Support for weekly/monthly habits
- Multiple completions per period
- Delete habits
- Delete individual completions
- Frequency validation