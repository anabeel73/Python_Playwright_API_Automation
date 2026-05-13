import json
from Config import config
from models.Meeting import Meeting
from api_helper_functions.base.BaseApiFunctions import get_api_response
from api_helper_functions.crm.meeting.MeetingApiQueries import MeetingApiQueries

crm_url = config.crm_url


async def list_meeting_api(access_token: str):
    list_meeting_query = await MeetingApiQueries().get_list_meeting_query()
    response_body = await get_api_response(crm_url, list_meeting_query, access_token)
    # print(json.dumps(response_body, indent=3))

    assert response_body["data"]["fetchMeeting"]["code"] == 200
    meeting_list = response_body["data"]["fetchMeeting"]["data"]
    return meeting_list


async def get_specific_meeting_api(meeting_id: str, access_token: str):
    specif_meeting_query = await MeetingApiQueries().get_specific_meeting_query(
        meeting_id
    )
    response_body = await get_api_response(crm_url, specif_meeting_query, access_token)
    print(json.dumps(response_body, indent=3))

    assert response_body["data"]["fetchMeeting"]["code"] == 200
    meeting_response_data = response_body["data"]["fetchMeeting"]["data"][0]
    return meeting_response_data


async def create_meeting_api(meeting_data: Meeting, access_token: str):
    # Creating meeting
    create_meeting_query = await MeetingApiQueries().get_create_meeting_query(
        meeting_data
    )
    print(create_meeting_query)

    response_body = await get_api_response(crm_url, create_meeting_query, access_token)
    print(json.dumps(response_body, indent=3))

    assert response_body["data"]["createMeeting"]["code"] == 200
    meeting_id = response_body["data"]["createMeeting"]["data"]["id"]

    # Asserting created meeting data
    await assert_meeting_api(meeting_id, meeting_data)

    # Returning meeting ID
    meeting_data.id = meeting_id
    return meeting_id


async def delete_meeting_api(meeting_id: str, access_token: str):
    # Deleting the meeting
    delete_meeting_query = await MeetingApiQueries().get_delete_meeting_query(
        meeting_id
    )
    response_body = await get_api_response(crm_url, delete_meeting_query, access_token)

    assert response_body["data"]["deleteMeeting"]["code"] == 200
    d_meeting_id = response_body["data"]["deleteMeeting"]["data"]["id"]
    meeting_list = await list_meeting_api()

    assert meeting_id == d_meeting_id
    for meeting in meeting_list:
        assert meeting_id != meeting["id"]


async def update_meeting_api(meeting_id: str, meeting_data: Meeting, access_token: str):
    # Updating the meeting
    update_meeting_query = await MeetingApiQueries().get_update_meeting_query(
        meeting_id, meeting_data
    )
    response_body = await get_api_response(crm_url, update_meeting_query, access_token)

    assert response_body["data"]["updateMeeting"]["code"] == 200
    await assert_meeting_api(meeting_id, meeting_data)


async def assert_meeting_api(meeting_id: str, meeting_data: Meeting):
    meeting_response_data = await get_specific_meeting_api(meeting_id)
    assert meeting_response_data["id"] == meeting_id
    assert meeting_response_data["name"] == meeting_data.name
