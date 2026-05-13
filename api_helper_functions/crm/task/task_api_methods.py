import json
from Config import config
from models.Task import Task
from api_helper_functions.base.BaseApiFunctions import get_api_response
from api_helper_functions.crm.task.TaskApiQueries import (
    TaskApiQueries,
)

crm_url = config.crm_url


async def list_task_api(access_token: str):
    list_task_query = await TaskApiQueries().get_list_task_query()
    response_body = await get_api_response(crm_url, list_task_query, access_token)
    print(json.dumps(response_body, indent=3))

    assert response_body["data"]["fetchTask"]["code"] == 200
    task_list = response_body["data"]["fetchTask"]["data"]
    return task_list


async def get_specific_task_api(task_id: str, access_token: str):
    specif_task_query = await TaskApiQueries().get_specific_task_query(task_id)
    response_body = await get_api_response(crm_url, specif_task_query, access_token)
    print(json.dumps(response_body, indent=3))

    assert response_body["data"]["fetchTask"]["code"] == 200
    task_response_data = response_body["data"]["fetchTask"]["data"][0]
    return task_response_data


async def create_task_api(task_data: Task, access_token: str):
    # Creating task
    create_task_query = await TaskApiQueries().get_create_task_query(task_data)
    print(create_task_query)

    response_body = await get_api_response(crm_url, create_task_query, access_token)
    print(json.dumps(response_body, indent=3))

    assert response_body["data"]["createTask"]["code"] == 200
    task_id = response_body["data"]["createTask"]["data"]["id"]

    # Asserting created task data
    await assert_task_api(task_id, task_data)

    # Returning task ID
    task_data.id = task_id
    return task_id


async def update_task_api(task_id: str, task_data: Task, access_token: str):
    # Updating the task
    update_task_query = await TaskApiQueries().get_update_task_query(task_id, task_data)
    print(update_task_query)
    response_body = await get_api_response(crm_url, update_task_query, access_token)

    assert response_body["data"]["updateTask"]["code"] == 200

    # Asserting updated task data
    await assert_task_api(task_id, task_data)


async def delete_task_api(task_id: str, access_token: str):
    # Deleting the task
    delete_task_query = await TaskApiQueries().get_delete_task_query(task_id)
    response_body = await get_api_response(crm_url, delete_task_query, access_token)

    assert response_body["data"]["deleteTask"]["code"] == 200
    d_task_id = response_body["data"]["deleteTask"]["data"]["id"]
    task_list = await list_task_api()

    assert task_id == d_task_id
    for task in task_list:
        assert task_id != task["id"]


async def assert_task_api(task_id: str, task_data: Task):
    task_response_data = await get_specific_task_api(task_id)
    assert task_response_data["id"] == task_id
    assert task_response_data["name"] == task_data.name
    assert task_response_data["description"] == task_data.description
    assert task_response_data["reminder"] == task_data.reminder
    assert task_response_data["dueDate"] == task_data.app_due_date
