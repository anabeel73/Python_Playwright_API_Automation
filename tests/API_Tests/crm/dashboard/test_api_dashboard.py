import json

import pytest

from api_helper_functions.crm.dashboard.dashboard_api_methods import (
    list_dashboard_api,
    get_specific_dashboard_api,
    create_dashboard_api,
    update_dashboard_api,
    delete_dashboard_api,
)
from api_helper_functions.crm.widget.widget_api_methods import list_widget_api
from models.HomeDashboard import HomeDashboard


class TestApiDashboard:
    @pytest.mark.api
    @pytest.mark.case_id("tc-1732")
    @pytest.mark.case_id("tc-1733")
    @pytest.mark.case_id("tc-1734")
    @pytest.mark.case_id("tc-1735")
    @pytest.mark.case_id("tc-1736")
    @pytest.mark.skip("This test is under development")
    async def test_api_dashboard_crud(self, access_token: str):
        dashboard_data = HomeDashboard()
        widget_key = await list_widget_api(access_token)
        widget_ids = [widget['moduleViewId'] for widget in widget_key]
        dashboard_data.widget_key_list = widget_ids
        await create_dashboard_api(dashboard_data, access_token)
        await list_dashboard_api(access_token)

        response_body = await get_specific_dashboard_api(
            dashboard_data.id, access_token
        )
        new_dashboard_data = HomeDashboard(id=dashboard_data.id)
        await update_dashboard_api(dashboard_data.id, new_dashboard_data, access_token)
        print(json.dumps(response_body, indent=3))
        await delete_dashboard_api(dashboard_data.id, access_token)
