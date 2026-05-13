import json
import humps
from Config import config
from models.Lead import Lead
from api_helper_functions.base.BaseApiFunctions import get_api_response
from api_helper_functions.crm.lead.LeadApiQueries import LeadApiQueries

crm_url = config.crm_url


async def list_lead_api(access_token: str):
    list_leads_query = await LeadApiQueries().get_list_lead_query()
    response_body = await get_api_response(crm_url, list_leads_query, access_token)
    # print(json.dumps(response_body, indent=3))

    assert response_body["data"]["fetchLead"]["code"] == 200
    lead_list = response_body["data"]["fetchLead"]["data"]
    return lead_list


async def get_specific_lead_api(lead_id: str, access_token: str):
    specif_lead_query = await LeadApiQueries().get_specific_lead_query(lead_id)
    response_body = await get_api_response(crm_url, specif_lead_query, access_token)
    # print(json.dumps(response_body, indent=3))

    assert response_body["data"]["fetchLead"]["code"] == 200
    lead_response_data = response_body["data"]["fetchLead"]["data"][0]
    return lead_response_data


async def create_lead_api(lead_data: Lead, access_token: str):
    # Creating lead
    create_lead_query = await LeadApiQueries().get_create_lead_query(lead_data)
    # print(create_lead_query)

    response_body = await get_api_response(crm_url, create_lead_query, access_token)
    # print(json.dumps(response_body, indent=3))

    assert response_body["data"]["createLead"]["code"] == 200
    lead_id = response_body["data"]["createLead"]["data"]["id"]

    # Asserting created lead data
    await assert_lead_api(lead_id, lead_data)

    # Returning lead ID
    lead_data.id = lead_id
    return lead_id


async def delete_lead_api(lead_id: str, access_token: str):
    # Deleting the lead
    delete_lead_query = await LeadApiQueries().get_delete_lead_query(lead_id)
    response_body = await get_api_response(crm_url, delete_lead_query, access_token)

    assert response_body["data"]["deleteLead"]["code"] == 200
    d_lead_id = response_body["data"]["deleteLead"]["data"]["id"]
    lead_list = await list_lead_api()

    assert lead_id == d_lead_id
    for lead in lead_list:
        assert lead_id != lead["id"]


async def update_lead_api(lead_id: str, lead_data: Lead, access_token: str):
    # Updating the lead
    update_lead_query = await LeadApiQueries().get_update_lead_query(lead_id, lead_data)
    response_body = await get_api_response(crm_url, update_lead_query, access_token)

    assert response_body["data"]["updateLead"]["code"] == 200
    await assert_lead_api(lead_id, lead_data)


async def assert_lead_api(lead_id: str, lead_data: Lead):
    lead_response_data = await get_specific_lead_api(lead_id)
    lead_response_data = humps.decamelize(lead_response_data)
    assert lead_response_data == lead_data
    # assert lead_response_data["id"] == lead_id
    # assert lead_response_data["name"] == lead_data.last_name
    # assert lead_response_data["email"] == lead_data.email.lower()
    # assert lead_response_data["phoneNumber"] == lead_data.phone_number
    # assert lead_response_data["billingAddress"] == lead_data.billing_address
    # assert lead_response_data["shippingAddress"] == lead_data.shipping_address
    # assert lead_response_data["expectedRevenue"] == lead_data.expected_revenue
