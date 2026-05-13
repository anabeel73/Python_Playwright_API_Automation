from Config import config
from models.CustomView import CustomView


class ModuleviewApiQueries:
    def __init__(self):
        self.list_moduleview_query = f"""
        query{{
            fetchModuleView{{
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
                    moduleFields
                    moduleUniqueName
                    filters
                    expression
                    orderBy
                    recordsPerPage
                    config
                    isShared
                }}
            }}
        }}
        """

        self.specific_moduleview_query = (
            lambda moduleview_id: f"""
            query{{
                fetchModuleView(filters:
                {{operator:"in" 
                name:"id" 
                value:"{moduleview_id},{moduleview_id}"}})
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
                            moduleFields
                            moduleUniqueName
                            filters
                            expression
                            orderBy
                            recordsPerPage
                            config
                            isShared
                        }}
                    }}
                }}
                """
        )

        self.customview_moduleview_query = (
            lambda moduleview: f"""
            query{{
                fetchModuleView
                (filters:[{{
                    operator:"eq" 
                    name:"moduleUniqueName"
                    value:["{moduleview.module_unique_name}"]}}
                    {{operator:"eq" 
                    name:"createdBy" 
                    value:"68795f13-f388-4126-98e1-eb2635de469e"}}]
                    orderBy:{{name:"moduleUniqueName" 
                    order:[ASC]}}
                    recordsPerPage:50)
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
                            moduleFields
                            moduleUniqueName
                            filters
                            expression
                            orderBy
                            recordsPerPage
                            config
                            isShared
                        }}
                    }}
                }}
                """
        )

    async def get_list_moduleview_query(self):
        return self.list_moduleview_query

    async def get_specific_moduleview_query(self, moduleview_id: str):
        return self.specific_moduleview_query(moduleview_id)

    async def get_customview_moduleview_query(self, moduleview_data: CustomView):
        return self.customview_moduleview_query(moduleview_data)

    # async def get_create_moduleview_query(self, moduleview_data: CustomView):
    #     return self.create_moduleview_query(moduleview_data)

    # async def get_update_moduleview_query(self, moduleview_id: str, moduleview_data: CustomView):
    #     return self.update_moduleview_query(moduleview_data)

    # async def get_delete_moduleview_query(self, moduleview_id: str):
    #     return self.delete_moduleview_query(moduleview_id)
