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
        """the percentage of deliveries that made it to their destination"""
        # late, failed, delivered or cancelled
        if not self.data:
            raise ValueError("Data is empty, cannot calc")
                
        success: int = 0
        failed: int = 0
                
        for record in self.data:
            if record["status"] in ["Delivered", "Late"]:
                success += 1
            elif record["status"] in ["Failed", "Cancelled"]:
                failed += 1
            else:
                raise ValueError("Delivery status is outside of avaliable values")
            
        try:
            return round((success / (success + failed)), 4)
        except ZeroDivisionError as e:
            raise ZeroDivisionError("Empty data, cannot calculate") from e
        
        
    def get_delivery_status_count(self) -> dict[int]: 
        """the delivery statuses and how many of each"""
        if not self.data:
            raise ValueError("Data is empty, cannot calc")
                
        status_count: dict[int] = {
            "Delivered": 0,
            "Late": 0,
            "Cancelled": 0,
            "Failed": 0
        }
                
        for record in self.data:
            if record["status"] in ["Delivered", "Late", "Cancelled", "Failed"]:
                status_count[record["status"]] += 1
            else:
                raise ValueError("Delivery status is outside of avaliable values")
            
        return status_count
        
        
    def get_min_delivery_time(self) -> int: 
        """the shortest delivery in hours"""
        if not self.data:
            raise ValueError("Data is empty, cannot calc")
        
        min_time: int = 25 # impossibly high value
        
        for record in self.data:
            temp_time =  self.util.calculate_time_difference(
                record["delivery_window_start"],
                record["delivery_window_end"]
            )
            try:
                if temp_time < min_time:
                    min_time = temp_time
            except ValueError as e:
                raise ValueError("Invalid data types for size comparison, should be int") from e
            
        return min_time

        
        
    def get_max_delivery_time(self) -> int: 
        """the longest delivery time"""
        if not self.data:
            raise ValueError("Data is empty, cannot calc")
        
        max_time: int = 0
        
        for record in self.data:
            temp_time =  self.util.calculate_time_difference(
                record["delivery_window_start"],
                record["delivery_window_end"]
            )
            
            try:
                if temp_time > max_time:
                    max_time = temp_time
            except ValueError as e:
                raise ValueError("Invalid data types for size comparison, should be int") from e
            
        return max_time
    
