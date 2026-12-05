class CAR:
    def __init__(self, model, color, year, is_available):
        self.model = model
        self.color = color
        self.year = year
        self.is_available = is_available
    
    def drive(self):
        print(f"You drive the {self.model}")

    def stop(self):
        print(f"You stop the {self.model}")

    def describe(self):
        print(f"{self.year} {self.color} {self.model} = {self.is_available}")
    