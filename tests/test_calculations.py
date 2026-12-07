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
        'delivered': 2,
        'late': 1,
        'cancelled': 1,
        'failed': 2,
    }


def test_delivery_status_count_includes_zero_counts():
    calculations = Calculations([{'status': 'Delivered'}])

    assert calculations.get_delivery_status_count() == {
        'delivered': 1,
        'late': 0,
        'cancelled': 0,
        'failed': 0,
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


def test_total_deliveries_returns_number_of_records():
    calculations = Calculations([
        {'delivery_id': 'D000001'},
        {'delivery_id': 'D000002'},
        {'delivery_id': 'D000003'},
    ])

    assert calculations.get_total_delivieries() == 3


def test_total_deliveries_returns_zero_for_empty_data():
    calculations = Calculations([])

    assert calculations.get_total_delivieries() == 0


def test_average_delivery_distance():
    calculations = Calculations([
        {'distance_km': 4.14},
        {'distance_km': 1.02},
        {'distance_km': 4.23},
    ])

    assert calculations.average_delivery_distance() == 3.13


def test_average_delivery_distance_rejects_empty_data():
    calculations = Calculations([])

    with raises(ValueError, match='empty'):
        calculations.average_delivery_distance()


def test_on_time_rate_counts_only_delivered_records():
    calculations = Calculations([
        {'status': 'Delivered'},
        {'status': 'Delivered'},
        {'status': 'Late'},
        {'status': 'Failed'},
    ])

    assert calculations.get_on_time_delivery_rate() == 0.5


def test_on_time_rate_is_zero_when_no_deliveries_are_on_time():
    calculations = Calculations([
        {'status': 'Late'},
        {'status': 'Failed'},
        {'status': 'Cancelled'},
    ])

    assert calculations.get_on_time_delivery_rate() == 0.0


def test_on_time_rate_rejects_empty_data():
    calculations = Calculations([])

    with raises(ValueError, match='empty'):
        calculations.get_on_time_delivery_rate()
