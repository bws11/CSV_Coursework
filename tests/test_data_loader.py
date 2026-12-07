from app.data_handling import DataLoader
from pathlib import Path


DATA_FILE = Path(__file__).resolve().parents[1] / 'data' / 'deliveries.csv'


def test_data_conversion_individual():
    data_loader = DataLoader(DATA_FILE)
    
    # test each column can be converted individually
    assert data_loader.convert_data_types({'latitude': '51.530897'}) == {'latitude': 51.530897}
    assert data_loader.convert_data_types({'longitude': '-0.172489'}) == {'longitude': -0.172489}
    assert data_loader.convert_data_types({'parcel_weight_kg': '10.77'}) == {'parcel_weight_kg': 10.77}
    assert data_loader.convert_data_types({'distance_km': '4.14'}) == {'distance_km': 4.14}
    assert data_loader.convert_data_types({'estimated_minutes': '23'}) == {'estimated_minutes': 23}
    assert data_loader.convert_data_types({'actual_minutes': '34'}) == {'actual_minutes': 34}
    assert data_loader.convert_data_types({'attempts': '1'}) == {'attempts': 1}
    assert data_loader.convert_data_types({'delivery_cost': '9.31'}) == {'delivery_cost': 9.31}
    assert data_loader.convert_data_types({'delivery_id': 'D000001'}) == {'delivery_id': 'D000001'}
    assert data_loader.convert_data_types({'date': '2026-09-17'}) == {'date': '2026-09-17'}
    assert data_loader.convert_data_types({'customer_id': 'C00117'}) == {'customer_id': 'C00117'}
    assert data_loader.convert_data_types({'location_id': 'L060'}) == {'location_id': 'L060'}
    assert data_loader.convert_data_types({'depot_id': 'DEP04'}) == {'depot_id': 'DEP04'}
    assert data_loader.convert_data_types({'driver_id': 'DR004'}) == {'driver_id': 'DR004'}
    assert data_loader.convert_data_types({'vehicle_id': 'VH005'}) == {'vehicle_id': 'VH005'}
    assert data_loader.convert_data_types({'priority': 'Standard'}) == {'priority': 'Standard'}
    assert data_loader.convert_data_types({'delivery_window_start': '16:00'}) == {'delivery_window_start': '16:00'}
    assert data_loader.convert_data_types({'delivery_window_end': '19:00'}) == {'delivery_window_end': '19:00'}
    assert data_loader.convert_data_types({'status': 'Delivered'}) == {'status': 'Delivered'}


def test_data_conversion_all():
    data_loader = DataLoader(DATA_FILE)
    
    # test all data at once
    assert data_loader.convert_data_types({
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


def test_get_headers(tmp_path):
    csv_file: Path = tmp_path / 'deliveries.csv'
    csv_file.write_text('delivery_id,latitude,status\nD000001,51.530897,Delivered\n')
    data_loader = DataLoader(csv_file)

    assert data_loader.get_headers() == ['delivery_id', 'latitude', 'status']


def test_get_all_data(tmp_path):
    csv_file: Path = tmp_path / 'deliveries.csv'
    csv_file.write_text(
        'delivery_id,latitude,status\n'
        'D000001,51.530897,Delivered\n'
        'D000002,51.517528,Urgent\n'
    )
    data_loader = DataLoader(csv_file)

    assert data_loader.get_all_data() == [
        {
            'delivery_id': 'D000001',
            'latitude': '51.530897',
            'status': 'Delivered',
        },
        {
            'delivery_id': 'D000002',
            'latitude': '51.517528',
            'status': 'Urgent',
        },
    ]


def test_validate_headers():
    data_loader = DataLoader(DATA_FILE)
    assert data_loader.validate_headers() == True
    

def test_record_counter():
    data_loader = DataLoader(DATA_FILE)
    assert data_loader.get_record_count() == 1000