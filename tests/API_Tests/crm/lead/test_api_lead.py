import json

import pytest

from api_helper_functions.crm.lead.lead_api_methods import (
    list_lead_api,
    get_specific_lead_api,
    create_lead_api,
    update_lead_api,
    delete_lead_api,
)
from models.Lead import Lead


class TestApiLead:
    @pytest.mark.api
    @pytest.mark.case_id("tc-1546")
    @pytest.mark.case_id("tc-1547")
    @pytest.mark.case_id("tc-1548")
    @pytest.mark.case_id("tc-1549")
    @pytest.mark.case_id("tc-1550")
    @pytest.mark.skip("This test is under development")
    async def test_api_lead_crud(self, access_token: str):
        lead_data = Lead()

        await create_lead_api(lead_data, access_token)

        await list_lead_api(access_token)

        response_body = await get_specific_lead_api(lead_data.id, access_token)
        new_lead_data = Lead(id=lead_data.id)
        await update_lead_api(lead_data.id, new_lead_data, access_token)
        print(json.dumps(response_body, indent=3))
        await delete_lead_api(lead_data.id, access_token)
