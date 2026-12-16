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
            delivery_data.append(int(record["actual_minutes"]))
        return delivery_data

    
    def get_average_delivery_time(self) -> float: 
        """the average delivery time in minutes"""
        data = self.__get_delivery_times()
        return round(sum(data) / len(data), 2) # 2dp so nofloating point error

    
    def get_min_delivery_time(self) -> int: 
        """the shortest delivery in minutes"""
        return min(self.__get_delivery_times())


    def get_max_delivery_time(self) -> int: 
        """the longest delivery time in minutes"""
        return max(self.__get_delivery_times())    
    
    
    def get_total_delivieries(self) -> int:
        """The total number of deliveries in the given data"""
        return len(self.data)
    
    
    def average_delivery_distance(self) -> float:
        """the average delivery distance in km"""
        if not self.data:
            raise ValueError("Data is empty, cannot calc")
        
        total: float = 0
        for record in self.data:
            total += record["distance_km"]
            
        return round(total / len(self.data), 2) # 2dp
    
    
    def get_average_delivery_cost(self) -> float: 
        """the average cost of delivery"""
        if not self.data:
            raise ValueError("Data is empty, cannot calc")
        
        total: float = 0
        for record in self.data:
            total += float(record["delivery_cost"])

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
            "delivered": 0,
            "late": 0,
            "cancelled": 0,
            "failed": 0
        }
                
        for record in self.data:
            current_record: str = record["status"]
            if current_record in ["Delivered", "Late", "Cancelled", "Failed"]:
                status_count[current_record.lower()] += 1
            else:
                raise ValueError("Delivery status is outside of avaliable values")
        
        # print(status_count, len(status_count))
        return status_count
        

    def get_on_time_delivery_rate(self) -> float:
        """the percentage of deliveries delivered"""
        data = self.get_delivery_status_count()
        return round(data["delivered"] / len(self.data), 4)
    
    
    def num_orders_from_locations(self) -> dict[str, int]:
        """Counts the number of deliveries from each location"""
        locations: dict[str, int] = {}
        for data in self.data:
            if locations[data['location_id']] is None:
                locations[data['location_id']] = 1
            else:
                locations[data['location_id']] += 1
        
        sorted_data = dict(self.util.quick_sort(list(data.items())))
        print(sorted_data)
        return sorted_data