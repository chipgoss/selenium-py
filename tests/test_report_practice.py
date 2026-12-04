import pytest

@pytest.mark.skip(reason="Feature is not ready yet")
def test_skipped_example():
    assert True


def test_intentional_failure():
    assert 1 == 2, "This test is designed to fail intentionally for demonstration purposes."