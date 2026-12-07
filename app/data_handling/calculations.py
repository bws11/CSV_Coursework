from app.data_handling.util import Util

class Calculations:
    def __init__(self, data: list[dict]):
        self.data = data
        self.util = Util()

    
    def get_average_delivery_time(self) -> float | int: 
        """the average delivery time"""
        
        if not self.data:
            raise ValueError("Data is empty, cannot calc")
        
        total: int = 0
        
        for record in self.data:
            total += self.util.calculate_time_difference(
                record["delivery_window_start"],
                record["delivery_window_end"]
            )

        try:
            return total / len(self.data)
        except ZeroDivisionError as e:
            raise ZeroDivisionError("Empty data, cannot calculate") from e
            
    
    def get_average_delivery_cost(self) -> float: 
        """the average cost of delivery"""
        if not self.data:
            raise ValueError("Data is empty, cannot calc")
        
        total: float = 0
        
        for record in self.data:
            total += record["delivery_cost"]

        try:
            return round(total / len(self.data), 2) # 2dp
        except ZeroDivisionError as e:
            raise ZeroDivisionError("Empty data, cannot calculate") from e
        
        
    def get_success_rate(self) -> float: 
        """the percentage of successfull deliveries"""
        ...
        
        
    def get_delivery_status_count(self) -> dict[int]: 
        """the delivery statuses and how many of each"""
        ...
        
        
    def get_min_delivery_time(self) -> int: 
        """the shortest delivery"""
        ...
        
        
    def get_max_delivery_time(self) -> int: 
        """the longest delivery time"""
        ...
    