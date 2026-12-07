from app.data_handling import Calculations
from pytest import raises

# the 'match' parameter checks that a certain string 
# is in the error message when an exception is raised


def test_average_delivery_time():
    calculations = Calculations([
        {'actual_minutes': 34},
        {'actual_minutes': 12},
        {'actual_minutes': 26},
    ])
    
    assert calculations.get_average_delivery_time() == 24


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
        {'actual_minutes': 34},
        {'actual_minutes': 12},
        {'actual_minutes': 26},
    ])

    assert calculations.get_min_delivery_time() == 12


def test_max_delivery_time():
    calculations = Calculations([
        {'actual_minutes': 34},
        {'actual_minutes': 12},
        {'actual_minutes': 26},
    ])

    assert calculations.get_max_delivery_time() == 34


def test_min_delivery_time_rejects_empty_data():
    calculations = Calculations([])

    with raises(ValueError, match='empty'):
        calculations.get_min_delivery_time()


def test_max_delivery_time_rejects_empty_data():
    calculations = Calculations([])

    with raises(ValueError, match='empty'):
        calculations.get_max_delivery_time()
