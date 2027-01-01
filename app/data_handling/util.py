class Util:
    def calculate_time_difference(self, start: str, end: str) -> int:
        """Calculates then returns the time difference in hours 
        (all data in the data set is rounded to the nearest hour)"""
        
        # We can only do this because the times are rounded 
        # to the neartest hour in the data set
        start = start[0:2]; end = end[0:2]
        
        if start.isnumeric() and end.isnumeric():
            return (int(end) - int(start)) % 24 # modulus incase delivery goes to the next day
        raise ValueError("Given values for time difference are not numbers")
        
        
        
    def quick_sort(self, data: list) -> list:
        """Sorts the given data"""
        
        # How it works:
        # 1. Chooses a pivot
        # 2. All numbers smaller, equal or larger are added to a respective list
        # Steps 1 and 2 repeat until the list size is 1
        
        if len(data) <= 1:
            return data
        
        def seperate(part_data: list) -> list:
            if len(part_data) <= 1:
                return part_data
            
            pivot: int = part_data[len(part_data) // 2]
            # print(part_data, pivot)
            
            smaller: list[int] = []
            same: list[int] = []
            larger: list[int] = []
            
            for i in range(len(part_data)):
                if part_data[i] < pivot:
                    smaller.append(part_data[i])
                    
                elif part_data[i] == pivot:
                    same.append(part_data[i])
                    
                else:
                    larger.append(part_data[i])
            
            return seperate(smaller) + same + seperate(larger)
        
        return seperate(data)
    