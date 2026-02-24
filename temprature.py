


print("===== Task 1: Find Maximum and Minimum =====")

temprature = [28,32,35,29,31,27,30]
highest_temp = temprature[0]
lowest_temp = temprature[0]
for i in temprature:
  if i>highest_temp:
    highest_temp = i
  if i<lowest_temp:
    lowest_temp = i
print(f"highest temp = {highest_temp}")
print(f"lowest temp = {lowest_temp}")

print("\n===== Task 2: Count Hot Days =====")
temperatures = [28, 32, 35, 29, 31, 27, 30]

hot_days = 0
for i in temprature:
  if i<=30:
    continue
  hot_days += 1
print(f"hot days (>30): {hot_days}")



print("\n===== Task 3: Alert System =====")

temprature = [28,32,35,40,31,33,30]
hot_days = 0
for day,temp in enumerate(temprature):
  if temp>=40:
    print(f"Alert ! extrem temprature {temp}^c detected on Day {day} ")
    break
  elif temp > 30:
    hot_days +=1
print(f"hot days before alert: {hot_days}")
