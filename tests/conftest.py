import pytest

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    # This hook allows us to take a screenshot only when a test fails
    outcome = yield
    report = outcome.get_result()
    if report.when == 'call' and report.failed:
        page = item.funcargs['page']
        page.screenshot(path=f"screenshots/{item.name}.png")