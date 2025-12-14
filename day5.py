import sys

test_ranges = ["3-5",
               "10-14",
               "16-20",
               "12-18",]

test_ids = [1, 5, 8, 11, 17, 32]

with open("day5_input.txt", "r") as file:
    r = file.readlines()

empty_line = r.index("\n")
all_ranges = r[:empty_line]
ids = [int(a) for a in r[empty_line+1 :]]

def sorted_tuples(all_ranges):
    tuples = []
    for r in all_ranges:
        splits = r.split("-")
        lower_bound = int(splits[0])
        upper_bound = int(splits[1]) + 1
        tuples.append((lower_bound, upper_bound))
    tuples.sort(key= lambda x: x[0])
    return tuples

def create_optimal_ranges(tuples):
    i = 1
    t1 = tuples[0]
    t2 = tuples[1]
    optimal_ranges = []

    while i < len(tuples):
        join_result = join_tuples(t1, t2)

        if join_result != None:
            t1 = join_result
            i += 1
            if i < len(tuples):
                t2 = tuples[i]
            else:
                optimal_ranges.append(join_result)

        else:
            optimal_ranges.append(t1)
            t1 = t2
            i += 1
            t2 = tuples[i]
    return optimal_ranges

def part1(all_ranges, ids):

    tuples = sorted_tuples(all_ranges)

    optimal_ranges = create_optimal_ranges(tuples)
    
    total = 0
    for id in ids:
        for r in optimal_ranges:
            if id >= r[0] and id <= r[1]:
                total += 1
                continue  
    print(total)


def join_tuples(t1, t2):

    if t1[1] >= t2[0]:
        new_tuple = (min(t1[0], t2[0]), max(t1[1], t2[1]))
        return new_tuple
    else:
        return None
    
def part2(all_ranges):

    tuples = sorted_tuples(all_ranges)

    optimal_ranges = create_optimal_ranges(tuples)

    total = 0

    for r in optimal_ranges:
        total += r[1] - r[0]
    print(total)

if __name__ == "__main__":
    try:
        run_mode = sys.argv[1]
        if run_mode == "1":
            print("Running solution for part 1 ...")
            part1(all_ranges, ids)
        
        elif run_mode == "2":
            print("Running solution for part 2 ...") 
            part2(all_ranges)
    except:
        part2(test_ranges)
