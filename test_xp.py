from xp import level_for, xp_for


def test_answer():
    assert xp_for("easy") == 20
    assert xp_for("medium") == 40
    assert xp_for("hard") == 80
    assert level_for(-10) == "XP is negative"
    assert level_for(0) == "Trainee"
    assert level_for(499) == "Trainee"
    assert level_for(500) == "Developer"
    assert level_for(454646546) == "Tech Lead"