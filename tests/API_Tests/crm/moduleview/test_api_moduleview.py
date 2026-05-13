import pytest

from api_helper_functions.crm.moduleview.moduleview_api_methods import (
    list_moduleview_api,
    get_specific_moduleview_api,
)
from models.CustomModule import CustomModule
from models.CustomView import CustomView


class TestApiModuleview:
    @pytest.mark.api
    # @pytest.mark.case_id("tc-1541")
    # @pytest.mark.case_id("tc-1542")
    # @pytest.mark.case_id("tc-1543")
    # @pytest.mark.case_id("tc-1544")
    # @pytest.mark.case_id("tc-1545")
    @pytest.mark.skip("This test is under development")
    async def test_api_moduleview_crud(self, access_token):
        moduleview_data = CustomModule()

        # response_body = await create_moduleview_api(moduleview_data)

        response_body1 = await list_moduleview_api(access_token)

        response_body = await get_specific_moduleview_api(
            moduleview_data.id, access_token
        )
        new_moduleview_data = CustomView(id=moduleview_data.id)
        # await update_moduleview_api(moduleview_data.id, new_moduleview_data)
        # print(json.dumps(response_body1, indent=3))
        # print(json.dumps(response_body, indent=3))
        # await delete_moduleview_api(moduleview_data)
