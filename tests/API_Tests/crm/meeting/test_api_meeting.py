import json

import pytest

from api_helper_functions.crm.meeting.meeting_api_methods import (
    list_meeting_api,
    get_specific_meeting_api,
    create_meeting_api,
    update_meeting_api,
    delete_meeting_api,
)
from models.Meeting import Meeting


class TestApiMeeting:
    # @pytest.mark.api
    @pytest.mark.case_id("tc-1652")
    @pytest.mark.case_id("tc-1653")
    @pytest.mark.case_id("tc-1654")
    @pytest.mark.case_id("tc-1655")
    @pytest.mark.case_id("tc-1656")
    @pytest.mark.skip("This test is under development")
    async def test_api_meeting_crud(self, access_token: str):
        meeting_data = Meeting()

        await create_meeting_api(meeting_data, access_token)
        await list_meeting_api(access_token)

        response_body = await get_specific_meeting_api(meeting_data.id, access_token)
        new_meeting_data = Meeting(id=meeting_data.id)
        await update_meeting_api(meeting_data.id, new_meeting_data, access_token)
        print(json.dumps(response_body, indent=3))
        await delete_meeting_api(meeting_data.id, access_token)
