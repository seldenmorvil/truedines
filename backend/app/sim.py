# Truedines - Cycling Manager
# Copyright (c) 2025 Sergio Jiménez-Monferrer
# Licensed under a Non-Commercial Open Source License (see LICENSE file)

import random

# Very simple simulation: calculate time in seconds as a function of stats and profile

def simulate_stage_time(rider, stage_profile, distance_km,
                        elevation_gain, weather):
    # base time (seconds) = distance (km) * 60 (i.e., 1 km = 1 minute) -> 60 s/km
    base = distance_km * 60

    # expected skills:
      # form, morale (0-10)
      # stamina, punch, sprint, climb, hill, downhill, cobbles, time_trial (0-100)
      # overall_rating (0-100)
      # is_leader (True, False)
    form = getattr(rider, 'form', 5)
    morale = getattr(rider, 'morale', 5)
    stamina = getattr(rider, 'stamina', 50)
    punch = getattr(rider, 'punch', 50)
    sprint = getattr(rider, 'sprint', 50)
    climb = getattr(rider, 'climb', 50)
    hill = getattr(rider, 'hill', 50)
    downhill = getattr(rider, 'downhill', 50)
    cobbles = getattr(rider, 'cobbles', 50)
    time_trial = getattr(rider, 'time_trial', 50)
    overall_rating = getattr(rider, 'overall_rating', 50)
    is_leader = getattr(rider, 'is_leader', False)

    # profile modifies importance of a skill
    if stage_profile == 'flat':
        skill = 0.4 * stamina + 0.3 * sprint + 0.2 * punch + 0.1 * tt
    elif stage_profile == 'hilly':
        skill = 0.5 * stamina + 0.1 * climb + 0.3 * hill + 0.1 * punch
    elif stage_profile == 'mountain':
        skill = 0.5 * stamina + 0.3 * climb + 0.1 * hill + 0.1 * downhill
    elif stage_profile == 'time_trial':
        skill = 0.2 * stamina + 0.8 * time_trial
    elif stage_profile == 'team_tt':
        skill = 0.4 * stamina + 0.6 * time_trial
    elif stage_profile == 'cobbled':
        skill = 0.4 * stamina + 0.1 * time_trial + 0.1 * punch + 0.5 * cobbles
    else:
        skill = 0.5 * stamina + 0.1 * sprint + 0.1 * climb + 0.1 * hill + 0.1 * punch + 0.1 * downhill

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
        t = simulate_stage_time(r, stage.profile, stage.distance_km,
                                stage.elevation_gain, stage.weather)
        results.append((r.id, t))
    # sorts in ascending order by time
    results.sort(key=lambda x: x[1])
    return results
