import json

import pytest

from api_helper_functions.crm.organization.organization_api_methods import (
    list_organization_api,
    get_specific_organization_api,
    create_organization_api,
    update_organization_api,
    delete_organization_api,
)
from models.Organization import Organization


class TestApiOrganization:
    @pytest.mark.api
    @pytest.mark.case_id("tc-1580")
    @pytest.mark.case_id("tc-1581")
    @pytest.mark.case_id("tc-1582")
    @pytest.mark.case_id("tc-1583")
    @pytest.mark.case_id("tc-1584")
    async def test_api_organization_crud(self, access_token: str):
        organization_data = Organization()
        await create_organization_api(organization_data, access_token)
        await list_organization_api(access_token)
        await get_specific_organization_api(organization_data.id, access_token)
        new_organization_data = Organization(id=organization_data.id)
        await update_organization_api(
            organization_data.id, new_organization_data, access_token
        )
        await delete_organization_api(organization_data.id, access_token)
