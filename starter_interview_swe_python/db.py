from dataclasses import dataclass
import datetime


@dataclass
class Reading:
    datetime_value: datetime.datetime
    name: str
    value: float
    key: str = None

    
    def init(self, timestamp: str, name: str, value: str) : 

        try:            
            timestamp = int(timestamp)
            datetime_value = datetime.datetime.fromtimestamp(timestamp / 1e3)
        except ValueError:
            raise ValueError("Timestamp should be an integer")
        
        if name not in ["Voltage", "Current"]:
            raise ValueError("Metric name is not valid")
        
        try:
            value = float(value)
        except ValueError:
            raise ValueError("Value should be a float")
    
        self.datetime_value = datetime_value
        self.name = name
        self.value = value
        self.key = f"{self.name}_{self.datetime_value.isoformat()}"

# This is a fake database which stores data in-memory while the process is running.
# Feel free to change the data structure to anything else you would like
database: dict[str, Reading] = {}

def add_reading(key: str, reading: Reading) -> None:
    """
    Store a reading in the database using the given key
    """
    
    if key not in database:
        database[key] = reading


def get_reading(key: str) -> Reading | None:
    """
    Retrieve a reading from the database using the given key
    """

    return database.get(key, None)

