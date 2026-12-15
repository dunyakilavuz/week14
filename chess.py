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