import json

import pytest

from api_helper_functions.crm.bulkimportjob.bulkimportjob_api_methods import (
    list_bulkimportjob_api,
    get_specific_bulkimportjob_api,
    create_bulkimportjob_api,
    update_bulkimportjob_api,
    delete_bulkimportjob_api,
)
from models.BulkImportJob import BulkImportJob


class TestApiBulkImportJob:
    @pytest.mark.api
    @pytest.mark.case_id("tc-1889")
    @pytest.mark.case_id("tc-1890")
    @pytest.mark.case_id("tc-1891")
    @pytest.mark.case_id("tc-1892")
    @pytest.mark.case_id("tc-1893")
    @pytest.mark.skip("This test is under development")
    async def test_api_bulk_import_job_crud(self, access_token: str):
        bulk_import_job_data = BulkImportJob()

        await create_bulkimportjob_api(bulk_import_job_data, access_token)
        await list_bulkimportjob_api(access_token)

        response_body = await get_specific_bulkimportjob_api(
            bulk_import_job_data.id, access_token
        )

        new_bulk_import_job_data = BulkImportJob(id=bulk_import_job_data.id)
        await update_bulkimportjob_api(
            bulk_import_job_data.id, new_bulk_import_job_data, access_token
        )
        print(json.dumps(response_body, indent=3))
        await delete_bulkimportjob_api(bulk_import_job_data.id, access_token)
