from fake_robot import FakeRobot

def test_battery_starts_full():
    robot = FakeRobot()
    assert robot.get_battery_level() == 100, "Battery level should start at 100%"

def test_battery_drains_when_driving():
    robot = FakeRobot()
    robot.drive()  # driving costs 10 battery
    assert robot.get_battery_level() == 90, "Battery level should decrease after driving"

def test_battery_never_goes_below_zero():
    robot = FakeRobot()
    for _ in range(11):  # drive 11 times, which would drain 110 battery
        robot.drive()
    assert robot.get_battery_level() == 0, "Battery level should never go below 0%"