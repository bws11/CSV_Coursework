import csv
from pathlib import Path


class DataLoader:
    EXPECTED_HEADERS_TYPE: dict[str, type[str] | type[float] | type[int]] = {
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
    
    
    def __init__(self, file_path: str): 
        self.content: list[dict] | None = None
        self.file_path = Path(file_path)
        
        if not self.file_path.is_file():
            raise FileNotFoundError("Given file path not found", self.file_path)
        
        elif self.file_path.suffix.lower() != '.csv':
            raise ValueError("Incorrect file type, should be .csv, got", self.file_path.suffix)
        
        
    def _open_file(self) -> None: 
        """Safely opens the file and stores in self"""
        with open(self.file_path, "r", newline = "") as f:
            # use a dict so data is easier to read when being managed
            content = list(csv.DictReader(f))
            
            self.content = []
            for record in content:
                self.content.append(self.convert_data_types(record))
            
    
    # function for the decorators used
    def requires_content(func): # gets the method
        def wrapper(self, *args, **kwargs): # gets the object
            
            if self.content is None:
                self._open_file()
            
            return func(self, *args, **kwargs)
        return wrapper
        
        
    @requires_content
    def get_headers(self) -> list:
        """Gets the headers of the csv file""" 
        return list(self.content[0].keys())
        

    @requires_content
    def get_all_data(self) -> list[dict]:
        """returns all data in the csv"""
        return self.content
        
        
    @requires_content
    def get_record_count(self):
        """gets the number of records in the csv"""
        return len(self.content)
        
        
    def validate_headers(self) -> bool: 
        """checks if all headers are present or not"""
        return self.get_headers() == list(self.EXPECTED_HEADERS_TYPE)
    
    
    def convert_data_types(self, data: dict[str, str]) -> dict[str, int | float | str]: 
        """Converts all data types from the data inputted"""
        try:
            for column in data.keys():
                data_type = self.EXPECTED_HEADERS_TYPE[column]
                
                # only convert if needed
                if type(data[column]) != data_type:
                    data[column] = data_type(data[column])
                    
        except ValueError as e:
            raise ValueError("Unexpected value error") from e
            
        except KeyError as e:
            raise KeyError("Invalid key") from e
            
        return data
