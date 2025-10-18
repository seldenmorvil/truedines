# Truedines - Cycling Manager
# Copyright (c) 2025 Sergio Jiménez-Monferrer
# Licensed under a Non-Commercial Open Source License (see LICENSE file)

import random

# Very simple simulation: calculate time in seconds as a function of stats and profile

def simulate_stage_time(rider, stage_profile, distance_km):
    # base time (seconds) = distance (km) * 60 (i.e., 1 km = 1 minute) -> 60 s/km
    base = distance_km * 60

    # expected skills: stamina, sprint, climb, time_trial (0-100)
    stamina = getattr(rider, 'stamina', 50)
    sprint = getattr(rider, 'sprint', 50)
    climb = getattr(rider, 'climb', 50)
    tt = getattr(rider, 'time_trial', 50)

    # profile modifies importance of a skill
    if stage_profile == 'flat':
        skill = 0.4 * stamina + 0.4 * sprint + 0.2 * tt
    elif stage_profile == 'hilly':
        skill = 0.5 * stamina + 0.3 * climb + 0.2 * sprint
    elif stage_profile == 'mountain':
        skill = 0.6 * stamina + 0.4 * climb
    elif stage_profile == 'tt':
        skill = 0.8 * tt + 0.2 * stamina
    else:
        skill = 0.5 * stamina + 0.3 * sprint + 0.2 * climb

    # converts skill (0-100) to multiplier: better skill-> lower time
    multiplier = 1.0 - (skill - 50) / 500.0  # range approximately 0.9 - 1.1

    # random factor for daily variability: +/- 3%
    rand = random.uniform(0.97, 1.03)

    time_seconds = base * multiplier * rand
    return max(0.0, time_seconds)

# Simulate a complete stage and returns a list (rider_id, time_seconds)
def simulate_stage(db_session, stage, riders):
    results = []
    for r in riders:
        t = simulate_stage_time(r, stage.profile, stage.distance_km)
        results.append((r.id, t))
    # sorts in ascending order by time
    results.sort(key=lambda x: x[1])
    return results
