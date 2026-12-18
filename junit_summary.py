# Here's the plan in plain English:
#
# Open reports/junit.xml.

import xml.etree.ElementTree as ET

def summarize(report_path):

    tree = ET.parse(report_path)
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

    # Print a small summary in a markdown table.
    print("| Metric | Count |")
    print("|--------|-------|")
    print(f"| Total tests | {total_tests} |")
    print(f"| Failed tests | {failures} |")
    print(f"| Errors | {errors} |")
    print(f"| Skipped | {skipped} |")
    print(f"| Passed | {passed} |")
    print(f"| Pass Percentage | {pass_pct:.2f}% |")

    # Get every testcase box from suite.
    testcases = suite.findall('testcase')

    #Print each test result as a markdown table row.
    print()
    print("| Test | Status |")
    print("|--------|-------|")



    # Loop through them, one at a time.
    for testcase in testcases:
        status = "PASSED"
        # Get the name of the test.
        test_name = testcase.attrib.get('name', 'Unknown Test')

        # Check if it has a failure error skipped child.
        failure = testcase.find('failure')
        error = testcase.find('error')
        skip = testcase.find('skipped')

        # Print the result based on what we found.
        if failure is not None:
            status = "FAILED"
        elif error is not None:
            status = "ERROR"
        elif skip is not None:
            status = "SKIPPED"
        print(f"| {test_name} | {status} |")

if __name__ == "__main__":
    summarize("reports/junit.xml")