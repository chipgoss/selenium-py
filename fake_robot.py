
class FakeRobot:
    def __init__(self):
        self.name = "Fake Robot"
        self.version = "1.0"
        self.battery_level = 100

    def greet(self):
        return f"Hello, I am {self.name} version {self.version}."

    def get_battery_level(self):
        return self.battery_level

    def drive(self):
        self.battery_level -= 10