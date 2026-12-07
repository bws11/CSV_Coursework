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
        ...