from Config import config
from models.Widget import Widget


class WidgetApiQueries:
    def __init__(self):
        self.list_widget_query = f""" 
        query{{
            fetchWidget
            {{
                code
                message 
                messageKey
                status
                data
                {{ 
                    id
                    recordStatus
                    createdBy 
                    createdAt 
                    updatedBy
                    updatedAt 
                    name 
                    key 
                    widgetType 
                    moduleViewId 
                    widgetMetadata {{
               systemModuleViewId
               moduleName
            }}
                    order 
                }}
            }}
        }}   
        """

        self.specific_widget_query = (
            lambda widget_id: f"""
            query{{fetchWidget(filters:{{name:"id" operator:"eq" value: "{widget_id}"}}) 
            {{
                code
                message 
                messageKey
                status
                data
                {{ 
                    id
                    recordStatus
                    createdBy 
                    createdAt 
                    updatedBy
                    updatedAt 
                    name 
                    key 
                    widgetType 
                    moduleViewId 
                    widgetMetadata 
                    order 
                }}
            }}
        }}   
            
            """
        )

        self.create_widget_query = (
            lambda widget: f"""
            mutation{{
                createWidget(input:
                {{name:"{widget.name}"
                key:"{widget.name}"
                widgetType:"table"
                moduleViewId:"{widget.custom_view_name}"
                order:1
                }})
                {{
                    code
                    message
                    status
                    messageKey
                    data{{
                    id
                    recordStatus
                    createdBy
                    createdAt
                    updatedBy
                    updatedAt
                    name
                    key
                    widgetType
                    moduleViewId
                    widgetMetadata
                    order
                }}
            }}
        }}
        """
        )

        self.update_widget_query = (
            lambda widget: f"""
            mutation{{
                updateWidget(id:"{widget.id}"
                input:{{name:"{widget.name}"
                key:"{widget.name}"
                widgetType:"graph"
                }})
                {{
                    code
                    message
                    messageKey 
                    status
                    data
                    {{
                        id
                        recordStatus
                        createdBy
                        createdAt 
                        updatedBy
                        updatedAt
                        name 
                        key 
                        widgetType 
                        moduleViewId 
                        widgetMetadata 
                        order
                    }}
                }}
            }}
            """
        )

        self.delete_widget_query = (
            lambda widget_id: f"""
            mutation{{
                deleteWidget(id:"{widget_id}")
                {{
                    code
                    message
                    messageKey
                    status 
                    data
                    {{
                        id
                        recordStatus
                        createdBy
                        createdAt
                        updatedBy
                        updatedAt 
                        name 
                        key 
                        widgetType
                        moduleViewId
                        widgetMetadata
                        order
                    }}
                }}
            }}
            """
        )

    async def get_list_widget_query(self):
        return self.list_widget_query

    async def get_specific_widget_query(self, widget_id: str):
        return self.specific_widget_query(widget_id)

    async def get_create_widget_query(self, widget_data: Widget):
        return self.create_widget_query(widget_data)

    async def get_update_widget_query(self, widget_id: str, widget_data: Widget):
        return self.update_widget_query(widget_data)

    async def get_delete_widget_query(self, widget_id: str):
        return self.delete_widget_query(widget_id)
