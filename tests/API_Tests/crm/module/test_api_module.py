import json

import pytest

from api_helper_functions.crm.module.module_api_methods import (
    list_module_api,
    get_specific_module_api,
    create_module_api,
    update_module_api,
    delete_module_api,
)
from models.CustomModule import CustomModule


class TestApiModule:
    @pytest.mark.api
    @pytest.mark.case_id("tc-1541")
    @pytest.mark.case_id("tc-1542")
    @pytest.mark.case_id("tc-1543")
    @pytest.mark.case_id("tc-1544")
    @pytest.mark.case_id("tc-1545")
    @pytest.mark.skip("This test is under development")
    async def test_api_module_crud(self, access_token: str):
        module_data = CustomModule()

        response_body = await create_module_api(module_data, access_token)

        response_body1 = await list_module_api(access_token)

        response_body = await get_specific_module_api(module_data.id, access_token)
        new_module_data = CustomModule(id=module_data.id)
        await update_module_api(module_data.id, new_module_data, access_token)
        print(json.dumps(response_body1, indent=3))
        print(json.dumps(response_body, indent=3))
        await delete_module_api(module_data.id, access_token)
