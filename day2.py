import re, sys

#Useful functions
with open("day2_input.txt", "r") as file:
    ids = file.readline().split(",")

def split_id(id_pair):
    start_and_finish = id_pair.split("-")
    start, finish = int(start_and_finish[0]), int(start_and_finish[1])
    return start, finish

#Test cases
all_tests = ["11-22", "95-115", "998-1012", "1188511880-1188511890", "222220-222224", "1698522-1698528", "446443-446449", "38593856-38593862"]

#Solution to part 1
def part1(ids):
    id_sum = 0
    for id in ids:
        start, finish = split_id(id)
        for id in range(start, finish + 1):
            if re.match("^(.*)\\1$", str(id)):
                id_sum += id

    print("The sum of all invalid ids is:", id_sum)

#Solution to part 2
def part2(ids):
    id_sum = 0
    for id in ids:
        start, finish = split_id(id)
        for id in range(start, finish + 1):
            if re.match("^(.*)\\1+$", str(id)):
                id_sum += id

    print("The sum of all invalid ids is:", id_sum)


if __name__ == "__main__":
    try:
        run_mode = sys.argv[1]
        if run_mode == "1":
            print("Running solution for part 1 ...")
            part1(ids)
        
        elif run_mode == "2":
            print("Running solution for part 2 ...")
            part2(ids)
    
    except:
        part2(all_tests)
