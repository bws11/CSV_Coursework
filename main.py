# delivery_id,date,customer_id,location_id,depot_id,driver_id,vehicle_id,latitude,longitude,parcel_weight_kg,
# priority,delivery_window_start,delivery_window_end,distance_km,estimated_minutes,actual_minutes,status,attempts,delivery_cost
from app.ui import MainWindow
import sys
from PySide6.QtWidgets import QApplication

def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    
    sys.exit(app.exec())
        


if __name__ == '__main__':
    main()