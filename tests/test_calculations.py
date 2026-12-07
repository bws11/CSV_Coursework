from app.data_handling import Calculations
from pytest import raises


def test_average_delivery_time():
    calculations = Calculations([
        {'delivery_window_start': '12:00', 'delivery_window_end': '13:00'},
        {'delivery_window_start': '10:00', 'delivery_window_end': '13:00'},
        {'delivery_window_start': '15:00', 'delivery_window_end': '17:00'}
    ])
    
    assert calculations.get_average_delivery_time() == 2


def test_average_delivery_time_with_overnight_window():
    calculations = Calculations([
        {'delivery_window_start': '23:00', 'delivery_window_end': '02:00'},
        {'delivery_window_start': '09:00', 'delivery_window_end': '11:00'},
    ])

    assert calculations.get_average_delivery_time() == 2.5


def test_average_delivery_time_rejects_invalid_times():
    calculations = Calculations([
        {'delivery_window_start': 'xx:00', 'delivery_window_end': '11:00'},
    ])

    with raises(ValueError):
        calculations.get_average_delivery_time()


def test_average_delivery_time_rejects_empty_data():
    calculations = Calculations([])

    with raises(ValueError, match='empty'):
        calculations.get_average_delivery_time()


def test_average_delivery_cost():
    calculations = Calculations([
        {'delivery_cost': 8.75},
        {'delivery_cost': 9.31},
        {'delivery_cost': 10.94},
    ])

    assert calculations.get_average_delivery_cost() == 9.67


def test_average_delivery_cost_rejects_empty_data():
    calculations = Calculations([])

    with raises(ValueError, match='empty'):
        calculations.get_average_delivery_cost()
