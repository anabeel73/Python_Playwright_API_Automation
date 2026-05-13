import json

import pytest

from api_helper_functions.crm.widget.widget_api_methods import (
    list_widget_api,
    get_specific_widget_api,
    create_widget_api,
    update_widget_api,
    delete_widget_api,
)
from models.Widget import Widget


class TestApiWidget:
    @pytest.mark.api
    @pytest.mark.case_id("tc-1737")
    @pytest.mark.case_id("tc-1738")
    @pytest.mark.case_id("tc-1739")
    @pytest.mark.case_id("tc-1740")
    @pytest.mark.case_id("tc-1741")
    @pytest.mark.skip("This test is under development")
    async def test_api_widget_crud(self, access_token: str):
        widget_data = Widget()

        await create_widget_api(widget_data, access_token)
        await list_widget_api(access_token)

        response_body = await get_specific_widget_api(widget_data.id, access_token)
        new_widget_data = Widget(id=widget_data.id)
        await update_widget_api(widget_data.id, new_widget_data, access_token)
        print(json.dumps(response_body, indent=3))
        await delete_widget_api(widget_data.id, access_token)
