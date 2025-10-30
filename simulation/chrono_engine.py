import datetime
import random
import math

def chrono_jump(year, location):
    now = datetime.datetime.now().year
    delta = year - now
    timeline = "future" if delta > 0 else "past"
    
    # Simulation variables
    gravity_shift = round(math.exp(delta / 1000), 3)
    environment = "regenerated futuristic city" if year > 2100 else "historical reconstruction"
    events = random.choice(["Peaceful era", "Technological revolution", "Climate crisis", "Space colonization"])

    message = f"Temporal jump to {year} at {location} initiated in the {timeline} timeline."
    world_state = {
        "location": location,
        "year": year,
        "timeline": timeline,
        "gravity_shift": gravity_shift,
        "environment": environment,
        "key_events": events
    }
    return message, world_state
