import sys

with open("day3_input.txt", "r") as file:
    all_banks = file.readlines()
    all_banks = [b.strip() for b in all_banks]


tests = ["987654321111111",
         "811111111111119",
         "234234234234278",
         "818181911112111",]

#Solution for part 1
def part1(banks):
    sum = 0

    for bank in banks:
        k = len(bank)
        first_index = None
        second_index = None
        while first_index == None:
            first = bank.find(max(bank[:k]))
            if first != len(bank)-1:
                first_index = first
            else:
                k -= 1
        second_index = bank[first_index+1:].find(max(bank[first_index+1:]))
        sum += int(bank[first_index] + bank[second_index + first_index + 1])
    print("Total output joltage:", sum)

#Solution for part 2
def part2(banks):
    sum = 0

    for bank in banks:
        remaining = 12
        previous = -1
        joltage = ""
        
        while remaining > 0:
            sub_bank = bank[previous+1:len(bank) - remaining + 1]
            index = sub_bank.find(max(sub_bank))
            joltage += bank[index + previous + 1]
            previous += index + 1
            remaining -= 1
        sum += int(joltage) 
    print("Total output joltage:", sum) 


if __name__ == "__main__":
    try:
        run_mode = sys.argv[1]
        if run_mode == "1":
            print("Running solution for part 1 ...")
            part1(all_banks)
        
        elif run_mode == "2":
            print("Running solution for part 2 ...")
            part2(all_banks)
    
    except:
        part2(tests)