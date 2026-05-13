import json
import humps
from Config import config
from models.HomeDashboard import HomeDashboard
from api_helper_functions.base.BaseApiFunctions import get_api_response
from api_helper_functions.crm.dashboard.DashboardApiQueries import DashboardApiQueries

crm_url = config.crm_url


async def list_dashboard_api(access_token: str):
    list_dashboard_query = await DashboardApiQueries().get_list_dashboard_query()
    response_body = await get_api_response(crm_url, list_dashboard_query, access_token)
    # print(json.dumps(response_body, indent=3))

    assert response_body["data"]["fetchDashboard"]["code"] == 200
    dashboard_list = response_body["data"]["fetchDashboard"]["data"]
    return dashboard_list


async def get_specific_dashboard_api(dashboard_id: str, access_token: str):
    specif_dashboard_query = await DashboardApiQueries().get_specific_dashboard_query(
        dashboard_id
    )
    response_body = await get_api_response(
        crm_url, specif_dashboard_query, access_token
    )
    # print(json.dumps(response_body, indent=3))

    assert response_body["data"]["fetchDashboard"]["code"] == 200
    dashboard_response_data = response_body["data"]["fetchDashboard"]["data"][0]
    return dashboard_response_data


async def create_dashboard_api(dashboard_data: HomeDashboard, access_token: str):
    # Creating dashboard
    create_dashboard_query = await DashboardApiQueries().get_create_dashboard_query(
        dashboard_data
    )
    print(create_dashboard_query)

    response_body = await get_api_response(
        crm_url, create_dashboard_query, access_token
    )
    print(json.dumps(response_body, indent=3))

    assert response_body["data"]["createDashboard"]["code"] == 200
    dashboard_id = response_body["data"]["createDashboard"]["data"]["id"]

    # Asserting created dashboard data
    await assert_dashboard_api(dashboard_id, dashboard_data)

    # Returning dashboard ID
    dashboard_data.id = dashboard_id
    return dashboard_id


async def delete_dashboard_api(dashboard_id: str, access_token: str):
    # Deleting the dashboard
    delete_dashboard_query = await DashboardApiQueries().get_delete_dashboard_query(
        dashboard_id
    )
    response_body = await get_api_response(
        crm_url, delete_dashboard_query, access_token
    )

    assert response_body["data"]["deleteDashboard"]["code"] == 200
    d_dashboard_id = response_body["data"]["deleteDashboard"]["data"]["id"]
    dashboard_list = await list_dashboard_api()

    assert dashboard_id == d_dashboard_id
    for dashboard in dashboard_list:
        assert dashboard_id != dashboard["id"]


async def update_dashboard_api(
    dashboard_id: str, dashboard_data: HomeDashboard, access_token: str
):
    # Updating the dashboard
    update_dashboard_query = await DashboardApiQueries().get_update_dashboard_query(
        dashboard_id, dashboard_data
    )
    response_body = await get_api_response(
        crm_url, update_dashboard_query, access_token
    )

    assert response_body["data"]["updateDashboard"]["code"] == 200
    await assert_dashboard_api(dashboard_id, dashboard_data)


async def assert_dashboard_api(
    dashboard_id: str, dashboard_data: HomeDashboard, access_token: str
):
    dashboard_response_data = await get_specific_dashboard_api(
        dashboard_id, access_token
    )
    dashboard_response_data = humps.decamelize(dashboard_response_data)
    assert dashboard_response_data == dashboard_data
