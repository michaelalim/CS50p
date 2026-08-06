...
from seasons import Seasons
import pytest

def test_Seasons():
    with pytest.raises(SystemExit):
        Seasons("February 6th, 1998").calculate_minutes()
