from Config import config
from models.HomeDashboard import HomeDashboard


class DashboardApiQueries:
    def __init__(self):
        self.list_dashboard_query = f"""
        query{{
            fetchDashboard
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
                    widgets
                }}
            }}
        }}
        """

        self.specific_dashboard_query = (
            lambda dashboard_id: f"""
            query{{
            fetchDashboard(filters:{{operator:"eq name:"id" value:{dashboard_id}}})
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
                    widgets
                }}
            }}
        }}
        """
        )

        self.create_dashboard_query = (
            lambda dashboard: f"""
            mutation{{
                createDashboard(input:{{
                    name:"{dashboard.name}" 
                    widgets:"[{dashboard.widget_key}]"
                }})
                {{
                    code 
                    message 
                    messageKey 
                    status 
                    data{{
                        id 
                        recordStatus 
                        createdBy 
                        createdAt 
                        updatedBy
                        updatedAt
                        name 
                        widgets 
                    }}
                }}
            }}
            """
        )

        self.update_dashboard_query = (
            lambda dashboard: f"""
            mutation{{
                updateDashboard(id:"{dashboard.id}" 
                input:{{name:"{dashboard.name}" 
                widgets:["{dashboard.widget_name_list}"]}})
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
                    widgets 
                }}
             }}
            }} 
            """
        )

        self.delete_dashboard_query = (
            lambda dashboard_id: f"""
            mutation{{
                deleteDashboard(id:"{dashboard_id}")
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
                    widgets
                }}  
            }}
        }}
        """
        )

    async def get_list_dashboard_query(self):
        return self.list_dashboard_query

    async def get_specific_dashboard_query(self, dashboard_id: str):
        return self.specific_dashboard_query(dashboard_id)

    async def get_create_dashboard_query(self, dashboard_data: HomeDashboard):
        return self.create_dashboard_query(dashboard_data)

    async def get_update_dashboard_query(
        self, dashboard_id: str, dashboard_data: HomeDashboard
    ):
        return self.update_dashboard_query(dashboard_data)

    async def get_delete_dashboard_query(self, dashboard_id: str):
        return self.delete_dashboard_query(dashboard_id)
