import pytest

from models.Instance import Instance
from api_helper_functions.accounts.instance.instance_api_methods import (
    create_instance_api,
    delete_instance_api,
    update_instance_api,
)


class TestApiInstance:
    @pytest.mark.api
    @pytest.mark.case_id("tc-1556")
    @pytest.mark.case_id("tc-1557")
    @pytest.mark.case_id("tc-1558")
    @pytest.mark.case_id("tc-1559")
    @pytest.mark.case_id("tc-1560")
    @pytest.mark.case_id("tc-1561")
    async def test_api_instance_crud(self, access_token: str):
        instance_data = Instance()
        instance_id = await create_instance_api(instance_data, access_token)
        new_instance_data = Instance(subdomain=instance_data.subdomain)
        await update_instance_api(instance_id, new_instance_data, access_token)
        await delete_instance_api(instance_id, access_token)
