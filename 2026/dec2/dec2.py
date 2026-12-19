from pathlib import Path

# True = run on the small example (test.txt), False = run on the real puzzle input (input.txt)
TEST = False

# the input files sit next to this script, so it works no matter where you run it from
path = Path(__file__).parent / ("test.txt" if TEST else "input.txt")


# input is always roygbv, repeated 
# so probs we can do a map of curr -> whatever color that we store, and then each color we read in, take the distance from that map and add it to our final sum

# map = {('r', 'y'):2}
# map.get((curr,next))
# ugliest code but it works and is handwritten so whatever
colors = list('roygbvroygbv')
robot_map = {}
for start_idx, start_col in enumerate(colors):
    for idx,col in enumerate(colors[start_idx:]):
        if (start_col,col) not in robot_map:
            # print(f"adding {start_col},{col} with dist {idx}")
            robot_map[(start_col,col)]=idx
        if start_col == col:
            robot_map[(start_col,col)]=6


        

print(robot_map)

# initialize variables
result = 0

# go through every line
with open(path, "r") as f:
    for line in f:
        line = line.strip()
        directions = list(line)
        print(directions)

curr = 'r'
for dir in directions:
    print(f"at {curr} and going to {dir} w robot map {robot_map[(curr,dir)]}")
    result += robot_map[(curr,dir)]
    curr = dir



print("result: " + str(result))
