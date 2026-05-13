import json
from xml.etree.ElementTree import indent

from Config import config
from models.CallLog import CallLog
from api_helper_functions.base.BaseApiFunctions import get_api_response
from api_helper_functions.crm.calllog.CalllogApiQueries import CalllogApiQueries

crm_url = config.crm_url


async def list_calllog_api(access_token: str):
    list_Calllog_query = await CalllogApiQueries().get_list_calllog_query()
    response_body = await get_api_response(crm_url, list_Calllog_query, access_token)
    # print(json.dumps(response_body, indent=3))

    assert response_body["data"]["fetchCallLog"]["code"] == 200
    Calllog_list = response_body["data"]["fetchCallLog"]["data"]
    return Calllog_list


async def get_specific_calllog_api(Calllog_id: str, access_token: str):
    specif_Calllog_query = await CalllogApiQueries().get_specific_calllog_query(
        Calllog_id
    )
    print(specif_Calllog_query)
    response_body = await get_api_response(crm_url, specif_Calllog_query, access_token)
    print(json.dumps(response_body, indent=3))

    assert response_body["data"]["fetchCallLog"]["code"] == 200
    Calllog_response_data = response_body["data"]["fetchCallLog"]["data"][0]
    return Calllog_response_data


async def get_customview_calllog_api(calllog_data: CallLog, access_token: str):
    customview_calllog_query = await CalllogApiQueries().get_customview_calllog_query(
        calllog_data
    )
    print(customview_calllog_query)
    response_body = await get_api_response(
        crm_url, customview_calllog_query, access_token
    )
    print(json.dumps(response_body, indent=3))

    assert response_body["data"]["fetchCallLog"]["code"] == 200
    Calllog_response_data = response_body["data"]["fetchCallLog"]["data"][0]
    return Calllog_response_data


async def create_calllog_api(Calllog_data: CallLog, access_token: str):
    # Creating Calllog
    create_Calllog_query = await CalllogApiQueries().get_create_calllog_query(
        Calllog_data
    )
    print(create_Calllog_query)

    response_body = await get_api_response(crm_url, create_Calllog_query, access_token)
    print(json.dumps(response_body, indent=3))

    assert response_body["data"]["createCallLog"]["code"] == 200
    Calllog_id = response_body["data"]["createCallLog"]["data"]["id"]

    await assert_calllog_api(Calllog_id, Calllog_data, access_token)

    Calllog_data.id = Calllog_id
    return Calllog_id


async def delete_calllog_api(Calllog_id: str, access_token: str):
    # Deleting the Calllog
    delete_Calllog_query = await CalllogApiQueries().get_delete_calllog_query(
        Calllog_id
    )
    response_body = await get_api_response(crm_url, delete_Calllog_query, access_token)

    assert response_body["data"]["deleteCallLog"]["code"] == 200
    d_Calllog_id = response_body["data"]["deleteCallLog"]["data"]["id"]
    Calllog_list = await list_calllog_api(access_token)

    assert Calllog_id == d_Calllog_id
    for Calllog in Calllog_list:
        assert Calllog_id != Calllog["id"]


async def update_calllog_api(Calllog_id: str, Calllog_data: CallLog, access_token: str):
    # Updating the Calllog
    update_Calllog_query = await CalllogApiQueries().get_update_calllog_query(
        Calllog_id, Calllog_data
    )
    print(json.dumps(update_Calllog_query, indent=3))
    response_body = await get_api_response(crm_url, update_Calllog_query, access_token)
    print("response" + json.dumps(response_body, indent=3))
    assert response_body["data"]["updateCallLog"]["code"] == 200
    await assert_calllog_api(Calllog_id, Calllog_data, access_token)


async def description_extract(Calllog_id: str, access_token):
    call_log_response_data = await get_specific_calllog_api(Calllog_id, access_token)
    if "description" and "content" in call_log_response_data.get("description"):
        try:
            return "".join(
                content["text"]
                for paragraph in call_log_response_data.get("description")["content"]
                for content in paragraph.get("content", [])
                if "text" in content
            )
        except (KeyError, TypeError):
            return ""
    return ""


async def assert_calllog_api(Calllog_id: str, calllog_data: CallLog, access_token):
    call_log_response_data = await get_specific_calllog_api(Calllog_id, access_token)
    assert call_log_response_data["id"] == Calllog_id
    assert call_log_response_data["name"] == calllog_data.name
    print("calltype", call_log_response_data.get("callType"))
    print("calpurpose", call_log_response_data.get("callPurpose"))
    print("callresult", call_log_response_data.get("callResult"))
    print("description", call_log_response_data.get("description"))
    assert (
        call_log_response_data.get("callType") == "ba45bff9-eeb0-4e6f-95d9-a168bb8d9ec6"
    )
    assert (
        call_log_response_data.get("callPurpose")
        == "671566cb-6b8f-4896-af2d-b19d2480784c"
    )
    assert (
        call_log_response_data.get("callResult")
        == "2a2e2141-2d54-452f-8cd5-dee9023596ea"
    )
    assert call_log_response_data.get("callAgenda") == calllog_data.agenda
    text_content = await description_extract(Calllog_id, access_token)
    assert text_content == calllog_data.description
