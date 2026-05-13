import json
from Config import config
from models.Organization import Organization
from api_helper_functions.base.BaseApiFunctions import get_api_response
from api_helper_functions.crm.organization.OrganizationApiQueries import (
    OrganizationApiQueries,
)

crm_url = config.crm_url


async def list_organization_api(access_token: str):
    list_organization_query = (
        await OrganizationApiQueries().get_list_organization_query()
    )
    response_body = await get_api_response(
        crm_url, list_organization_query, access_token
    )
    print(json.dumps(response_body, indent=3))

    assert response_body["data"]["fetchOrganization"]["code"] == 200
    organization_list = response_body["data"]["fetchOrganization"]["data"]
    return organization_list


async def get_specific_organization_api(organization_id: str, access_token: str):
    specif_organization_query = (
        await OrganizationApiQueries().get_specific_organization_query(organization_id)
    )
    response_body = await get_api_response(
        crm_url, specif_organization_query, access_token
    )
    assert response_body["data"]["fetchOrganization"]["code"] == 200
    organization_response_data = response_body["data"]["fetchOrganization"]["data"][0]
    return organization_response_data


async def create_organization_api(organization_data: Organization, access_token: str):
    # Creating organization
    create_organization_query = (
        await OrganizationApiQueries().get_create_organization_query(organization_data)
    )
    print(create_organization_query)

    response_body = await get_api_response(
        crm_url, create_organization_query, access_token
    )
    print(json.dumps(response_body, indent=3))

    assert response_body["data"]["createOrganization"]["code"] == 200
    organization_id = response_body["data"]["createOrganization"]["data"]["id"]

    # Asserting created organization data
    await assert_organization_api(organization_id, organization_data, access_token)

    # Returning organization ID
    organization_data.id = organization_id
    return organization_id


async def update_organization_api(
    organization_id: str, organization_data: Organization, access_token: str
):
    # Updating the organization
    update_organization_query = (
        await OrganizationApiQueries().get_update_organization_query(
            organization_id, organization_data
        )
    )
    response_body = await get_api_response(
        crm_url, update_organization_query, access_token
    )

    assert response_body["data"]["updateOrganization"]["code"] == 200
    await assert_organization_api(organization_id, organization_data, access_token)


async def delete_organization_api(organization_id: str, access_token: str):
    # Deleting the organization
    delete_organization_query = (
        await OrganizationApiQueries().get_delete_organization_query(organization_id)
    )
    response_body = await get_api_response(
        crm_url, delete_organization_query, access_token
    )

    assert response_body["data"]["deleteOrganization"]["code"] == 200
    d_organization_id = response_body["data"]["deleteOrganization"]["data"]["id"]
    organization_list = await list_organization_api(access_token)

    assert organization_id == d_organization_id
    for organization in organization_list:
        assert organization_id != organization["id"]


async def assert_organization_api(
    organization_id: str, organization_data: Organization, access_token
):
    organization_response_data = await get_specific_organization_api(
        organization_id, access_token
    )
    assert organization_response_data["id"] == organization_id
    assert organization_response_data["name"] == organization_data.organization_name
    assert organization_response_data["email"] == organization_data.email.lower()
    assert organization_response_data["phoneNumber"] == organization_data.phone_number
    assert organization_response_data["website"] == organization_data.website
    assert (
        organization_response_data["billingAddress"]
        == organization_data.billing_address
    )
    assert organization_response_data["billingCity"] == organization_data.billing_city
    assert (
        organization_response_data["billingCountry"]
        == organization_data.billing_country
    )
    assert organization_response_data["billingState"] == organization_data.billing_state
    assert (
        organization_response_data["billingZipcode"]
        == organization_data.billing_zipcode
    )
    assert (
        organization_response_data["shippingAddress"]
        == organization_data.shipping_address
    )
    assert (
        organization_response_data["shippingCountry"]
        == organization_data.shipping_country
    )
    assert organization_response_data["shippingCity"] == organization_data.shipping_city
    assert (
        organization_response_data["shippingState"] == organization_data.shipping_state
    )
    assert (
        organization_response_data["shippingZipcode"]
        == organization_data.shipping_zipcode
    )
