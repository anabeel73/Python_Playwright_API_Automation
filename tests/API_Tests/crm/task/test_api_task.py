import json

import pytest

from api_helper_functions.crm.task.task_api_methods import (
    list_task_api,
    get_specific_task_api,
    create_task_api,
    update_task_api,
    delete_task_api,
)
from models.Task import Task


class TestApiTask:
    # @pytest.mark.api
    @pytest.mark.case_id("tc-1602")
    @pytest.mark.case_id("tc-1603")
    @pytest.mark.case_id("tc-1604")
    @pytest.mark.case_id("tc-1605")
    @pytest.mark.case_id("tc-1606")
    @pytest.mark.skip("This test is under development")
    async def test_api_task_crud(self, access_token: str):
        task_data = Task()

        await create_task_api(task_data, access_token)
        await list_task_api(access_token)

        response_body = await get_specific_task_api(task_data.id, access_token)
        new_task_data = Task(id=task_data.id)
        await update_task_api(task_data.id, new_task_data, access_token)
        print(json.dumps(response_body, indent=3))
        await delete_task_api(task_data.id, access_token)
