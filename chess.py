games = []
with open("lichess_games.csv", "r") as f:
    for line in f:
        games.append(line.strip().split(","))

header = games.pop(0)
print(len(games))
print(header)