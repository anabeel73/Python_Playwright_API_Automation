import datetime
import os
from timeit import default_timer as timer
import re
import pytest
import pandas as pd
from playwright.async_api import Page, async_playwright, expect
from Config import config
from api_helper_functions.accounts.login.get_access_token import send_graphql_request
from models.CustomField import CustomField
from models.CustomModule import CustomModule
from models.Instance import Instance
from models.User import BaseUser
from pages.crm.CustomViews.CustomViewListPage import CustomViewListPage
from pages.crm.locators.AppPages import AppPages
from shared.instance.create_instance import create_instance
from shared.instance.delete_instance import delete_instance
from shared.settings.customization_methods.module_and_fields.custom_module import (
    create_custom_module,
    delete_custom_module,
)
from shared.crm.custom_module_page_methods.delete_custom_module_record import (
    delete_custom_module_record,
)
from shared.crm.custom_module_page_methods.custom_module_view_page import (
    create_sing_module_record_with_all_fields,
    create_record_for_custom_module_with_name_field_only,
)

from shared.user.login.login_user import login_user
from shared.user.login.logout_user import logout_user, logout_user_only_for_report
from shared.user.register.register_login_user import register_login_user
from shared.user.register.register_user import register_user
from shared.user.verify_email_devmail import verify_email_devmail
import logging


class UserInstance:
    def __init__(self, user: BaseUser, instance: Instance):
        self.user = user
        self.instance = instance


@pytest.fixture
async def page(request) -> Page:
    async with async_playwright() as playwright:
        browser = await playwright.chromium.launch(
            args=["--start-maximized"],
            headless=config.headless,
            slow_mo=config.slow_mo,
            channel=config.browser_channel,
            timeout=config.global_timeout * 1000,
        )
        if not config.headless:
            context = await browser.new_context(no_viewport=True)
        if config.headless and config.record_video:
            test_name = request.node.name
            context = await browser.new_context(
                record_video_dir=f".{os.sep}{config.video_dir}",
                viewport={"width": 1920, "height": 1080},
                record_video_size={"width": 1920, "height": 1080},
            )
        if config.headless and not config.record_video:
            context = await browser.new_context(
                viewport={"width": 1920, "height": 1080},
            )
        context.set_default_timeout(config.global_timeout * 1000)
        start = timer()
        str_start_time = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        f"{config.har_dir}{os.sep}{str_start_time}_{request.node.originalname}.har"
        page = await context.new_page(
            # no_viewport=True,
            # record_video_size={"width": 1920, "height": 1080},
            # record_har_path=har_path,
            # record_har_mode="full",
        )
        # Add a listener to the 'console' event
        # page.on("console", lambda msg: handle_console_message(msg))
        page.set_default_timeout(config.global_timeout * 1000)
        # await page.context.tracing.start(screenshots=True, snapshots=True)

        # Find all elements on the page
        elements = await page.query_selector_all("*")
        for element in elements:
            # Check if the element is within a shadow root
            if element.evaluate("(node) => node.getRootNode() !== node.ownerDocument"):
                continue

        yield page
        await context.close()
        end = timer()
        duration = end - start
        duration_message = f" ({duration:.2f}s)"
        print(duration_message)
        logging.info(duration_message)
        if config.headless and config.record_video:
            video_path = await page.video.path()
            new_video_path = f"videos/{test_name}.webm"
            os.rename(video_path, new_video_path)

        # # print(f"Test {request.node.name} result: {request.node.rep_call.passed}")
        # await page.close()
        # video_name = f"failed_{str_start_time}_{request.node.original name}.webm"
        # # await page.screenshot(path=f"reports/screenshots/{start_time}.png")
        # video_save_path = f"{config.video_dir}{os.sep}{video_name}"
        # if not hasattr(request.node, "rep_call") or request.node.rep_call.failed:
        #     # print(f"Video save path: {video_save_path}")
        #     await page.video.save_as(video_save_path)
        #
        # await page.video.delete()
        #
        # video_file_list = glob.glob(f"{config.video_dir}{os.sep}*.webm")
        # for file_path in video_file_list:
        #     try:
        #         if "failed" not in file_path:
        #             # print(f"Deleting video file: {file_path}")
        #             os.remove(file_path)
        #     except:
        #         print("Error while deleting file : ", file_path)

        # video_dir = "my_test_results/videos"
        # print(f"{video_dir}/{video_name}")
        # await page.close()

        # await context.close()

        # await page.video.save_as(f"{video_dir}/{video_name}")
        # print(f"{video_dir}/{video_name}")
        # await page.close()
        # os.rename(await page.video.path(), f"{video_dir}/{video_name}")


