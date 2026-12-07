

class Calculations:
    def __init__(self, data: list[dict]):
        self.data = data
    
    
    def get_average_delivery_time(self) -> float | int: 
        """the average delivery time"""
        ...
    
    
    def get_average_delivery_cost(self) -> float: 
        """the average cost of delivery"""
        ...
        
        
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
    