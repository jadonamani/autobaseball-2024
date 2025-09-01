import itertools

def generate_schedule(teams_per_division, division_count, matches_within_division, matches_outside_division):
    total_teams = teams_per_division * division_count
    teams = [f"Team {i+1}" for i in range(total_teams)]
    divisions = [teams[i:i + teams_per_division] for i in range(0, total_teams, teams_per_division)]
    
    schedule = []
    
    for _ in range(matches_within_division):
        for division in divisions:
            matchups = list(itertools.combinations(division, 2))
            schedule.extend(matchups)
    
    remaining_matchups = []
    for i in range(division_count):
        remaining_matchups.extend(itertools.product(divisions[i], divisions[(i + 1) % division_count]))
    
    for _ in range(matches_outside_division):
        schedule.extend(remaining_matchups)
    
    return schedule

def print_schedule(schedule):
    for week, matchups in enumerate(schedule):
        print(f"Week {week + 1}:")
        for matchup in matchups:
            print(f"- {matchup[0]} vs {matchup[1]}")
        print()

teams_per_division = 4
division_count = 2
matches_within_division = 9
matches_outside_division = 5

schedule = generate_schedule(teams_per_division, division_count, matches_within_division, matches_outside_division)
print_schedule(schedule)
