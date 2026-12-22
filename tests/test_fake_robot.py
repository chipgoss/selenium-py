from fake_robot import FakeRobot

def test_battery_starts_full():
    robot = FakeRobot()
    assert robot.get_battery_level() == 100, "Battery level should start at 100%"