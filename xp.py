difficulty_xp : dict = { "easy": 20, "medium": 40, "hard":80}

unknown_difficulty : str = "The difficulty of the problem is unknown"
negative_xp : str = "XP is negative"

def xp_for(difficulty: str) -> int:
    return difficulty_xp.get(difficulty, unknown_difficulty)

def level_for(total_xp: int) -> str:
    if total_xp >= 0 and total_xp < 500:
        return "Trainee"
    elif total_xp >= 500 and total_xp < 1500:
        return "Developer"
    elif total_xp >= 1500 and total_xp < 3000:
        return "Senior"
    elif total_xp >= 3000:
        return "Tech Lead"
    else:
        return negative_xp