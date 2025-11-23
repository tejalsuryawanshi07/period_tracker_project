from period_tracker import (
    predict_next_period,
    calculate_ovulation_day,
    fertile_window
)

print("🩸 Period & Ovulation Tracker 🩸\n")

last_period = input("Enter last period start date (YYYY-MM-DD): ")
cycle_length = int(input("Enter average cycle length in days: "))

next_period = predict_next_period(last_period, cycle_length)
ovulation = calculate_ovulation_day(last_period, cycle_length)
fertile_start, fertile_end = fertile_window(last_period, cycle_length)

print("\n📅 RESULTS:")
print(f"Next Expected Period: {next_period}")
print(f"Ovulation Day:        {ovulation}")
print(f"Fertile Window:       {fertile_start}  to  {fertile_end}")
