time = [list(map(int, input().split())) for _ in range (6)]
total_time = []
for i in range(6):
    total = time[i][0] * 60 + time[i][1]
    total_time.append(total)

count = 0
for i in range(6):
    if total_time[i] > 7*60 + 5:
        count += 1

if count > 2:
    print(":'(")
else:
    print(":)")

        