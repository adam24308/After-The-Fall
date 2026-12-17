ZOMBIE_TYPES = {
    "Wanderer": "Slow-moving and usually alone.",
    "Runner": "Fast and unpredictable; avoid getting cornered.",
    "Howler": "Attracts nearby threats if left unchecked.",
    "Brute": "Resilient and best avoided without preparation.",
}

def resolve_encounter(player, zombie_type="Wanderer", rng=None):
    """Abstract fictional encounter resolution; no real-world weapon guidance."""
    import random
    rng = rng or random
    if not player.alive:
        return "You cannot continue. Start a new run."
    risk = {"Wanderer": 8, "Runner": 14, "Howler": 11, "Brute": 19}.get(zombie_type, 10)
    shelter_bonus = min(player.shelter_level * 2, 8)
    loss = max(1, risk - shelter_bonus + rng.randint(-3, 5))
    player.health -= loss
    player.clamp()
    return f"{zombie_type} encounter escaped. You lost {loss} health."

DIALOGUE = {
    "Mara": [
        ("Mara", "You look like you have been walking for days."),
        ("You", "I'm looking for somewhere safe. Have you seen a shelter?"),
        ("Mara", "The old library has a dry basement. Help me find supplies and I'll show you."),
    ],
    "Elias": [
        ("Elias", "The clinic is empty, but the city isn't."),
        ("You", "Do you know a safe route out?"),
        ("Elias", "Not yet. We need water and a working radio first."),
    ],
    "June": [
        ("June", "Keep your voice down. Sound carries through these streets."),
        ("You", "Are you alone?"),
        ("June", "Not anymore, if you can be trusted."),
    ],
}
