import json

import pytest

from api_helper_functions.crm.field.field_api_methods import (
    create_int_field_api,
    create_date_field_api,
    create_general_field_api,
    update_int_field_api,
    update_date_api,
    update_general_field_api,
)
from models.CustomField import CustomField


class TestApiField:
    @pytest.mark.api
    @pytest.mark.case_id("tc-1589")
    @pytest.mark.case_id("tc-1590")
    @pytest.mark.case_id("tc-1591")
    @pytest.mark.case_id("tc-1592")
    @pytest.mark.case_id("tc-1593")
    @pytest.mark.case_id("tc-1594")
    @pytest.mark.skip("This test is under development")
    async def test_api_field_crud(self, access_token: str):
        field_data = CustomField()

        field_id = await create_int_field_api(field_data, access_token)
        new_field_data = CustomField(id=field_id)

        await update_int_field_api(field_id, new_field_data, access_token)
        date_id = await create_date_field_api(field_data, access_token)
        new_date_field_data = CustomField(id=date_id)
        await update_date_api(date_id, new_date_field_data, access_token)
        gen_id = await create_general_field_api(field_data, access_token)
        new_gen_field_data = CustomField(id=gen_id)
        await update_general_field_api(gen_id, new_gen_field_data, access_token)
