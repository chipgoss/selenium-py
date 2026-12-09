# Here's the plan in plain English:
#
# Open reports/junit.xml.

import xml.etree.ElementTree as ET
tree = ET.parse('reports/junit.xml')
root = tree.getroot()

# Find the testsuite line.
suite = root.find('testsuite')

#Read tests, failures, errors and skipped
test_suite_attribs = suite.attrib
total_tests = int(test_suite_attribs.get('tests', 0))
failures = int(test_suite_attribs.get('failures', 0))
errors = int(test_suite_attribs.get('errors', 0))
skipped = int(test_suite_attribs.get('skipped', 0))

# Work out passed: tests minus the other three.
ran = total_tests - skipped
passed = total_tests - failures - errors - skipped
pass_pct = (passed / ran) * 100 if ran > 0 else 0

# Print a small summary.
print(f"Total tests: {total_tests}")
print(f"Failed tests: {failures}")
print(f"Errors: {errors}")
print(f"Skipped: {skipped}")
print(f"Passed: {passed}")
print(f"Pass Percentage: {pass_pct:.2f}%")
