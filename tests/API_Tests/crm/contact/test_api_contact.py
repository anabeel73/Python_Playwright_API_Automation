import json
import pytest
from api_helper_functions.accounts.login.get_access_token import send_graphql_request
from api_helper_functions.crm.contact.contact_api_methods import (
    list_contact_api,
    get_specific_contact_api,
    create_contact_api,
    update_contact_api,
    delete_contact_api,
)
from models.Contact import Contact


class TestApiContact:
    @pytest.mark.api
    @pytest.mark.case_id("tc-1551")
    @pytest.mark.case_id("tc-1552")
    @pytest.mark.case_id("tc-1553")
    @pytest.mark.case_id("tc-1554")
    @pytest.mark.case_id("tc-1555")
    async def test_api_contact_crud(self, access_token: str):
        contact_data = Contact()
        await create_contact_api(contact_data, access_token)
        await list_contact_api(access_token)
        await get_specific_contact_api(contact_data.id, access_token)
        new_contact_data = Contact(id=contact_data.id)
        await update_contact_api(contact_data.id, new_contact_data, access_token)
        await delete_contact_api(contact_data.id, access_token)