# @pytest.fixture  #fixture for IMAP
# async def pages(request) -> Page:
#     user_data_dir = r"C:\Users\YourUsername\AppData\Local\Google\Chrome\User Data\Default"   # to change according to machine
#
#     async with async_playwright() as playwright:
#         browser = await playwright.chromium.launch_persistent_context(
#             user_data_dir=user_data_dir,
#             args=[
#                 "--start-maximized",
#                 "--disable-blink-features=AutomationControlled",
#                 "--disable-extensions",
#                 "--disable-popup-blocking",
#                 "--disable-default-apps",
#                 "--disable-web-security",
#             ],
#             channel=config.browser_channel,
#             headless=config.headless,
#             slow_mo=config.slow_mo,
#             timeout=config.global_timeout * 1000,
#             viewport={"width": 1920, "height": 1080}
#         )
#         page = browser.pages[0] if browser.pages else await browser.new_page()
#         yield page
#         await page.close()


def handle_console_message(msg):
    # Check if the console message contains a status code of 500
    if "code: 500" in msg.text:
        print(f"Status code is 500 for URL: {config.get_url()}. Test failed.")
        # Raise an exception to fail the test
        raise Exception("Got 500 error")


# video_counter = 0
#
#
# @pytest.fixture(auto use=True)
# def save_video_as(request, page):
#     global video_counter
#     video_counter = video_counter + 1
#
#     yield
#
#     video_opt = request.config.get option("video")
#     test_result_failed = request.node.rep_call.failed
#
#     if video_opt == "on" or (video_opt == "retain-on-failure" and test_result_failed):
#         page.context.close()
#
#         custom_path = f"videos/{video_counter:02d}_{request.node.original name}.webm"
#         page.video.save_as(custom_path)
#         page.video.delete()


# @pytest.fixture(auto use=True)
# async def rename_video(request, page: Page):
#     start_time = datetime.datetime.now().strf time("%Y-%m-%d_%H-%M-%S")
#
#     yield
#
#     video_dir = "my_test_results/videos"
#     video_name = f"{start_time}_{request.node.original name}.webm"
#
#     await page.context.close()
#     os.rename(await page.video.path(), f"{video_dir}/{video_name}")


@pytest.fixture
async def new_user_instance(page: Page, request) -> UserInstance:
    if hasattr(request, "param"):
        instance = request.param[0] if len(request.param) > 0 else Instance()
        user = request.param[1] if len(request.param) > 1 else BaseUser()
        another_user = request.param[2] if len(request.param) > 2 else None
    else:
        instance = Instance()
        user = BaseUser()
        another_user = None
    await register_login_user(page, user)
    await create_instance(page, instance, another_user)
    yield UserInstance(user, instance)
    await delete_instance(page, instance)
    await logout_user(page, user)


@pytest.fixture
async def existing_user(page: Page) -> BaseUser:
    user = BaseUser(email=config.login_email, password=config.login_password)
    able_to_login = await login_user(page, user, error_if_unable_to_login=False)
    if able_to_login:
        yield user
        return
    # is on home/dashboard ? yield user and return
    try:
        await expect(page).to_have_url(re.compile("home"))
        yield user
        return
    except:
        pass
    was_able_register = await register_user(page, user, error_on_register_fail=False)
    if was_able_register:
        await verify_email_devmail(page, user)
        await login_user(page, user)
    yield user


@pytest.fixture
async def existing_user_instance(page: Page) -> UserInstance:
    user_instance = await login_existing_instance(page)
    yield user_instance
    await logout_user(page, user_instance.user)


async def create_new_instance(page: Page):
    instance = Instance()
    user = BaseUser()
    another_user = None
    await register_login_user(page, user)
    await create_instance(page, instance, another_user)
    await AppPages(page).go_to_home_dashboard(instance)
    return UserInstance(user, instance)


async def delete_new_instance(page: Page, instance, user):
    await delete_instance(page, instance)
    await logout_user(page, user)


async def login_existing_instance(page: Page):
    user = BaseUser(
        email=config.login_email,
        password=config.login_password,
    )
    await login_user(page, user)
    instance = Instance(subdomain=config.instance_subdomain)
    await AppPages(page).go_to_home_dashboard(instance)
    return UserInstance(user, instance)


async def logout_existing_instance(page: Page, user):
    await logout_user(page, user)


@pytest.fixture(params=[config.instance])
async def user_instance(page: Page, request):
    if request.param == "NewInstance":
        user_instance = await create_new_instance(page)
    else:
        user_instance = await login_existing_instance(page)
    yield user_instance
    if request.param == "NewInstance":
        await delete_new_instance(page, user_instance.instance, user_instance.user)
    else:
        await logout_existing_instance(page, user_instance.user)


