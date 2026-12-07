from app.data_handling import Util

util = Util()

def test_time_difference():
    # standard
    assert util.calculate_time_difference(start = "15:00", end = "21:00") == 6
    assert util.calculate_time_difference(start = "07:00", end = "09:00") == 2
    
    # Time travels over to the next day
    assert util.calculate_time_difference(start = "22:00", end = "21:00") == 23
    assert util.calculate_time_difference(start = "22:00", end = "05:00") == 7


def test_quick_sort_sorts_unsorted_values():
    assert util.quick_sort([8, 3, 5, 1, 9, 2]) == [1, 2, 3, 5, 8, 9]


def test_quick_sort_handles_duplicate_values():
    assert util.quick_sort([4, 2, 4, 1, 2, 4]) == [1, 2, 2, 4, 4, 4]


def test_quick_sort_handles_negative_values():
    assert util.quick_sort([0, -3, 5, -1, 2]) == [-3, -1, 0, 2, 5]


def test_quick_sort_handles_empty_and_single_item_lists():
    assert util.quick_sort([]) == []
    assert util.quick_sort([7]) == [7]


def test_quick_sort_does_not_change_input_list():
    values = [3, 1, 2]

    util.quick_sort(values)

    assert values == [3, 1, 2]
    
