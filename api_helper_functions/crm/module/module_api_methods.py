import json
from Config import config
from models.CustomModule import CustomModule
from api_helper_functions.base.BaseApiFunctions import get_api_response
from api_helper_functions.crm.module.ModuleApiQueries import ModuleApiQueries

crm_url = config.crm_url


async def list_module_api(access_token: str):
    list_modules_query = await ModuleApiQueries().get_list_module_query()
    response_body = await get_api_response(crm_url, list_modules_query, access_token)
    print(response_body)
    print(json.dumps(response_body, indent=3))

    assert response_body["data"]["fetchModule"]["code"] == 200
    module_list = response_body["data"]["fetchModule"]["data"]
    return module_list


async def get_specific_module_api(module_id: str, access_token: str):
    specif_module_query = await ModuleApiQueries().get_specific_module_query(module_id)
    response_body = await get_api_response(crm_url, specif_module_query, access_token)
    print(json.dumps(response_body, indent=3))

    assert response_body["data"]["fetchModule"]["code"] == 200
    module_response_data = response_body["data"]["fetchModule"]["data"][0]
    return module_response_data


async def create_module_api(module_data: CustomModule, access_token: str):
    # Creating contact
    create_module_query = await ModuleApiQueries().get_create_module_query(module_data)
    print(create_module_query)

    response_body = await get_api_response(crm_url, create_module_query, access_token)
    print(json.dumps(response_body, indent=3))
    print(response_body)

    assert response_body["data"]["createModule"]["code"] == 200
    module_id = response_body["data"]["createModule"]["data"]["id"]

    # Asserting created module data
    await assert_module_api(module_id, module_data)

    # Returning module ID
    module_data.id = module_id
    return module_id


async def delete_module_api(module_id: str, access_token: str):
    # Deleting the module
    delete_module_query = await ModuleApiQueries().get_delete_module_query(module_id)
    response_body = await get_api_response(crm_url, delete_module_query, access_token)

    assert response_body["data"]["deleteModule"]["code"] == 200
    module_list = await list_module_api()
    deleted_modules = module_list["data"]["deleteModule"]["recordStatus"] == "d"
    for dmodule in deleted_modules:
        assert module_id == dmodule["id"]
    for module in module_list:
        assert module_id != module["id"]


async def update_module_api(
    module_id: str, module_data: CustomModule, access_token: str
):
    # Updating the module
    update_module_query = await ModuleApiQueries().get_update_module_query(module_id)
    response_body = await get_api_response(crm_url, update_module_query, access_token)

    assert response_body["data"]["updateModule"]["code"] == 200
    await assert_module_api(module_id, module_data)


async def assert_module_api(module_id: str, module_data: CustomModule):
    module_response_data = await get_specific_module_api(module_id)
    assert module_response_data["id"] == module_id
    assert module_response_data["name"] == module_data.name
    assert module_response_data["label"] == module_data.label