# Fixture only to populate sample data into new instance
@pytest.fixture
async def new_user_with_sample_data(page: Page) -> UserInstance:
    instance = Instance()
    user = BaseUser()
    await register_login_user(page, user)
    await create_instance(page, instance, populate_sample=True)
    yield UserInstance(user, instance)
    await delete_instance(page, instance)
    await logout_user(page, user)


@pytest.fixture
async def existing_user_new_instance(page: Page) -> UserInstance:
    user = BaseUser(email=config.login_email, password=config.login_password)
    instance = Instance()
    able_to_login = await login_user(page, user, error_if_unable_to_login=False)
    if not able_to_login:
        raise Exception("Not able to login user")
    await create_instance(page, instance, populate_sample=True)
    yield UserInstance(user, instance)
    await delete_instance(page, instance)
    await logout_user(page, user)


@pytest.fixture
async def existing_user_new_instance_without_sample_data(page: Page) -> UserInstance:
    user = BaseUser(email=config.login_email, password=config.login_password)
    instance = Instance()
    able_to_login = await login_user(page, user, error_if_unable_to_login=False)
    if not able_to_login:
        raise Exception("Not able to login user")
    await create_instance(page, instance, populate_sample=False)
    yield UserInstance(user, instance)
    await delete_instance(page, instance)
    await logout_user(page, user)


@pytest.fixture
async def create_instance_according_to_convenience(page: Page, request) -> UserInstance:
    user = BaseUser(email=config.login_email, password=config.login_password)
    instance = request.param
    able_to_login = await login_user(page, user, error_if_unable_to_login=False)
    if not able_to_login:
        raise Exception("Not able to login user")
    await create_instance(page, instance, populate_sample=False)
    yield UserInstance(user, instance)
    await delete_instance(page, instance)
    await logout_user(page, user)


@pytest.fixture
async def new_user_without_sample_data(page: Page) -> UserInstance:
    instance = Instance()
    user = BaseUser()
    await register_login_user(page, user)
    await create_instance(page, instance, populate_sample=False)
    yield UserInstance(user, instance)
    await delete_instance(page, instance)
    await logout_user(page, user)


# Need to check
# @pytest.fixture
# async def login_to_other_user_of_instance(page: Page, other_user) -> UserInstance:
#     user = BaseUser(email=config.login_email, password=config.login_password)
#     instance = Instance()
#     able_to_login = await login_user(page, user, error_if_unable_to_login=False)
#     if able_to_login:
#         await create_instance(page, instance, populate_sample=False)
#         yield UserInstance(user, instance)
#         # If other user is login and failed then logout
#         await logout_user(page, other_user)
#         await login_user_after_verification(page, user)
#         await delete_instance(page, instance)
#         await logout_user(page, user)


# Need to check
# @pytest.fixture
# async def login_to_other_user_of_instance(page: Page, other_user) -> UserInstance:
#     user = BaseUser(email=config.login_email, password=config.login_password)
#     instance = Instance()
#     able_to_login = await login_user(page, user, error_if_unable_to_login=False)
#     if able_to_login:
#         await create_instance(page, instance, populate_sample=False)
#         yield UserInstance(user, instance)
#         # If other user is login and failed then logout
#         await logout_user(page, other_user)
#         await login_user_after_verification(page, user)
#         await delete_instance(page, instance)
#         await logout_user(page, user)


# Fixture only for deleting Custom Modules.
class CreateDeleteCustomModule:
    def __init__(self, page: Page, instance: Instance, custom_module: CustomModule):
        self.userinstance = new_user_instance
        self.page = page
        self.instance = instance
        self.custom_module = custom_module


# Need to work on modifying this fixture... remove "user_instance" add instance
@pytest.fixture
async def create_delete_custom_module(page: Page, user_instance: UserInstance):
    custom_module = CustomModule()
    await create_custom_module(page, user_instance.instance, custom_module)
    yield CreateDeleteCustomModule(page, user_instance.instance, custom_module)
    await delete_custom_module(page, user_instance.instance, custom_module)


# Fixture to delete custom view
@pytest.fixture
async def delete_custom_view_fixture(page: Page, user_instance: UserInstance, request):
    module_data = request.param
    yield user_instance, module_data
    await AppPages(page).go_to_url(
        user_instance.instance, f"/app/crm/{module_data.module_name}/custom-view-edit"
    )
    await CustomViewListPage(page).click_delete_custom_view(
        module_data.custom_view_name
    )


