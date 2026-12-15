games = []
with open("lichess_games.csv", "r") as f:
    for line in f:
        games.append(line.strip().split(","))

header = games.pop(0)
print(len(games))
print(header)

W = header.index("winner")
T = header.index("turns")

first = games[0]
print(first[W], first[T])

print("-" * 10)
wins = {}
for game in games:
    side = game[W]
    if side in wins:
        wins[side] = wins[side] + 1
    else:
        wins[side] = 1

print(wins)

for side in wins:
    percent = wins[side] / len(games) * 100
    print(f"{side:<6} {wins[side]:>7,} {percent:5.1f}%")

V = header.index("victory_status")
print("-" * 10)

ends = {}
for game in games:
    how = game[V]
    if how in ends:
        ends[how] = ends[how] + 1
    else:
        ends[how] = 1

for how in ends:
    percent = ends[how] / len(games) * 100
    print(f"{how:<10} {ends[how]:>7,} {percent:5.1f}%")
print("-" * 10)

T = header.index("turns")

total = 0
shortest = int(games[0][T])
longest = int(games[0][T])
for game in games:
    turns = int(game[T])
    total = total + turns
    if turns < shortest:
        shortest = turns
    if turns > longest:
        longest = turns

print(f"Average : {total / len(games):.1f}")
print(f"Shortest: {shortest}")
print(f"Longest : {longest}")

print("-" * 10)
short = {}
for game in games:
    if int(game[T]) <= 5:
        how = game[V]
        if how in short:
            short[how] = short[how] + 1
        else:
            short[how] = 1
print(short)
print("-" * 10)

M = header.index("moves")

firsts = {}
for game in games:
    first = game[M].split()[0]
    if first in firsts:
        firsts[first] = firsts[first] + 1
    else:
        firsts[first] = 1

print(len(firsts))

print("Most common:")
pairs = []
for move in firsts:
    pairs.append((firsts[move], move))

pairs.sort(reverse=True)

for i in range(3):
    count, move = pairs[i]
    print(f"{i + 1}. {move:<4} {count:>6,}")

print("Least common:")
pairs = []
for move in firsts:
    pairs.append((firsts[move], move))

pairs.sort(reverse=False)

for i in range(3):
    count, move = pairs[i]
    print(f"{i + 1}. {move:<4} {count:>6,}")

print("-" * 10)