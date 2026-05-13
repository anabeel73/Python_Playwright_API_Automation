import json
from Config import config
from models.BulkImportJob import BulkImportJob
from api_helper_functions.base.BaseApiFunctions import get_api_response
from api_helper_functions.crm.bulkimportjob.BulkimportjobApiQueries import (
    BulkimportjobApiQueries,
)

crm_url = config.crm_url


async def list_bulkimportjob_api(access_token: str):
    list_bulkimportjob_query = (
        await BulkimportjobApiQueries().get_list_bulkimportjob_query()
    )
    response_body = await get_api_response(
        crm_url, list_bulkimportjob_query, access_token
    )
    assert response_body["data"]["fetchBulkImportJob"]["code"] == 200
    bulkimportjob_list = response_body["data"]["fetchBulkImportJob"]["data"]
    return bulkimportjob_list


async def get_specific_bulkimportjob_api(bulkimportjob_id: str, access_token: str):
    specif_bulkimportjob_query = (
        await BulkimportjobApiQueries().get_specific_bulkimportjob_query(
            bulkimportjob_id
        )
    )
    print(specif_bulkimportjob_query)
    response_body = await get_api_response(
        crm_url, specif_bulkimportjob_query, access_token
    )
    print(json.dumps(response_body, indent=3))

    assert response_body["data"]["fetchBulkImportJob"]["code"] == 200
    bulkimportjob_response_data = response_body["data"]["fetchBulkImportJob"]["data"][0]
    return bulkimportjob_response_data


async def create_bulkimportjob_api(
    bulkimportjob_data: BulkImportJob, access_token: str
):
    # Creating bulkimportjob
    create_bulkimportjob_query = (
        await BulkimportjobApiQueries().get_create_bulkimportjob_query(
            bulkimportjob_data
        )
    )
    print(create_bulkimportjob_query)

    response_body = await get_api_response(
        crm_url, create_bulkimportjob_query, access_token
    )
    print(json.dumps(response_body, indent=3))

    assert response_body["data"]["createBulkImportJob"]["code"] == 200
    bulkimportjob_id = response_body["data"]["createBulkImportJob"]["data"]["id"]

    # Asserting created bulkimportjob data
    await assert_bulkimportjob_api(bulkimportjob_id, bulkimportjob_data)

    # Returning bulkimportjob ID
    bulkimportjob_data.id = bulkimportjob_id
    return bulkimportjob_id


async def delete_bulkimportjob_api(bulkimportjob_id: str, access_token: str):
    # Deleting the bulkimportjob
    delete_bulkimportjob_query = (
        await BulkimportjobApiQueries().get_delete_bulkimportjob_query(bulkimportjob_id)
    )
    response_body = await get_api_response(
        crm_url, delete_bulkimportjob_query, access_token
    )

    assert response_body["data"]["deleteBulkImportJob"]["code"] == 200
    d_bulkimportjob_id = response_body["data"]["deleteBulkImportJob"]["data"]["id"]
    bulkimportjob_list = await list_bulkimportjob_api()

    assert bulkimportjob_id == d_bulkimportjob_id
    for bulkimportjob in bulkimportjob_list:
        assert bulkimportjob_id != bulkimportjob["id"]


async def update_bulkimportjob_api(
    bulkimportjob_id: str, bulkimportjob_data: BulkImportJob, access_token: str
):
    # Updating the bulkimportjob
    update_bulkimportjob_query = (
        await BulkimportjobApiQueries().get_update_bulkimportjob_query(
            bulkimportjob_id, bulkimportjob_data
        )
    )
    response_body = await get_api_response(
        crm_url, update_bulkimportjob_query, access_token
    )

    assert response_body["data"]["updateBulkImportJob"]["code"] == 200
    await assert_bulkimportjob_api(bulkimportjob_id, bulkimportjob_data)


async def assert_bulkimportjob_api(
    bulkimportjob_id: str, bulkimportjob_data: BulkImportJob
):
    bulkimportjob_response_data = await get_specific_bulkimportjob_api(bulkimportjob_id)
    assert bulkimportjob_response_data["id"] == bulkimportjob_id
    assert bulkimportjob_response_data["name"] == bulkimportjob_data.name
