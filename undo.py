import sys, shutil, json

with open(sys.argv[1]) as f:
    moves = json.load(f)

for m in reversed(moves):
    shutil.move(m["dst"], m["src"])
print("No. of files undone:", len(moves))