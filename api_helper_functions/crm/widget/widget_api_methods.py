import json
import humps
from Config import config
from models.Widget import Widget
from api_helper_functions.base.BaseApiFunctions import get_api_response
from api_helper_functions.crm.widget.WidgetApiQueries import WidgetApiQueries

crm_url = config.crm_url


async def list_widget_api(access_token: str):
    list_widget_query = await WidgetApiQueries().get_list_widget_query()
    response_body = await get_api_response(crm_url, list_widget_query, access_token)
    print(json.dumps(response_body, indent=3))

    assert response_body["data"]["fetchWidget"]["code"] == 200
    widget_list = response_body["data"]["fetchWidget"]["data"]
    return widget_list


async def get_specific_widget_api(widget_id: str, access_token: str):
    specif_widget_query = await WidgetApiQueries().get_specific_widget_query(widget_id)
    response_body = await get_api_response(crm_url, specif_widget_query, access_token)
    # print(json.dumps(response_body, indent=3))

    assert response_body["data"]["fetchWidget"]["code"] == 200
    widget_response_data = response_body["data"]["fetchWidget"]["data"][0]
    return widget_response_data


async def create_widget_api(widget_data: Widget, access_token: str):
    # Creating widget
    create_widget_query = await WidgetApiQueries().get_create_widget_query(widget_data)
    # print(create_widget_query)

    response_body = await get_api_response(crm_url, create_widget_query, access_token)
    # print(json.dumps(response_body, indent=3))

    assert response_body["data"]["createWidget"]["code"] == 200
    widget_id = response_body["data"]["createWidget"]["data"]["id"]

    # Asserting created widget data
    await assert_widget_api(widget_id, widget_data)

    # Returning widget ID
    widget_data.id = widget_id
    return widget_id


async def delete_widget_api(widget_id: str, access_token: str):
    # Deleting the widget
    delete_widget_query = await WidgetApiQueries().get_delete_widget_query(widget_id)
    response_body = await get_api_response(crm_url, delete_widget_query, access_token)

    assert response_body["data"]["deleteWidget"]["code"] == 200
    d_widget_id = response_body["data"]["deleteWidget"]["data"]["id"]
    widget_list = await list_widget_api()

    assert widget_id == d_widget_id
    for widget in widget_list:
        assert widget_id != widget["id"]


async def update_widget_api(widget_id: str, widget_data: Widget, access_token: str):
    # Updating the widget
    update_widget_query = await WidgetApiQueries().get_update_widget_query(
        widget_id, widget_data
    )
    response_body = await get_api_response(crm_url, update_widget_query, access_token)

    assert response_body["data"]["updateWidget"]["code"] == 200
    await assert_widget_api(widget_id, widget_data)


async def assert_widget_api(widget_id: str, widget_data: Widget):
    widget_response_data = await get_specific_widget_api(widget_id)
    widget_response_data = humps.decamelize(widget_response_data)
    assert widget_response_data == widget_data
