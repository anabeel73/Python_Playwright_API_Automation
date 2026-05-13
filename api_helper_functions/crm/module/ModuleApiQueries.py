from Config import config
from models.CustomModule import CustomModule
import json


class ModuleApiQueries:
    def __init__(self):
        self.list_module_query = f"""
         query{{
            fetchModule{{
                code
                message
                messageKey
                 data{{
                    id
                    name
                    recordStatus
                    systemDefined
                    createdBy
                    createdAt
                    updatedBy
                    updatedAt
                    label{{en}}
                    allowSearch
                    allowNavigation
                    allowRelatedRelation
                    supportedPermissions
                    reverseLookups{{displayedAs{{en}}
                    fieldName
                    moduleUniqueName
                    fieldUniqueName
                    moduleName}}
                    displayExpression
                    }}
                }}
            }}
        """

        self.specific_module_query = (
            lambda module_id: f"""
            query{{
                fetchModule(filters:[{{operator:"eq", 
                name: "id", 
                value: "{module_id}"}}])
                {{
                    code
                    message
                    messageKey
                     data{{
                        id
                        name
                        recordStatus
                        systemDefined
                        createdBy
                        createdAt
                        updatedBy
                        updatedAt
                        label{{en}}
                        allowSearch
                        allowNavigation
                        allowRelatedRelation
                		supportedPermissions
                        reverseLookups{{displayedAs{{en}}
                        fieldName
                        moduleUniqueName
                        fieldUniqueName
                        moduleName}}
                        displayExpression
                    }}
                }}
            }}
            """
        )

        self.create_module_query = (
            lambda module: f"""
            mutation{{
                createModule(
                    input:{{name:"{module.name}"
                        label:{{en:"{module.label}"}}
                        displayExpression:"${module.name}"
                    }})
                    {{code
                    message
                    messageKey
                    data{{
                        id
                        name
                        recordStatus
                        systemDefined
                        createdBy
                        createdAt
                        updatedBy
                        updatedAt
                        label{{en}}
                        allowSearch
                        allowNavigation
                        allowRelatedRelation
                        supportedPermissions
                        reverseLookups{{displayedAs{{en}}
                        fieldName
                        moduleUniqueName
                        fieldUniqueName
                        moduleName}}
                        displayExpression
                    }}
                }}
            }}
            """
        )

        self.update_module_query = (
            lambda module_id, module_name, label: f"""
             mutation{{
                updateModule(id:"{module_id}"
                input:{{
                    name:"{module_name}"
                    label:{{en:"{label}"}}}})
                    {{
                        code
                        message
                        status
                        data{{
                            id
                            name
                            recordStatus
                            systemDefined
                            createdBy
                            createdAt
                            updatedBy
                            updatedAt
                            label{{en}}
                            allowSearch
                            allowNavigation
                            allowRelatedRelation
                            supportedPermissions
                            reverseLookups{{displayedAs{{en}}
                            fieldName
                            moduleUniqueName
                            fieldUniqueName
                            moduleName}}
                            displayExpression
                    }}
                }}
            }}
            """
        )

        self.delete_module_query = (
            lambda module: f"""
            mutation{{
                deleteModule(id:"{module.id}")
                {{
                    code
                    message
                    status
                    messageKey
                    data{{
                        id
                        name
                        recordStatus
                        systemDefined
                        createdBy
                        createdAt
                        updatedBy
                        updatedAt
                        label{{en}}
                        allowSearch
                        allowNavigation
                        allowRelatedRelation
                        supportedPermissions
                        reverseLookups{{displayedAs{{en}}
                        fieldName
                        moduleUniqueName
                        fieldUniqueName
                        moduleName}}
                        displayExpression
                    }}
                }}
            }}
            """
        )

    async def get_list_module_query(self):
        return self.list_module_query

    async def get_specific_module_query(self, module_id: str):
        return self.specific_module_query(module_id)

    async def get_create_module_query(self, module_data: CustomModule):
        return self.create_module_query(module_data)

    async def get_update_module_query(self, module_id: str, module_data: CustomModule):
        return self.update_module_query(module_id, module_data.name, module_data.label)

    async def get_delete_module_query(self, module: CustomModule):
        return self.delete_module_query(module)
