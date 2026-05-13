import json
from Config import config
from models.User import BaseUser
from api_helper_functions.base.BaseApiFunctions import get_api_response
from api_helper_functions.accounts.user.UserApiQueries import UserApiQueries

accounts_url = config.accounts_url


async def list_user_api(access_token: str):
    list_user_query = await UserApiQueries().get_list_user_query()
    response_body = await get_api_response(accounts_url, list_user_query, access_token)
    # print(json.dumps(response_body, indent=3))

    assert response_body["data"]["fetchUser"]["code"] == 200
    user_list = response_body["data"]["fetchUser"]["data"]
    return user_list


async def get_specific_user_api(user_id: str, access_token: str):
    specif_user_query = await UserApiQueries().get_specific_user_query(user_id)
    response_body = await get_api_response(
        accounts_url, specif_user_query, access_token
    )
    print(json.dumps(response_body, indent=3))

    assert response_body["data"]["fetchUser"]["code"] == 200
    user_response_data = response_body["data"]["fetchUser"]["data"][0]
    return user_response_data


async def create_user_api(user_data: BaseUser, access_token: str):
    # Creating user
    create_user_query = await UserApiQueries().get_create_user_query(user_data)
    print(create_user_query)

    response_body = await get_api_response(
        accounts_url, create_user_query, access_token
    )
    print(json.dumps(response_body, indent=3))

    assert response_body["data"]["createUser"]["code"] == 200
    user_id = response_body["data"]["createUser"]["data"]["id"]

    # Asserting created user data
    await assert_user_api(user_id, user_data)

    # Returning user ID
    user_data.id = user_id
    return user_id


async def delete_user_api(user_id: str, access_token: str):
    # Deleting the user
    delete_user_query = await UserApiQueries().get_delete_user_query(user_id)
    response_body = await get_api_response(
        accounts_url, delete_user_query, access_token
    )

    assert response_body["data"]["deleteUser"]["code"] == 200
    d_user_id = response_body["data"]["deleteUser"]["data"]["id"]
    user_list = await list_user_api()

    assert user_id == d_user_id
    for user in user_list:
        assert user_id != user["id"]


async def update_user_api(user_id: str, user_data: BaseUser, access_token: str):
    # Updating the user
    update_user_query = await UserApiQueries().get_update_user_query(user_id, user_data)
    response_body = await get_api_response(
        accounts_url, update_user_query, access_token
    )

    assert response_body["data"]["updateUser"]["code"] == 200
    await assert_user_api(user_id, user_data)


async def assert_user_api(user_id: str, user_data: BaseUser):
    user_response_data = await get_specific_user_api(user_id)
    assert user_response_data["id"] == user_id
    assert user_response_data["firstname"] == user_data.first_name
    assert user_response_data["lastname"] == user_data.last_name
    assert user_response_data["firstname"] == user_data.middle_name
    assert user_response_data["email"] == user_data.email
    assert user_response_data["phoneNumber"] == user_data.phone_number
    assert user_response_data["zipcode"] == user_data.zipcode
    assert user_response_data["phoneNumber"] == user_data.phone_number
    assert user_response_data["address"] == user_data.address