async def login_into_instance_with_domain(
    page: Page, domain: str, instance_name: str, subdomain: str
):
    config.app_domain = f"{domain}.example.com"
    user = BaseUser(
        email="test@example.com",
        password="TestPassword123!!",
    )
    await login_user(page, user)
    instance = Instance(name=instance_name, subdomain=subdomain)
    await AppPages(page).go_to_home_dashboard(instance)
    return UserInstance(user, instance)


async def login_into_instance_with_domain_only_for_demo_report(
    page: Page, domain: str, instance_name: str, subdomain: str
):
    store_domain = config.app_domain
    config.app_domain = f"{domain}.example.com"
    user = BaseUser(
        email="test@example.com",
        password="TestPassword123!!",
    )
    config.global_timeout = 60
    config.expect_timeout = 60000
    instance = Instance(name=instance_name, subdomain=subdomain)
    try:
        await login_user(page, user)
        await AppPages(page).go_to_home_dashboard(instance)
    finally:
        user1 = UserInstance(user, instance)
        return user1, store_domain


@pytest.fixture
async def existing_instance_for_reports(page: Page) -> UserInstance:
    user_instance, domain = await login_into_instance_with_domain_only_for_demo_report(
        page, "demo", "demo", "demo"
    )
    yield user_instance
    await logout_user_only_for_report(page, user_instance.user, domain)


@pytest.fixture
async def existing_screenshot_instance(page: Page) -> UserInstance:
    domain = config.app_domain.split(".")[0]
    user_instance = await login_into_instance_with_domain(
        page, domain, "ScreenshotCompare", "screenshot"
    )
    yield user_instance
    await logout_user(page, user_instance.user)


# @pytest.fixture(params=[config.instance_subdomain])
# async def existing_instance_subdomain(page: Page, request):
#     instance = Instance(subdomain=config.instance_subdomain)
#     another_user = BaseUser()
#     if request.param != "test-env":
#         await InstanceDashboardPage(page).start_add()
#         await InstanceAddPage(page).add(instance, [another_user.email] if another_user else [], populate_sample=True)
#         yield UserInstance(another_user, instance)
#     else:
#         user_instance = await login_existing_instance(page)
#     yield user_instance


@pytest.fixture
async def access_token() -> UserInstance:
    access_token = await send_graphql_request()
    yield access_token


# async def land_register_page(page: Page):
#     await page.goto(f"{config.get_url()}/register")


# @pytest.fixture
# async def get_token_from_cookies(page: Page) -> UserInstance:
#     user = BaseUser(email=config.login_email, password=config.login_password)
#     instance = Instance()
#     able_to_login = await login_user(page, user, error_if_unable_to_login=False)
#     if able_to_login:
#         cookies = page.context.cookies()
#         token_cookie = next(
#             (cookie for cookie in cookies if cookie["name"] == "demo-access-token"),
#             None,
#         )
#         token = token_cookie["value"] if token_cookie else None
#         yield token
#     await logout_user(page, user)

# async def cookies(page):
#     with open("cookies.json", "w") as f:
#         f.write(json.dumps(await page.context.cookies()))

#     # Load the cookies
#     with open("cookies.json", "r") as f:
#         cookies = json.loads(f.read())
#         await page.context.add_cookies(cookies)

# able_to_login = await login_user(page, user, error_if_unable_to_login=False)
# if able_to_login:
#     cookies = browser.cookies()
#     print(cookies)


@pytest.fixture
async def sing_module_records_with_all_field(
    page: Page, user_instance: UserInstance, num_records: int, all_fields: bool
):
    # Setup: Create a record for Sing module
    instances = []
    instance = user_instance.instance
    for _ in range(num_records):
        custom_module = CustomModule(name="Sing")
        custom_field = CustomField()
        if all_fields:
            await create_sing_module_record_with_all_fields(
                page, instance, custom_module
            )
        else:
            await create_record_for_custom_module_with_name_field_only(
                page, instance, custom_module, custom_field
            )
        instances.append(custom_module)
        instances.append(custom_field)

    yield instances  # This will return the created records to the test
    # Teardown: Delete the records for Sing module
    for custom_module in instances:
        await delete_custom_module_record(
            page,
            instance,
            custom_module.name.lower(),
            custom_module.custom_name,
        )


@pytest.fixture
def read_csv():
    def _read_csv(file_name):
        file_path = f"data/temp_downloads/{file_name}"
        try:
            df = pd.read_csv(file_path, encoding="utf-8")
        except UnicodeDecodeError:
            df = pd.read_csv(file_path, encoding="ISO-8859-1")
        return df, file_path

    return _read_csv





