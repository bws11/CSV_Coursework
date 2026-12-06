from app.data_handling import DataLoader


def test_data_conversion():
    data_loader = DataLoader()
    
    # test each column can be converted individually
    assert data_loader.conver_data_type({'latitude': '51.530897'}) == {'latitude': 51.530897}
    assert data_loader.conver_data_type({'longitude': '-0.172489'}) == {'longitude': -0.172489}
    assert data_loader.conver_data_type({'parcel_weight_kg': '10.77'}) == {'parcel_weight_kg': 10.77}
    assert data_loader.conver_data_type({'distance_km': '4.14'}) == {'distance_km': 4.14}
    assert data_loader.conver_data_type({'estimated_minutes': '23'}) == {'estimated_minutes': 23}
    assert data_loader.conver_data_type({'actual_minutes': '34'}) == {'actual_minutes': 34}
    assert data_loader.conver_data_type({'attempts': '1'}) == {'attempts': 1}
    assert data_loader.conver_data_type({'delivery_cost': '9.31'}) == {'delivery_cost': 9.31}
    assert data_loader.conver_data_type({'delivery_id': 'D000001'}) == {'delivery_id': 'D000001'}
    assert data_loader.conver_data_type({'date': '2026-09-17'}) == {'date': '2026-09-17'}
    assert data_loader.conver_data_type({'customer_id': 'C00117'}) == {'customer_id': 'C00117'}
    assert data_loader.conver_data_type({'location_id': 'L060'}) == {'location_id': 'L060'}
    assert data_loader.conver_data_type({'depot_id': 'DEP04'}) == {'depot_id': 'DEP04'}
    assert data_loader.conver_data_type({'driver_id': 'DR004'}) == {'driver_id': 'DR004'}
    assert data_loader.conver_data_type({'vehicle_id': 'VH005'}) == {'vehicle_id': 'VH005'}
    assert data_loader.conver_data_type({'priority': 'Standard'}) == {'priority': 'Standard'}
    assert data_loader.conver_data_type({'delivery_window_start': '16:00'}) == {'delivery_window_start': '16:00'}
    assert data_loader.conver_data_type({'delivery_window_end': '19:00'}) == {'delivery_window_end': '19:00'}
    assert data_loader.conver_data_type({'status': 'Delivered'}) == {'status': 'Delivered'}

    # test all data at once
    assert data_loader.conver_data_type({
        'delivery_id': 'D000001',
        'date': '2026-09-17',
        'customer_id': 'C00117',
        'location_id': 'L060',
        'depot_id': 'DEP04',
        'driver_id': 'DR004',
        'vehicle_id': 'VH005',
        'latitude': '51.530897',
        'longitude': '-0.172489',
        'parcel_weight_kg': '10.77',
        'priority': 'Standard',
        'delivery_window_start': '16:00',
        'delivery_window_end': '19:00',
        'distance_km': '4.14',
        'estimated_minutes': '23',
        'actual_minutes': '34',
        'status': 'Delivered',
        'attempts': '1',
        'delivery_cost': '9.31',
    }) == {
        'delivery_id': 'D000001',
        'date': '2026-09-17',
        'customer_id': 'C00117',
        'location_id': 'L060',
        'depot_id': 'DEP04',
        'driver_id': 'DR004',
        'vehicle_id': 'VH005',
        'latitude': 51.530897,
        'longitude': -0.172489,
        'parcel_weight_kg': 10.77,
        'priority': 'Standard',
        'delivery_window_start': '16:00',
        'delivery_window_end': '19:00',
        'distance_km': 4.14,
        'estimated_minutes': 23,
        'actual_minutes': 34,
        'status': 'Delivered',
        'attempts': 1,
        'delivery_cost': 9.31,
    }
