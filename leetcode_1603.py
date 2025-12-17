class ParkingSystem:
    """
    A parking lot system that manages three types of parking spots: big, medium, and small.
    """

    def __init__(self, big: int, medium: int, small: int):
        """
        Initialize the parking system with available spots for each car type.
        
        Args:
            big: Number of big parking spots available
            medium: Number of medium parking spots available
            small: Number of small parking spots available
        """
        self.big_spots = big
        self.medium_spots = medium
        self.small_spots = small

    def addCar(self, carType: int) -> bool:
        """
        Attempt to park a car in the parking lot.
        
        Args:
            carType: The type of car (1 = big, 2 = medium, 3 = small)
        
        Returns:
            True if the car was successfully parked, False if no spots available
        """
        # Check if car is big (type 1)
        if carType == 1:
            if self.big_spots > 0:
                self.big_spots -= 1  # Occupy one big spot
                return True
            return False  # No big spots available

        # Check if car is medium (type 2)
        elif carType == 2:
            if self.medium_spots > 0:
                self.medium_spots -= 1  # Occupy one medium spot
                return True
            return False  # No medium spots available

        # Check if car is small (type 3)
        elif carType == 3:
            if self.small_spots > 0:
                self.small_spots -= 1  # Occupy one small spot
                return True
            return False  # No small spots available

