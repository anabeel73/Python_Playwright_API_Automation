import json
from Config import config
from models.CustomView import CustomView
from api_helper_functions.base.BaseApiFunctions import get_api_response
from api_helper_functions.crm.moduleview.ModuleviewApiQueries import (
    ModuleviewApiQueries,
)

crm_url = crm_url = config.crm_url


async def list_moduleview_api(access_token: str):
    list_moduleview_query = await ModuleviewApiQueries().get_list_moduleview_query()
    response_body = await get_api_response(crm_url, list_moduleview_query, access_token)
    # print(json.dumps(response_body, indent=3))

    assert response_body["data"]["fetchModuleview"]["code"] == 200
    moduleview_list = response_body["data"]["fetchModuleview"]["data"]
    return moduleview_list


async def get_specific_moduleview_api(moduleview_id: str, access_token: str):
    specif_moduleview_query = (
        await ModuleviewApiQueries().get_specific_moduleview_query(moduleview_id)
    )
    print(specif_moduleview_query)
    response_body = await get_api_response(
        crm_url, specif_moduleview_query, access_token
    )
    print(json.dumps(response_body, indent=3))

    assert response_body["data"]["fetchModuleview"]["code"] == 200
    moduleview_response_data = response_body["data"]["fetchModuleview"]["data"][0]
    return moduleview_response_data


async def get_customview_moduleview_api(moduleview_data: CustomView, access_token: str):
    customview_moduleview_query = (
        await ModuleviewApiQueries().get_customview_moduleview_query(moduleview_data)
    )
    print(customview_moduleview_query)
    response_body = await get_api_response(
        crm_url, customview_moduleview_query, access_token
    )
    print(json.dumps(response_body, indent=3))

    assert response_body["data"]["fetchModuleview"]["code"] == 200
    moduleview_response_data = response_body["data"]["fetchModuleview"]["data"][0]
    return moduleview_response_data


# async def create_moduleview_api(moduleview_data: CustomView):
#     # Creating moduleview
#     create_moduleview_query = await ModuleviewApiQueries().get_create_moduleview_query(
#         moduleview_data
#     )
#     print(create_moduleview_query)

#     response_body = await get_api_response(crm_url, create_moduleview_query)
#     print(json.dumps(response_body, indent=3))

#     assert response_body["data"]["createCallLog"]["code"] == 200
#     moduleview_id = response_body["data"]["createCallLog"]["data"]["id"]

#     # Asserting created moduleview data
#     await assert_moduleview_api(moduleview_id, moduleview_data)

#     # Returning moduleview ID
#     moduleview_data.id = moduleview_id
#     return moduleview_id


# async def delete_moduleview_api(moduleview_id: str):
#     # Deleting the moduleview
#     delete_moduleview_query = await ModuleviewApiQueries().get_delete_moduleview_query(
#         moduleview_id
#     )
#     response_body = await get_api_response(crm_url, delete_moduleview_query)

#     assert response_body["data"]["deleteCallLog"]["code"] == 200
#     d_moduleview_id = response_body["data"]["deleteCallLog"]["data"]["id"]
#     moduleview_list = await list_moduleview_api()

#     assert moduleview_id == d_moduleview_id
#     for moduleview in moduleview_list:
#         assert moduleview_id != moduleview["id"]


# async def update_moduleview_api(moduleview_id: str, moduleview_data: CustomView):
#     # Updating the moduleview
#     update_moduleview_query = await ModuleviewApiQueries().get_update_moduleview_query(
#         moduleview_id, moduleview_data
#     )
#     response_body = await get_api_response(crm_url, update_moduleview_query)

#     assert response_body["data"]["updateCallLog"]["code"] == 200
#     await assert_moduleview_api(moduleview_id, moduleview_data)


# async def assert_moduleview_api(moduleview_id: str, moduleview_data: CustomView):
#     moduleview_response_data = await get_specific_moduleview_api(moduleview_id)
#     assert moduleview_response_data["id"] == moduleview_id
#     assert moduleview_response_data["name"] == moduleview_data.name
