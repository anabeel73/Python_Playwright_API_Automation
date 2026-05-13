import json
from Config import config
from models.Deal import Deal
from api_helper_functions.base.BaseApiFunctions import get_api_response
from api_helper_functions.crm.deal.DealApiQueries import DealApiQueries

crm_url = config.crm_url


async def list_deal_api(access_token: str):
    list_deals_query = await DealApiQueries().get_list_deal_query()
    response_body = await get_api_response(crm_url, list_deals_query, access_token)
    # print(json.dumps(response_body, indent=3))

    assert response_body["data"]["fetchDeal"]["code"] == 200
    deal_list = response_body["data"]["fetchDeal"]["data"]
    return deal_list


async def get_specific_deal_api(deal_id: str, access_token: str):
    specif_deal_query = await DealApiQueries().get_specific_deal_query(deal_id)
    response_body = await get_api_response(crm_url, specif_deal_query, access_token)
    print(json.dumps(response_body, indent=3))

    assert response_body["data"]["fetchDeal"]["code"] == 200
    deal_response_data = response_body["data"]["fetchDeal"]["data"][0]
    return deal_response_data


async def create_deal_api(deal_data: Deal, access_token: str):
    # Creating deal
    create_deal_query = await DealApiQueries().get_create_deal_query(deal_data)
    print(create_deal_query)

    response_body = await get_api_response(crm_url, create_deal_query, access_token)
    print(json.dumps(response_body, indent=3))

    assert response_body["data"]["createDeal"]["code"] == 200
    deal_id = response_body["data"]["createDeal"]["data"]["id"]

    # Asserting created deal data
    await assert_deal_api(deal_id, deal_data, access_token)

    # Returning deal ID
    deal_data.id = deal_id
    return deal_id


async def delete_deal_api(deal_id: str, access_token: str):
    # Deleting the deal
    delete_deal_query = await DealApiQueries().get_delete_deal_query(deal_id)
    response_body = await get_api_response(crm_url, delete_deal_query, access_token)

    assert response_body["data"]["deleteDeal"]["code"] == 200
    d_deal_id = response_body["data"]["deleteDeal"]["data"]["id"]
    deal_list = await list_deal_api(access_token)

    assert deal_id == d_deal_id
    for deal in deal_list:
        assert deal_id != deal["id"]


async def update_deal_api(deal_id: str, deal_data: Deal, access_token: str):
    # Updating the deal
    update_deal_query = await DealApiQueries().get_update_deal_query(deal_id, deal_data)
    response_body = await get_api_response(crm_url, update_deal_query, access_token)

    assert response_body["data"]["updateDeal"]["code"] == 200
    await assert_deal_api(deal_id, deal_data, access_token)


async def assert_deal_api(deal_id: str, deal_data: Deal, access_token):
    deal_response_data = await get_specific_deal_api(deal_id, access_token)
    assert deal_response_data["id"] == deal_id
    assert deal_response_data["name"] == deal_data.deal_name
    assert deal_response_data["email"] == deal_data.email
    assert deal_response_data["phoneNumber"] == deal_data.phone_number
    assert deal_response_data["dealSource"] == deal_data.deal_source
    # assert deal_response_data["currency"] == uuid.uuid4(deal_data.currency)
