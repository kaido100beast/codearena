import pytest

from xp import level_for, xp_for


def test_xp_for_():
        assert xp_for("easy") == 20
        assert xp_for("medium") == 40
        assert xp_for("hard") == 80
        
def test_level_for():
        assert level_for(0) == "Trainee"
        assert level_for(499) == "Trainee"
        assert level_for(500) == "Developer"
        assert level_for(454646546) == "Tech Lead"

def test_level_edge():
    assert level_for(1499) == "Developer"
    assert level_for(1500) == "Senior"
    assert level_for(2999) == "Senior"
    assert level_for(3000) == "Tech Lead"
        
def test_level_value():    
    # the test fails if no value error occurs
    with pytest.raises(ValueError):
        level_for(-10)
def test_xp_value():
    with pytest.raises(ValueError):
        xp_for("garbage")
def test_xp_type(): 
    with pytest.raises(TypeError):
        xp_for(40)
def test_level_type():
    with pytest.raises(TypeError):
        level_for("fnjfv")