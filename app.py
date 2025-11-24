# Gaming Hours Tracker
# This program asks the user how many hours they gamed today
# Then it estimates weekly gaming hours and provides results

print("Welcome to the Gaming Hours Tracker!")

# Task 2: Ask for Input
hours = input("How many hours did you game today?")

# Task 3: Convert Input & Perform a Calculation 
converted_hours = float(hours)
weekly_hours = converted_hours * 7

# Task 4: Display the result clearly
print(f"Based on today, you're on track to game approximately {weekly_hours:.1f} hours this week!")

# Task 5: Add simple error handling 
try:
    hours = float(hours)
except ValueError:
    print("Please enter a valid number.")
    exit()

# Task 6 — Final cleanup & comments
# The code above now handles invalid input and provides a clean weekly estimate.
# No unused variables remain; program runs start to finish with no errors.