# the task: 
# algo appends the n letters starting from pos n, in reverse order, until the minimum password length is reached
# then just read it out w/ password start and len
# min password len = start + len, thats how long we have to do the algo for
# 
# part 2: probs adding that many digits will break the brute force approach.... 
# yep. so in essence there is always some overlap right? like w n=2, the first letter we add will be the last letter we add for n=3
# so w n=3, the last letter is the first we added w n=2
# n=4, last letter is the second we added w n=3 (?) 
# looks like dp / memoization

from pathlib import Path

# True = run on the small example (test.txt), False = run on the real puzzle input (input.txt)
TEST = True

# the input files sit next to this script, so it works no matter where you run it from
path = Path(__file__).parent / ("test.txt" if TEST else "input.txt")

# initialize variables
result = 0

# go through every line
with open(path, "r") as f:
    lines = [line.strip() for line in f]

data = {}
for key, val in [line.split(':') for line in lines]:
    data[key] = val
print(data)
pw_start = int(data['Password start']) + 100000000000000 # estupido
pw_length = int(data['Password length'])
min_length = pw_start + pw_length
# print(min_length)

# start algo at n=1, always take pos of n-1 so as to start at 0
n = 1
password_string = data['Seed'].strip()
# print("seed: " + password_string)
while len(password_string) < min_length:
    # print("adding this in reverse "+ password_string[n-1:(n-1+n)] + " to the password string")
    password_string += ''.join(reversed(password_string[n-1:(n-1+n)]))
    n += 1

result = password_string[pw_start-1:pw_start+pw_length-1]

# print("intermediate: " + password_string)
print("result: " + str(result))
# print("abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeacc"[59])



