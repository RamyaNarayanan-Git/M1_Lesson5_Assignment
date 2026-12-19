
hwTime = int(input("Enter your homework time in minutes: "))
print(hwTime)

if hwTime > 60:
    plan="Start Homework now"
    print("That's a long homework session")
else:
    plan="Finish Homework quickly"
    print("That's a short homework session")

freeTime = input("Is there free time after homework? (yes/no)")
if freeTime == "yes":
    print(" A reminder to pick a hobby!")
else:
    print("")


# ---------- PART 4: summary ----------
print("===== DAILY PLAN =====")
print("Homework Time: ",hwTime," minutes")
print("Plan: ",plan)
print("Free Time: ",freeTime)
