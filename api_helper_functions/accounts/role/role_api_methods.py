import json
from Config import config
from models.Roles import Roles
from api_helper_functions.base.BaseApiFunctions import get_api_response
from api_helper_functions.accounts.role.RoleApiQueries import (
    RoleApiQueries,
)

accounts_url = config.accounts_url


async def create_role_api(role_data: Roles, access_token: str):
    # Creating Role
    create_role_query = await RoleApiQueries().get_create_role_query(role_data)
    print(create_role_query)

    response_body = await get_api_response(
        accounts_url, create_role_query, access_token
    )
    print(json.dumps(response_body, indent=3))

    assert response_body["data"]["createRole"]["code"] == 200
    role_id = response_body["data"]["createRole"]["data"]["id"]

    # Returning Role ID
    role_data.id = role_id
    return role_id
