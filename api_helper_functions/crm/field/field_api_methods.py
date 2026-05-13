import json
from Config import config
from models.CustomField import CustomField
from api_helper_functions.base.BaseApiFunctions import get_api_response
from api_helper_functions.crm.field.FieldApiQueries import FieldApiQueries

crm_url = config.crm_url


async def create_int_field_api(int_field_data: CustomField, access_token: str):
    # Creating int field
    create_int_field_query = await FieldApiQueries().get_create_int_field_query(
        int_field_data
    )
    print(create_int_field_query)

    response_body = await get_api_response(
        crm_url, create_int_field_query, access_token
    )
    print(json.dumps(response_body, indent=3))

    assert response_body["data"]["CreateIntField"]["code"] == 200
    assert (
        response_body["data"]["CreateIntField"]["data"]["dataType"]
        == int_field_data.data_type_list[0]
    )
    field_id = response_body["data"]["CreateIntField"]["data"]["id"]
    return field_id


async def create_date_field_api(date_field_data: CustomField, access_token: str):
    # Creating date field
    create_date_field_query = await FieldApiQueries().get_create_date_field_query(
        date_field_data
    )
    print(create_date_field_query)

    response_body = await get_api_response(
        crm_url, create_date_field_query, access_token
    )
    print(json.dumps(response_body, indent=3))

    assert response_body["data"]["CreateDateField"]["code"] == 200
    assert (
        response_body["data"]["CreateDateField"]["data"]["dataType"]
        == date_field_data.data_type_list[2]
    )
    date_field_id = response_body["data"]["CreateDateField"]["data"]["id"]
    return date_field_id


async def create_general_field_api(general_field_data: CustomField, access_token: str):
    # Creating general field
    create_general_field_query = await FieldApiQueries().get_create_general_field_query(
        general_field_data
    )
    print(create_general_field_query)

    response_body = await get_api_response(
        crm_url, create_general_field_query, access_token
    )
    print(json.dumps(response_body, indent=3))

    assert response_body["data"]["CreateGeneralField"]["code"] == 200
    assert (
        response_body["data"]["CreateGeneralField"]["data"]["dataType"]
        == general_field_data.data_type
    )
    general_field_id = response_body["data"]["CreateGeneralField"]["data"]["id"]
    return general_field_id


async def update_int_field_api(
    int_field_id: str, int_field_data: CustomField, access_token: str
):
    # Updating the int field
    update_int_query = await FieldApiQueries().get_update_int_field_query(
        int_field_id, int_field_data
    )
    print(update_int_query)
    response_body = await get_api_response(crm_url, update_int_query, access_token)
    print(json.dumps(response_body, indent=3))

    assert response_body["data"]["UpdateIntField"]["code"] == 400
    assert (
        response_body["data"]["UpdateIntField"]["message"] == "Field update not allowed"
    )
    assert (
        response_body["data"]["UpdateIntField"]["messageKey"]
        == "field-update-not-allowed"
    )


async def update_date_api(
    date_field_id: str, date_field_data: CustomField, access_token: str
):
    # Updating the date field
    update_date_field_query = await FieldApiQueries().get_update_date_field_query(
        date_field_id, date_field_data
    )
    print(update_date_field_query)
    response_body = await get_api_response(
        crm_url, update_date_field_query, access_token
    )
    print(json.dumps(response_body, indent=3))

    assert response_body["data"]["UpdateDateField"]["code"] == 400
    assert (
        response_body["data"]["UpdateDateField"]["message"]
        == "Field update not allowed"
    )
    assert (
        response_body["data"]["UpdateDateField"]["messagekey"]
        == "field-update-not-allowed"
    )


async def update_general_field_api(
    gen_field_id: str, gen_field_data: CustomField, access_token: str
):
    # Updating the general field
    update_gen_field_query = await FieldApiQueries().get_update_general_field_query(
        gen_field_id, gen_field_data
    )
    print(update_gen_field_query)
    response_body = await get_api_response(
        crm_url, update_gen_field_query, access_token
    )
    print(json.dumps(response_body, indent=3))

    assert response_body["data"]["UpdateGeneralField"]["code"] == 400
    assert (
        response_body["data"]["UpdateGeneralField"]["message"]
        == "Field update not allowed"
    )
    assert (
        response_body["data"]["UpdateGeneralField"]["messagekey"]
        == "field-update-not-allowed"
    )
