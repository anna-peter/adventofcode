from pathlib import Path
import queue
import deque

# True = run on the small example (test.txt), False = run on the real puzzle input (input.txt)
TEST = True

# the input files sit next to this script, so it works no matter where you run it from
path = Path(__file__).parent / ("test.txt" if TEST else "input.txt")

# initialize variables
result = 0

# go through every line
# create an inventory of all the starting points. so if a pos has a robot, remember it? 
robots = []
with open(path, "r") as f:
    arr = []
    for line in f:
        clean_line = line.strip()
        print("adding "+clean_line)
        row = []
        for char in clean_line:
            row.append(char)
            if char == "@":
                robots.append((len(arr), len(row)-1)) # save robot pos. 



        arr.append(row)
        # print(arr)

# do some sort of bfs, greedily take whichever shelter is closest. but just one prob: if we take the first shelter but that was acc the only option for the next robot, we have an issue and have to reassign that shelter
# in that case, remove the first robot and do bfs again
# ofc this is greedy & dumb - but probs the most efficient. otherwise we'd have to explore all paths for all which leads to too much overhead

def bfs(arr, start_i, start_j):
    rows, cols = len(arr), len(arr[0])
    
    visited = {(start_i, start_j)}
    queue = deque([(start_i, start_j)])
    dirs = [(0, 1), (1, 0), (0, -1), (-1, 0)] # right, down, left, up

    for dr, dc in dirs:
        new_r, new_c = start_i + dr, start_j + dc
        if 0 <= new_r < rows and 0 <= new_c < cols and arr[new_r][new_c] != "#" and (new_r, new_c) not in visited:
            queue.append((new_r, new_c))
            visited.add((new_r, new_c))



for start_i, start_j in robots:
    bfs(arr, start_i, start_j)

print("result: " + str(result))
