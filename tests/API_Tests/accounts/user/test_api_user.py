import pytest

from models.User import BaseUser
from api_helper_functions.accounts.user.user_api_methods import (
    list_user_api,
    get_specific_user_api,
    create_user_api,
    delete_user_api,
    update_user_api,
)


class TestApiUser:
    @pytest.mark.api
    @pytest.mark.case_id("tc-1556")
    @pytest.mark.case_id("tc-1557")
    @pytest.mark.case_id("tc-1558")
    @pytest.mark.case_id("tc-1559")
    @pytest.mark.case_id("tc-1560")
    @pytest.mark.case_id("tc-1561")
    @pytest.mark.skip("This test is under development")
    async def test_api_user_crud(self, access_token: str):
        user_data = BaseUser()
        get_user_id = await create_user_api(user_data, access_token)
        await list_user_api(access_token)
        response_body = await get_specific_user_api(get_user_id, access_token)
        print(response_body)
        user_id = await create_user_api(user_data, access_token)
        new_user_data = BaseUser(user_id=user_data.id)
        await update_user_api(user_id, new_user_data, access_token)
        await delete_user_api(user_id, access_token)
