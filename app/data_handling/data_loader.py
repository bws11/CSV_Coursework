import csv


class DataLoader:
    def __init__(self): ...
    def get_headers(self): ...
    def get_all_data(self): ...
    def validate_headers(self): ...
    def get_record_count(self): ...
    
    def conver_data_type(self, data: dict) -> dict: 
        column_types = {
            'delivery_id': str,
            'date': str,
            'customer_id': str,
            'location_id': str,
            'depot_id': str,
            'driver_id': str,
            'vehicle_id': str,
            "latitude": float,
            "longitude": float,
            "parcel_weight_kg": float,
            "priority": str,
            "delivery_window_start": str,
            "delivery_window_end": str,
            "distance_km": float,
            "estimated_minutes": int,
            "actual_minutes": int,
            "status": str, 
            "attempts": int,
            "delivery_cost": float
        }
        
        try:
            for column in data.keys():
                data_type = column_types[column]
                
                # only convert if needed
                if type(data[column]) != data_type:
                    data[column] = data_type(data[column])
                    
        except ValueError as e:
            assert ValueError("Unexpected value error", e)
            
        except KeyError as e:
            assert KeyError("Invalid key", e)
            
        return data