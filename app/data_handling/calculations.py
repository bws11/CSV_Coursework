from app.data_handling.util import Util

class Calculations:
    def __init__(self, data: list[dict]):
        self.data = data
        self.util = Util()


    def __get_delivery_times(self) -> list[int]:
        """fetches delivery data"""
        if not self.data:
            raise ValueError("Data is empty, cannot calc")
        
        delivery_data: list[int] = []
        for record in self.data:
            delivery_data.append(record["actual_minutes"])
        return delivery_data

    
    def get_average_delivery_time(self) -> float | int: 
        """the average delivery time"""
        data = self.__get_delivery_times()
        return round(sum(data) / len(data), 2) # 2dp so nofloating point error

    
    def get_min_delivery_time(self) -> int: 
        """the shortest delivery in hours"""
        return min(self.__get_delivery_times())


    def get_max_delivery_time(self) -> int: 
        """the longest delivery time"""
        return max(self.__get_delivery_times())    
    
    
    def get_average_delivery_cost(self) -> float: 
        """the average cost of delivery"""
        if not self.data:
            raise ValueError("Data is empty, cannot calc")
        
        total: float = 0
        
        for record in self.data:
            total += record["delivery_cost"]

        return round(total / len(self.data), 2) # 2dp

        
        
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
            
        return round((success / (success + failed)), 4)
        
        
    def get_delivery_status_count(self) -> dict[str, int]: 
        """the delivery statuses and how many of each"""
        if not self.data:
            raise ValueError("Data is empty, cannot calc")
                
        status_count: dict[str, int] = {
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
        
