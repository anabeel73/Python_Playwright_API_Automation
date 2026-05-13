import json

import pytest

from api_helper_functions.crm.calllog.calllog_api_methods import (
    list_calllog_api,
    get_specific_calllog_api,
    create_calllog_api,
    get_customview_calllog_api,
    update_calllog_api,
    delete_calllog_api,
)
from models.CallLog import CallLog


class TestApiCallLog:
    @pytest.mark.api
    @pytest.mark.case_id("tc-1652")
    @pytest.mark.case_id("tc-1653")
    @pytest.mark.case_id("tc-1654")
    @pytest.mark.case_id("tc-1655")
    @pytest.mark.case_id("tc-1656")
    @pytest.mark.skip("need to pass token")
    async def test_api_cal_log_crud(self, access_token: str):
        call_log_data = CallLog()

        await create_calllog_api(call_log_data, access_token)
        await list_calllog_api(access_token)

        await get_specific_calllog_api(call_log_data.id, access_token)
        await get_customview_calllog_api(call_log_data, access_token)
        new_call_log_data = CallLog(id=call_log_data.id)
        await update_calllog_api(call_log_data.id, new_call_log_data, access_token)
        await delete_calllog_api(call_log_data.id, access_token)
