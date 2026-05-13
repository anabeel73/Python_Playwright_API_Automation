import json

from Config import config
from models.Instance import Instance
from api_helper_functions.base.BaseApiFunctions import get_api_response
from api_helper_functions.accounts.instance.InstanceApiQueries import (
    InstanceApiQueries,
)

accounts_url = config.accounts_url


async def check_subdomain_available(instance_data: Instance, access_token: str):
    check_subdomain_query = await InstanceApiQueries().get_check_subdomain_query(
        instance_data
    )
    response_body = await get_api_response(
        accounts_url, check_subdomain_query, access_token
    )
    assert response_body["data"]["checkSubdomain"]["code"] == 200
    assert (
        response_body["data"]["checkSubdomain"]["messageKey"]
        == "instance-subdomain-available"
    )
    assert (
        response_body["data"]["checkSubdomain"]["message"]
        == "Instance not found successfully"
    )


async def list_instance_api(access_token: str):
    list_instances_query = await InstanceApiQueries().get_list_instances_query()
    response_body = await get_api_response(
        accounts_url, list_instances_query, access_token
    )

    instance_list = response_body["data"]["instances"]["data"]
    return instance_list


async def get_specific_instance_api(instance_id: str, access_token: str):
    specif_instance_query = await InstanceApiQueries().get_specif_instance_query(
        instance_id
    )
    response_body = await get_api_response(
        accounts_url, specif_instance_query, access_token
    )

    instance_response_data = response_body["data"]["instance"]["data"]
    print(json.dumps(instance_response_data, indent=3))

    return instance_response_data


async def create_instance_api(instance_data: Instance, access_token: str):
    # Checking the subdomain is available
    await check_subdomain_available(instance_data, access_token)

    # Creating instance
    create_instances_query = await InstanceApiQueries().get_create_instances_query(
        instance_data
    )
    response_body = await get_api_response(
        accounts_url, create_instances_query, access_token
    )

    assert response_body["data"]["createInstance"]["code"] == 200
    instance_id = response_body["data"]["createInstance"]["data"]["id"]

    # Asserting created instance data
    await assert_instance_api(instance_id, instance_data, access_token)

    # Returning instance ID
    return instance_id


async def update_instance_api(
    instance_id: str, new_instance_data: Instance, access_token: str
):
    # Deleting the instance
    update_instances_query = await InstanceApiQueries().get_update_instances_query(
        instance_id, new_instance_data
    )
    response_body = await get_api_response(
        accounts_url, update_instances_query, access_token
    )

    assert response_body["data"]["updateInstance"]["code"] == 200

    await assert_instance_api(instance_id, new_instance_data, access_token)


async def delete_instance_api(instance_id: str, access_token: str):
    # Deleting the instance
    delete_instances_query = await InstanceApiQueries().get_delete_instances_query(
        instance_id
    )
    response_body = await get_api_response(
        accounts_url, delete_instances_query, access_token
    )
    assert response_body["data"]["deleteInstance"]["code"] == 200

    # Asserting deleted instance available or not
    instance_list = await list_instance_api(access_token)
    print(json.dumps(instance_list, indent=3))

    for instance in instance_list:
        assert instance_id != instance["id"]


async def assert_instance_api(instance_id: str, instance_data: Instance, access_token):
    instance_response_data = await get_specific_instance_api(instance_id, access_token)
    assert instance_response_data["id"] == instance_id
    assert instance_response_data["name"] == instance_data.name
    assert instance_response_data["subdomain"] == instance_data.subdomain
    assert instance_response_data["description"] == instance_data.description
    assert instance_response_data["instanceAdmins"][0] == config.login_email
