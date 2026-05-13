# -*- coding: utf-8 -*-
import os

# from dotenv import load_dotenv
from pydantic import BaseSettings


# load_dotenv()


class Config(BaseSettings):
    """
    It will automatically read environment variables into fields.
    """

    # total_tests: int = 0
    # session: str = ""
    environment: str = "dev"
    login_email: str = "test@example.com"
    login_password: str = "TestPassword123!!"
    instance_subdomain: str = "test-instance"
    instance: str = "ExistingInstance"  # ["NewInstance", "ExistingInstance"]
    debug: bool = True
    logstash_host: str = "logstash.example.com"
    logstash_port: int = 5000
    log_level: str = "INFO"
    headless: bool = True
    bulk_import_upload_file: str = "C:\\Users\\Target\\Downloads\\"
    wait_before_closing: int = 0
    app_domain: str = "app.example.com"
    baseline_images_directory: str = os.path.join(".", "screenshots", "baseline")
    current_run_images_directory: str = os.path.join(".", "screenshots", "current_run")
    supported_widths: list[int] = [640, 768, 1024, 1280]
    devmail_url = "devmail.example.com"
    use_devmail = True
    global_timeout = 30
    expect_timeout = 30000
    slow_mo: int = 0
    browser_channel: str = "chrome"
    video_dir = "videos"
    har_dir = "request_hars"
    record_video: bool = True
    api_domain = os.getenv("API_DOMAIN", "api.example.com")
    crm_url = f"crm.example.com"
    accounts_url = f"accounts.example.com"
    supabase_url = "supabase.example.com"
    supabase_key = os.getenv("SUPABASE_KEY", "your-supabase-key-here")

    # base_url: str = "app.example.com"

    # a = 4
    # option = {1, 2, 3, 4}

    # while not in option:
    #     try:
    #         a, timedOut = timedInput(
    #             "Enter the enviroment 1.Test, 2.Stage, 3.Production : "
    #         )
    #         if timedOut:
    #             print("Timed out when waiting for input.")
    #             a = 1
    #             print("Default value: ", a)
    #         else:
    #             a = int(a)
    #             print("User-input: ", a)
    #
    #     except:
    #         print("Invalid input. Please try again")

    def get_url(self, sub_domain=None):
        if sub_domain:
            return f"https://{sub_domain}.{self.app_domain}"
        return f"https://{self.app_domain}"


config = Config()
