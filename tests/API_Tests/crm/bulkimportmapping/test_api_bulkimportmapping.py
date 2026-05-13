import json

import pytest

from api_helper_functions.crm.bulkimportmapping.bulkimportmapping_api_methods import (
    create_bulk_import_mapping_api,
    list_bulk_import_mapping_api,
    get_specific_bulk_import_mapping_api,
    update_bulk_import_mapping_api,
    delete_bulk_import_mapping_api,
)
from models.BulkImportJob import BulkImportJob


class TestApiBulkImportMapping:
    @pytest.mark.api
    @pytest.mark.case_id("tc-1895")
    @pytest.mark.case_id("tc-1896")
    @pytest.mark.case_id("tc-1897")
    @pytest.mark.case_id("tc-1898")
    @pytest.mark.case_id("tc-1899")
    @pytest.mark.skip("This test is under development")
    async def test_api_bulk_import_mapping_crud(self, access_token: str):
        mapping_data = BulkImportJob()

        await create_bulk_import_mapping_api(mapping_data, access_token)
        await list_bulk_import_mapping_api(access_token)

        response_body = await get_specific_bulk_import_mapping_api(
            mapping_data.id, access_token
        )
        new_mapping_data = BulkImportJob(id=mapping_data.id)
        await update_bulk_import_mapping_api(
            mapping_data.id, new_mapping_data, access_token
        )
        print(json.dumps(response_body, indent=3))
        await delete_bulk_import_mapping_api(mapping_data.id, access_token)
