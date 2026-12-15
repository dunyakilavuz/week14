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

O = header.index("opening_name")

white_wins = {}
black_wins = {}
for game in games:
    opening = game[O]
    if game[W] == "white":
        if opening in white_wins:
            white_wins[opening] += 1
        else:
            white_wins[opening] = 1
    elif game[W] == "black":
        if opening in black_wins:
            black_wins[opening] += 1
        else:
            black_wins[opening] = 1

def top(counts, n):
    pairs = []
    for key in counts:
        pairs.append((counts[key], key))
    pairs.sort(reverse=True)
    for i in range(n):
        count, key = pairs[i]
        print(f"{i + 1}. {key:<45} {count:>4}")

print("WHITE")
top(white_wins, 3)
print("BLACK")
top(black_wins, 3)

print("-" * 10)

WI = header.index("white_id")
BI = header.index("black_id")

players = {}
for game in games:
    for name in (game[WI], game[BI]):
        if name in players:
            players[name] += 1
        else:
            players[name] = 1

print(len(players))
top(players, 5)

once = 0
for name in players:
    if players[name] == 1:
        once += 1

print(f"Played once: {once:,}")

percent = once / len(players) * 100
print(f"Players     : {len(players):,}")
print(f"Played once : {once:,}")
print(f"Percent     : {percent:.1f}%")

print("-" * 10)

WR = header.index("white_rating")
BR = header.index("black_rating")

decisive = 0
upsets = 0
for game in games:
    winner = game[W]
    white = int(game[WR])
    black = int(game[BR])
    if winner != "draw":
        decisive += 1
        if (winner == "white" and white < black) or \
           (winner == "black" and black < white):
            upsets += 1

print(f"{upsets:,} of {decisive:,}")
print(f"{upsets / decisive * 100:.1f}%")

big = 0
big_upsets = 0
for game in games:
    winner = game[W]
    gap = int(game[WR]) - int(game[BR])
    if winner != "draw" and (gap >= 300 or gap <= -300):
        big += 1
        if winner == "white" and gap <= -300:
            big_upsets += 1
        if winner == "black" and gap >= 300:
            big_upsets += 1

print(f"Big gap games : {big:,}")
print(f"Big upsets    : {big_upsets:>5}")
print(f"Percent       : {big_upsets / big * 100:.1f}%")

print("-" * 10)

top_move = ""
for move in firsts:
    if top_move == "" or firsts[move] > firsts[top_move]:
        top_move = move

n = len(games)
print("=" * 34)
print(f"{'LICHESS REPORT':^34}")
print("=" * 34)
print(f"{'Games':<20}{n:>14,}")
print(f"{'Players':<20}{len(players):>14,}")
print("-" * 34)
print(f"{'White wins':<20}{wins['white'] / n * 100:>13.1f}%")
print(f"{'Black wins':<20}{wins['black'] / n * 100:>13.1f}%")
print(f"{'Draws':<20}{wins['draw'] / n * 100:>13.1f}%")
print("-" * 34)
print(f"{'Ends by resign':<20}{ends['resign'] / n * 100:>13.1f}%")
print(f"{'Average turns':<20}{total / n:>14.1f}")
print(f"{'Top first move':<20}{top_move:>14}")
print(f"{'Played once':<20}{once / len(players) * 100:>13.1f}%")
print(f"{'Upsets':<20}{upsets / decisive * 100:>13.1f}%")
print("=" * 34)