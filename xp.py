difficulty_xp : dict[str, int] = { "easy": 20, "medium": 40, "hard":80}

def xp_for(difficulty: str) -> int:
    if type(difficulty) != str:
        raise TypeError(f"difficulty must be a str but entered: {type(difficulty)}")
    if difficulty not in difficulty_xp:
        raise ValueError(f"Unknown difficulty: {difficulty}")
    return difficulty_xp[difficulty]


def level_for(total_xp: int) -> str:
    if type(total_xp) != int:
        raise TypeError(f"total_xp must be an int, got {total_xp!r}")
    if total_xp >= 0 and total_xp < 500:
        return "Trainee"
    elif total_xp >= 500 and total_xp < 1500:
        return "Developer"
    elif total_xp >= 1500 and total_xp < 3000:
        return "Senior"
    elif total_xp >= 3000:
        return "Tech Lead"
    else:
        raise ValueError(f"Invalid xp: {total_xp}")