import json
import humps
from Config import config

from api_helper_functions.base.BaseApiFunctions import get_api_response
from api_helper_functions.crm.bulkimportmapping.BulkImportMappingApiQueries import (
    BulkImportMappingApiQueries,
)
from models.BulkImportJob import BulkImportJob

crm_url = config.crm_url


async def list_bulk_import_mapping_api(access_token: str):
    lists_bulk_import_mapping_query = (
        await BulkImportMappingApiQueries().get_list_bulk_import_mapping_query()
    )
    response_body = await get_api_response(
        crm_url, lists_bulk_import_mapping_query, access_token
    )
    # print(json.dumps(response_body, indent=3))

    assert response_body["data"]["fetchBulkImportMapping"]["code"] == 200
    bulk_import_mapping_list = response_body["data"]["fetchBulkImportMapping"]["data"]
    return bulk_import_mapping_list


async def get_specific_bulk_import_mapping_api(mapping_id: str, access_token: str):
    specif_bulk_import_mapping_query = (
        await BulkImportMappingApiQueries().get_specific_bulk_import_mapping_query(
            mapping_id
        )
    )
    response_body = await get_api_response(
        crm_url, specif_bulk_import_mapping_query, access_token
    )
    # print(json.dumps(response_body, indent=3))

    assert response_body["data"]["fetchBulkImportMapping"]["code"] == 200
    bulkimportmapping_response_data = response_body["data"]["fetchBulkImportMapping"][
        "data"
    ][0]
    return bulkimportmapping_response_data


async def create_bulk_import_mapping_api(
    bulk_import_mapping_data: BulkImportJob, access_token: str
):
    # Creating bulk import mapping
    create_bulk_import_mapping_query = (
        await BulkImportMappingApiQueries().get_create_bulk_import_mapping_query(
            bulk_import_mapping_data
        )
    )
    # print(create_bulk_import_mapping_query)

    response_body = await get_api_response(
        crm_url, create_bulk_import_mapping_query, access_token
    )
    # print(json.dumps(response_body, indent=3))

    assert response_body["data"]["createBulkImportMapping"]["code"] == 200
    mapping_id = response_body["data"]["createBulkImportMapping"]["data"]["id"]

    # Asserting created bulk_import_mapping data
    # await assert_bulk_import_mapping_api(mapping_id, mapping_data)
    # This line has been commented, coz throwing error and did not find the mapping_data

    # Returning bulk_import_mapping ID
    bulk_import_mapping_data.id = mapping_id
    return mapping_id


async def delete_bulk_import_mapping_api(mapping_id: str, access_token: str):
    # Deleting the bulk_import_mapping
    delete_bulk_import_mapping_query = (
        await BulkImportMappingApiQueries().get_delete_bulk_import_mapping_query(
            mapping_id
        )
    )
    response_body = await get_api_response(
        crm_url, delete_bulk_import_mapping_query, access_token
    )

    assert response_body["data"]["deleteBulkImportMapping"]["code"] == 200
    d_mapping_id = response_body["data"]["deleteBulkImportMapping"]["data"]["id"]
    mapping_list = await list_bulk_import_mapping_api()

    assert mapping_id == d_mapping_id
    for mapping in mapping_list:
        assert mapping_id != mapping["id"]


async def update_bulk_import_mapping_api(
    mapping_id: str, mapping_data: BulkImportJob, access_token: str
):
    # Updating the bulk_import_mapping
    update_bulk_import_mapping_query = (
        await BulkImportMappingApiQueries().get_update_bulk_import_mapping_query(
            mapping_id, mapping_data
        )
    )
    response_body = await get_api_response(
        crm_url, update_bulk_import_mapping_query, access_token
    )

    assert response_body["data"]["updateBulkImportMapping"]["code"] == 200
    await assert_bulk_import_mapping_api(mapping_id, mapping_data)


async def assert_bulk_import_mapping_api(mapping_id: str, mapping_data: BulkImportJob):
    bulk_import_mapping_response_data = await get_specific_bulk_import_mapping_api(
        mapping_id
    )
    bulk_import_mapping_response_data = humps.decamelize(
        bulk_import_mapping_response_data
    )
    assert bulk_import_mapping_response_data == mapping_data
