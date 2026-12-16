results = [
    ("Paxtakor", "Navbahor", 2, 1),
    ("Bunyodkor", "Paxtakor", 0, 0),
    ("Navbahor", "Bunyodkor", 3, 2)
]

points = {}

for home, away, home_goals, away_goals in results:

    if home not in points:
        points[home] = 0
    if away not in points:
        points[away] = 0


    if home_goals > away_goals:
        points[home] += 3
    elif away_goals > home_goals:
        points[away] += 3
    else:
        points[home] += 1
        points[away] += 1


standings = sorted(points.items(), key=lambda x: x[1], reverse=True)

for rank in range(len(standings)):
    team, pts = standings[rank]
    label = "pt" if pts == 1 else "pts"
    print(f"{rank + 1}. {team} - {pts} {label}")