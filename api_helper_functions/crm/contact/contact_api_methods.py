import json
from Config import config
from models.Contact import Contact
from api_helper_functions.base.BaseApiFunctions import get_api_response
from api_helper_functions.crm.contact.ContactApiQueries import ContactApiQueries

crm_url = config.crm_url


async def list_contact_api(access_token: str):
    list_contacts_query = await ContactApiQueries().get_list_contact_query()
    response_body = await get_api_response(crm_url, list_contacts_query, access_token)

    assert response_body["data"]["fetchContact"]["code"] == 200
    contact_list = response_body["data"]["fetchContact"]["data"]
    return contact_list


async def get_specific_contact_api(contact_id: str, access_token: str):
    specif_contact_query = await ContactApiQueries().get_specific_contact_query(
        contact_id
    )
    response_body = await get_api_response(crm_url, specif_contact_query, access_token)
    print(json.dumps(response_body, indent=3))

    assert response_body["data"]["fetchContact"]["code"] == 200
    contact_response_data = response_body["data"]["fetchContact"]["data"][0]
    return contact_response_data


async def create_contact_api(contact_data: Contact, access_token: str):
    # Creating contact
    create_contacts_query = await ContactApiQueries().get_create_contact_query(
        contact_data
    )
    response_body = await get_api_response(crm_url, create_contacts_query, access_token)
    print(json.dumps(response_body))
    assert response_body["data"]["createContact"]["code"] == 200
    contact_id = response_body["data"]["createContact"]["data"]["id"]

    # Asserting created contact data
    await assert_contact_api(contact_id, contact_data, access_token)

    # Returning contact ID
    contact_data.id = contact_id
    return contact_id


async def delete_contact_api(contact_id: str, access_token: str):
    # Deleting the contact
    delete_contact_query = await ContactApiQueries().get_delete_contact_query(
        contact_id
    )
    response_body = await get_api_response(crm_url, delete_contact_query, access_token)

    assert response_body["data"]["deleteContact"]["code"] == 200

    # Asserting deleted contact available or not
    contact_list = await list_contact_api(access_token)
    if isinstance(contact_list, list):
        contact_ids = [contact["id"] for contact in contact_list]
        # assert contact_id in contact_ids
        assert contact_id not in contact_ids, "Deleted contact ID found in contact list"
    else:
        print("contact_list is not in the expected list format.")


async def update_contact_api(contact_id: str, new_contact_data, access_token: str):
    # Updating the contact
    update_contact_query = await ContactApiQueries().get_update_contact_query(
        new_contact_data
    )
    response_body = await get_api_response(crm_url, update_contact_query, access_token)

    assert response_body["data"]["updateContact"]["code"] == 200
    await assert_contact_api(contact_id, new_contact_data, access_token)


async def assert_contact_api(contact_id: str, contact_data, access_token):
    contact_response_data = await get_specific_contact_api(contact_id, access_token)
    assert contact_response_data["id"] == contact_id
    assert contact_response_data["name"] == contact_data.last_name
    assert contact_response_data["email"] == contact_data.email.lower()
    assert contact_response_data["phoneNumber"] == contact_data.phone_number
    expected_dob = contact_data.dob_for_api.strftime("%Y-%m-%d")
    assert contact_response_data["dob"] == expected_dob
    assert contact_response_data["billingAddress"] == contact_data.billing_address
    assert contact_response_data["shippingAddress"] == contact_data.shipping_address
