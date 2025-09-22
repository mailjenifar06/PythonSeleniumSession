import pytest

'''Rules for pytest
1. All the tests created should start or end with test keyword
2. To run the test use command pytest path/to/test_file.py -k some part of method name -v
    Eg: pytest PytestSessions/test_webpage_login.py -k facebook -v
3. To run the test in parallel mode - install xdist (use pip install pytest-xdist)
        use command py.test -n 5 (# of instances ) or
        py.test (mention the path of the test method) -n 3 (# of instances)
4. using marker py.test - m unique method name -- > Test should have @pytest.mark.login 
5. To generate pytest HTML reports - use pip install pytest-html
    Use pytest path/to/test_file.py -v -s --html=test_file.html
6. Fixtures - use @pytest.fixtures(scope=module), @pytest.mark.usefixtures(module)



'''