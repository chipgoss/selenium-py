def test_log_has_no_errors():
    with open('tests/robot.log', 'r') as log_file:
        lines = log_file.readlines()
    # Check for lines that contain "error" (case insensitive) and assert that there are none.
    error_lines = [line for line in lines if "error" in line.lower()]
    assert not error_lines, f"Expected no error lines, but found: {error_lines}"