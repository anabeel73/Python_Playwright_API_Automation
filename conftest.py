from typing import Any, List

from typing_extensions import Final

from fixtures import *

NO_SKIP_OPTION: Final[str] = "--no-skip"

test_counts = {"passed": 0, "failed": 0, "error": 0, "skipped": 0, "total": 0}


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    # execute all other hooks to obtain the report object
    outcome = yield
    rep = outcome.get_result()
    if rep.when == "call":
        if rep.passed:
            test_counts["passed"] += 1
        elif rep.failed:
            test_counts["failed"] += 1
        # elif rep.skipped:
        #     test_counts['skipped'] += 1
        test_counts["total"] += 1
    elif rep.when != "call" and rep.failed:
        test_counts["error"] += 1
        test_counts["total"] += 1
    elif rep.skipped:
        test_counts["skipped"] += 1
        test_counts["total"] += 1

    # Print counts only during teardown phase
    if rep.when == "teardown":
        print(
            f"Passed: {test_counts['passed']}, Failed: {test_counts['failed']}, Error: {test_counts['error']}, Skipped: {test_counts['skipped']}, Total: {test_counts['total']}"
        )

    # Set a report attribute for each phase of a call, which can be "setup", "call", "teardown"
    setattr(item, "rep_" + rep.when, rep)


def pytest_configure():
    """
    Configures pytest logging to output each worker's log messages
    to its own worker log file and to the console.
    """
    # Determine worker id
    # Also see: https://pytest-xdist.readthedocs.io/en/latest/how-to.html#creating-one-log-file-for-each-worker
    worker_id = os.environ.get("PYTEST_XDIST_WORKER", default="gw0")

    # Create logs folder
    logs_folder = os.environ.get("LOGS_FOLDER", default="logs_folder")
    os.makedirs(logs_folder, exist_ok=True)

    # Create file handler to output logs into corresponding worker file
    file_handler = logging.FileHandler(
        f"{logs_folder}/logs_worker_{worker_id}.log", mode="w"
    )
    file_handler.setFormatter(
        logging.Formatter(
            fmt="{asctime} {levelname}:{name}:{lineno}:{message}",
            style="{",
        )
    )

    # Create stream handler to output logs on console
    # This is a workaround for a known limitation:
    # https://pytest-xdist.readthedocs.io/en/latest/known-limitations.html
    #  console_handler = logging.StreamHandler(sys.stderr)  # pytest only prints error logs
    #  console_handler.setFormatter(
    #  logging.Formatter(
    #  Include worker id in log messages, \r is needed to separate lines in console
    #  fmt="\r{asctime} " + worker_id + ":{levelname}:{name}:{lineno}:{message}",
    #  style="{",
    #  )
    #  )

    # Configure logging
    logging.basicConfig(level=logging.INFO, handlers=[file_handler])


@pytest.fixture(scope="function", autouse=True)
def log_test_name_at_start(request):
    """
    Before starting a test, log its name.
    This makes it easier to retrieve the logs for a specific test.
    """
    logging.info("=" * 20 + request.node.nodeid + "=" * 20)


def pytest_sessionstart(session):
    try:
        logging.info("Starting session for " + os.environ.get("APP_DOMAIN", ""))
        print("Starting session for " + os.environ.get("APP_DOMAIN", ""))
    except Exception as e:
        print("Something went wrong while starting driver")
        print(e)
        raise


def pytest_addoption(parser):
    parser.addoption(
        "--case-id",
        action="store",
        metavar="CASE_ID",
        help="only run tests matching the CASE_ID.",
    )
    parser.addoption(
        NO_SKIP_OPTION, action="store_true", default=False, help="disable skip marks"
    )
    parser.addoption(
        "--feature",
        action="store",
        metavar="FEATURE",
        default=False,
        help="enable feature marks",
    )


def pytest_collection_modifyitems(config, items: List[Any]):
    if config.getoption(NO_SKIP_OPTION):
        for test in items:
            test.own_markers = [
                marker
                for marker in test.own_markers
                if marker.name not in ("skip", "skipif")
            ]
    # This hook is called after collection has been performed, it will add an attribute 'index' to each item
    for i, item in enumerate(items):
        item.index = i + 1  # Adding index attribute to each test item


# def pytest_collection_modifyitems(config, items):  # This is for downloading test names to a file without skip tests
#     test_names = []
#     for item in items:
#         # Check if the test is marked as skipped or expected to fail
#         if "skip" not in item.keywords and "xfail" not in item.keywords:
#             # Remove parameterization part (text in brackets) using regex
#             base_name = re.sub(r'\[.*\]', '', item.name)
#             test_names.append(base_name)
#
#     # Join the test names with " or " as delimiter
#     test_names_str = " or ".join(test_names)
#
#     # Save the test names to a file
#     with open("test_names.txt", "w") as f:
#         f.write(test_names_str)


def pytest_runtest_protocol(item, nextitem):
    # # This hook is called before every test.
    # Calculate the index of the current item in the list of collected items
    current_index = item.session.items.index(item) + 1
    total_tests = item.session.testscollected
    pending_tests = total_tests - current_index
    print(f"RT-{current_index}/{total_tests}  | Pending: {pending_tests}")
    return None


#  @pytest.hookimpl(tryfirst=True)
#  def pytest_cmdline_preparse(config, args):
#  if "--no-skips" not in args:
#  return
#
#  def no_skip(*args, **kwargs):
#  return
#
#  _pytest.skipping.skip = no_skip
#


def pytest_runtest_setup(item):
    case_ids = [mark.args[0] for mark in item.iter_markers(name="case_id")]
    features = [mark.args[0] for mark in item.iter_markers(name="feature")]
    case_id_option = item.config.getoption("--case-id")
    feature_option = item.config.getoption("--feature")
    if case_id_option:
        case_id_options = case_id_option.split(" or ")
        if not case_ids:
            pytest.skip("Missing case id")
        elif not any(case_id in case_ids for case_id in case_id_options):
            pytest.skip(f"test requires case_id to be one of {case_ids}")
    elif feature_option:
        feature_options = feature_option.split(" or ")
        if not any(feature in features for feature in feature_options):
            pytest.skip("test requires feature tag {!r}".format(features))


def pytest_sessionfinish(session, exitstatus):
    pass
    # BaseWebDriver.quit()
