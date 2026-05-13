import os
from playwright.async_api import async_playwright

from Config import config

graphql_query = """
        query {
          login(email:"test@example.com", password:"TestPassword123!!", token:""){
            status
            message
            messageKey
            accessToken
          }
        }
        """

headers = {
    "x-app-schema": os.getenv("SCHEMA_ID", "your-schema-id-here"),
    "Content-Type": "application/json",
}


async def send_graphql_request():
    async with async_playwright() as p:
        # Initialize a new browser context
        request_context = await p.request.new_context()

        response = await request_context.post(
            f"https://{config.api_domain}/api/login",
            headers=headers,
            data=({"query": graphql_query}),
        )

        # Check and print the response
        if response.ok:
            response_json = await response.json()
            print("Response:", response_json)
            return response_json.get("data").get("login").get("accessToken")
        else:
            print(f"Request failed with status: {response.status}")
