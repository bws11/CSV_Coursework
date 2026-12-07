from app.data_handling import Util

util = Util()

def test_time_difference():
    # standard
    assert util.calculate_time_difference(start = "15:00", end = "21:00") == 6
    assert util.calculate_time_difference(start = "07:00", end = "09:00") == 2
    
    # Time travels over to the next day
    assert util.calculate_time_difference(start = "22:00", end = "21:00") == 23
    assert util.calculate_time_difference(start = "22:00", end = "05:00") == 7
    