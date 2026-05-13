import json

import pytest

from api_helper_functions.crm.deal.deal_api_methods import (
    list_deal_api,
    get_specific_deal_api,
    create_deal_api,
    update_deal_api,
    delete_deal_api,
)
from models.Deal import Deal


class TestApiDeal:
    @pytest.mark.api
    @pytest.mark.case_id("tc-1571")
    @pytest.mark.case_id("tc-1572")
    @pytest.mark.case_id("tc-1573")
    @pytest.mark.case_id("tc-1575")
    @pytest.mark.case_id("tc-1576")
    async def test_api_deal_crud(self, access_token: str):
        deal_data = Deal()

        await create_deal_api(deal_data, access_token)
        await list_deal_api(access_token)

        response_body = await get_specific_deal_api(deal_data.id, access_token)
        new_deal_data = Deal(id=deal_data.id)
        await update_deal_api(deal_data.id, new_deal_data, access_token)
        print(json.dumps(response_body, indent=3))
        await delete_deal_api(deal_data.id, access_token)
