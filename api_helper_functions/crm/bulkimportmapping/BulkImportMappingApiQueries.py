from models.BulkImportJob import BulkImportJob


class BulkImportMappingApiQueries:
    def __init__(self):
        self.list_bulk_import_mapping_query = f"""
        query FetchBulkImportMapping{{
            fetchBulkImportMapping{{
                code
                data{{
                    id
                    recordStatus
                    createdBy
                    createdAt
                    updatedBy
                    updatedAt
                    name
                    fileKey
                    fileName
                    head
                    headers
                    moduleUniqueName
                    triggerAutomation
                    mode
                    skipOn
                    updateOn
                }}
                    message
                    messageKey
                    status
                }}
            }}
            """

        self.specific_bulk_import_mapping_query = (
            lambda mapping_id: f"""
            query FetchBulkImportMapping{{
                fetchBulkImportMapping(
                    filters:{{operator:"eq"
                      name:"id" 
                      value:"{mapping_id}"}})
                      {{
                        code
                        data{{
                            id
                            recordStatus
                            createdBy
                            createdAt
                            updatedBy
                            updatedAt
                            name
                            fileKey
                            fileName
                            head
                            headers
                            moduleUniqueName
                            triggerAutomation
                            mode
                            skipOn
                            updateOn
                        }}
                        message
                        messageKey
                        status
                    }}
                }}
                """
        )
        self.create_bulk_import_mapping_query = (
            lambda mapping: f"""
            mutation CreateBulkImportMapping{{
                createBulkImportMapping(input:{{
                    fileKey: "{mapping.file_key}",
                    fileName: "{mapping.file_name}",
                    mode: "create",
                    moduleUniqueName: "{mapping.module_unique_name}",
                    name: "{mapping.name}",
                    skipOn: "name",
                    triggerAutomation: true,
                }}){{
                    code
                    data{{
                        id
                        recordStatus
                        createdBy
                        createdAt
                        updatedBy
                        updatedAt
                        name
                        fileKey
                        fileName
                        head
                        headers
                        moduleUniqueName
                        triggerAutomation
                        mode
                        skipOn
                        updateOn
                    }}
                        message
                        messageKey
                        status
                    }}
                }}
                """
        )
        self.update_bulk_import_mapping_query = (
            lambda bulk_import_mapping: f"""
            mutation UpdateBulkImportMapping{{
                updateBulkImportMapping(id: "{bulk_import_mapping.id}", 
                input:{{name: "{bulk_import_mapping.description}"}}) 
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
                        fileKey
                        fileName
                        head
                        headers
                        moduleUniqueName
                        triggerAutomation
                        mode
                        skipOn
                        updateOn
                    }}
                    errors
                }}
            }}
            """
        )

        self.delete_bulk_import_mapping_query = (
            lambda mapping_id: f"""
            mutation DeleteBulkImportMapping{{
                deleteBulkImportMapping(id: "{mapping_id}")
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
                        fileKey
                        fileName
                        head
                        headers
                        moduleUniqueName
                        triggerAutomation
                        mode
                        skipOn
                        updateOn
                        }}
                        errors
                    }}
                }}
            """
        )

    async def get_list_bulk_import_mapping_query(self):
        return self.list_bulk_import_mapping_query

    async def get_specific_bulk_import_mapping_query(self, mapping_id: str):
        return self.specific_bulk_import_mapping_query(mapping_id)

    async def get_create_bulk_import_mapping_query(self, mapping_data: BulkImportJob):
        return self.create_bulk_import_mapping_query(mapping_data)

    async def get_update_bulk_import_mapping_query(
        self, mapping_id: str, mapping_data: BulkImportJob
    ):
        return self.update_bulk_import_mapping_query(mapping_data)

    async def get_delete_bulk_import_mapping_query(self, mapping_id: str):
        return self.delete_bulk_import_mapping_query(mapping_id)
