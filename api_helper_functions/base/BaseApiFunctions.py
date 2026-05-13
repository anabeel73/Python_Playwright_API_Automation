import requests
from requests.structures import CaseInsensitiveDict


async def get_api_response(url: str, query: str, access_token: str):
    headers = CaseInsensitiveDict()
    headers["Authorization"] = f"Bearer {access_token}"
    response = requests.post(url, headers=headers, json={"query": query})

    return response.json()
