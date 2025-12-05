with open("day1_input.txt", "r") as file:
    inputs = [line for line in file.readlines()]

position = 50
times_at_0 = 0

#This is the solution for part 1
for input in inputs:
    sign = -1 if input[0] == "L" else 1
    amount = int(input[1:])
    position = (position + (sign*amount))%100
    if position == 0:
        times_at_0 += 1

print(times_at_0)

#This is the solution for part
position = 50
all_times_at_0 = 0

# inputs = ["L68", "L30", "R48", "L5", "R60", "L55", "L1", "L99", "R14", "L82"]

for input in inputs:
    sign = -1 if input[0] == "L" else 1
    amount = int(input[1:])
    if sign == -1:
        val = position - amount
        if val <= 0 and position != 0:
            all_times_at_0 += 1
        all_times_at_0 += (abs(val) // 100) if val < 0 else 0
    else:
        all_times_at_0 += (position + amount)//100
    position = (position + (sign*amount))%100
    
print(all_times_at_0)