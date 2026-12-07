from app.data_handling import Calculations
from pytest import raises

# the 'match' parameter checks that a certain string 
# is in the error message when an exception is raised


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


def test_success_rate_counts_delivered_and_late_as_successful():
    calculations = Calculations([
        {'status': 'Delivered'},
        {'status': 'Late'},
        {'status': 'Failed'},
        {'status': 'Cancelled'},
    ])

    assert calculations.get_success_rate() == 0.5


def test_success_rate_is_zero_when_all_deliveries_fail():
    calculations = Calculations([
        {'status': 'Failed'},
        {'status': 'Cancelled'},
    ])

    assert calculations.get_success_rate() == 0.0


def test_success_rate_rejects_unknown_status():
    calculations = Calculations([{'status': 'In progress'}])

    with raises(ValueError, match='status'):
        calculations.get_success_rate()


def test_success_rate_rejects_empty_data():
    calculations = Calculations([])

    with raises(ValueError, match='empty'):
        calculations.get_success_rate()


def test_delivery_status_count_counts_each_status():
    calculations = Calculations([
        {'status': 'Delivered'},
        {'status': 'Delivered'},
        {'status': 'Late'},
        {'status': 'Cancelled'},
        {'status': 'Failed'},
        {'status': 'Failed'},
    ])

    assert calculations.get_delivery_status_count() == {
        'Delivered': 2,
        'Late': 1,
        'Cancelled': 1,
        'Failed': 2,
    }


def test_delivery_status_count_includes_zero_counts():
    calculations = Calculations([{'status': 'Delivered'}])

    assert calculations.get_delivery_status_count() == {
        'Delivered': 1,
        'Late': 0,
        'Cancelled': 0,
        'Failed': 0,
    }


def test_delivery_status_count_rejects_unknown_status():
    calculations = Calculations([{'status': 'In progress'}])

    with raises(ValueError, match='status'):
        calculations.get_delivery_status_count()


def test_delivery_status_count_rejects_empty_data():
    calculations = Calculations([])

    with raises(ValueError, match='empty'):
        calculations.get_delivery_status_count()


def test_min_delivery_time():
    calculations = Calculations([
        {'delivery_window_start': '12:00', 'delivery_window_end': '13:00'},
        {'delivery_window_start': '10:00', 'delivery_window_end': '13:00'},
        {'delivery_window_start': '15:00', 'delivery_window_end': '17:00'},
    ])

    assert calculations.get_min_delivery_time() == 1


def test_max_delivery_time():
    calculations = Calculations([
        {'delivery_window_start': '12:00', 'delivery_window_end': '13:00'},
        {'delivery_window_start': '10:00', 'delivery_window_end': '13:00'},
        {'delivery_window_start': '15:00', 'delivery_window_end': '17:00'},
    ])

    assert calculations.get_max_delivery_time() == 3


def test_min_and_max_delivery_time_handle_overnight_windows():
    calculations = Calculations([
        {'delivery_window_start': '23:00', 'delivery_window_end': '02:00'},
        {'delivery_window_start': '09:00', 'delivery_window_end': '11:00'},
    ])

    assert calculations.get_min_delivery_time() == 2
    assert calculations.get_max_delivery_time() == 3


def test_min_delivery_time_rejects_invalid_times():
    calculations = Calculations([
        {'delivery_window_start': 'xx:00', 'delivery_window_end': '11:00'},
    ])

    with raises(ValueError):
        calculations.get_min_delivery_time()


def test_max_delivery_time_rejects_invalid_times():
    calculations = Calculations([
        {'delivery_window_start': '12:00', 'delivery_window_end': 'xx:00'},
    ])

    with raises(ValueError):
        calculations.get_max_delivery_time()


def test_min_delivery_time_rejects_empty_data():
    calculations = Calculations([])

    with raises(ValueError, match='empty'):
        calculations.get_min_delivery_time()


def test_max_delivery_time_rejects_empty_data():
    calculations = Calculations([])

    with raises(ValueError, match='empty'):
        calculations.get_max_delivery_time()
