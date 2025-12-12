import sys

test = ["..@@.@@@@.",
        "@@@.@.@.@@",
        "@@@@@.@.@@",
        "@.@@@@..@.",
        "@@.@@@@.@@",
        ".@@@@@@@.@",
        ".@.@.@.@@@",
        "@.@@@.@@@@",
        ".@@@@@@@@.",
        "@.@.@@@.@."]

test = [list(s) for s in test]

with open("day4_input.txt", "r") as file:
    all_inputs = file.readlines()

all_inputs = [list(s) for s in all_inputs]

def part1(positions):
    nrows = len(positions)
    ncols = len(positions[0])

    global_counter = 0

    for i in range(nrows):
        for j in range(ncols):
            
            if positions[i][j] == "@":
                local_counter = 0
                #try edge cases
                for n in range(max(0, i-1), min(nrows, i+2)):
                    for m in range(max(0, j-1), min(ncols, j+2)):
                        if (n, m) != (i, j) and positions[n][m] == "@":
                            local_counter += 1
                if local_counter < 4:
                    global_counter += 1
    print(global_counter)

def part2(positions):
    nrows = len(positions)
    ncols = len(positions[0])
    
    continue_search = True
    global_counter = 0

    while continue_search:
    
        removal_indices = []

        for i in range(nrows):
            for j in range(ncols):
                
                if positions[i][j] == "@":
                    local_counter = 0
                    #try edge cases
                    for n in range(max(0, i-1), min(nrows, i+2)):
                        for m in range(max(0, j-1), min(ncols, j+2)):
                            if (n, m) != (i, j) and positions[n][m] == "@":
                                local_counter += 1
                    if local_counter < 4:
                        global_counter += 1
                        removal_indices.append((i,j))
        
        if len(removal_indices) == 0:
            continue_search = False

        for i, j in removal_indices:
            positions[i][j] = "."

    print(global_counter)



if __name__ == "__main__":
    try:
        run_mode = sys.argv[1]
        if run_mode == "1":
            print("Running solution for part 1 ...")
            part1(all_inputs)
        
        elif run_mode == "2":
            print("Running solution for part 2 ...")
            part2(all_inputs)
    except:
        part2(test)

