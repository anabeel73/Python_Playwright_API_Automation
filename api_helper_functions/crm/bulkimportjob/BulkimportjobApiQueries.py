from Config import config
from models.BulkImportJob import BulkImportJob


class BulkimportjobApiQueries:
    def __init__(self):
        self.list_bulkimportjob_query = f"""
        query FetchBulkImportJob {{
            fetchBulkImportJob {{
                code
                data {{
                    createdAt
                    createdBy
                    fileKey
                    fileName
                    id
                    mappingId
                    moduleUniqueName
                    recordStatus
                    requestId
                    updatedAt
                    updatedBy
                }}
                message
                messageKey
                status
            }}
        }}
        """

        self.specific_bulkimportjob_query = (
            lambda bulkimportjob_id: f"""
            query{{
                fetchBulkImportJob(
                    filters:{{operator:"eq" 
                    name:"id" 
                    value:"{bulkimportjob_id}"}}) 
                    {{
                        code
                        data
                        {{
                            createdAt
                            createdBy
                            fileKey
                            fileName
                            id
                            mappingId
                            moduleUniqueName
                            recordStatus
                            requestId
                            updatedAt
                            updatedBy
                        }}
                        message
                        messageKey
                        status
                    }}
                 }}
                """
        )
        self.create_bulkimportjob_query = (
            lambda bulkimportjob: f"""
            mutation {{
                createBulkImportJob(
                    input:{{
                        fileKey: "{bulkimportjob.file_key}"
                        fileName: "{bulkimportjob.file_name}"
                        moduleUniqueName: "{bulkimportjob.module_unique_name}"
                    }}){{
                        code
                        data
                        {{
                            createdAt
                            createdBy
                            fileKey
                            fileName
                            id
                            mappingId
                            moduleUniqueName
                            recordStatus
                            requestId
                            updatedAt
                            updatedBy
                        }}
                        message
                        messageKey
                        status
                    }}
                }}
            """
        )

        self.update_bulkimportjob_query = (
            lambda bulkimportjob: f"""
            mutation UpdateBulkImportJob {{
                updateBulkImportJob(id:"{bulkimportjob.id}", 
                input:{{
                    fileKey: "{bulkimportjob.file_key}"
                    fileName: "{bulkimportjob.file_name}"
                    moduleUniqueName: "{bulkimportjob.module_unique_name}"                   
                    }})
                    {{
                        code
                        data
                        {{
                            createdAt
                            createdBy
                            fileKey
                            fileName
                            id
                            moduleUniqueName
                            recordStatus
                            requestId
                            updatedAt
                            updatedBy
                        }}
                        message
                        messageKey
                        status
                    }}
                }}
            """
        )

        self.delete_bulkimportjob_query = (
            lambda bulkimportjob_id: f"""
            mutation DeleteBulkImportJob  {{
            deleteBulkImportJob(id: "{bulkimportjob_id}") {{
                code
                data{{
                    createdAt
                    createdBy
                    fileKey
                    fileName
                    id
                    mappingId
                    moduleUniqueName
                    recordStatus
                    requestId
                    updatedAt
                    updatedBy
                }}
                    message
                    messageKey
                    status
                }}
            }}           
            """
        )

    async def get_list_bulkimportjob_query(self):
        return self.list_bulkimportjob_query

    async def get_specific_bulkimportjob_query(self, bulkimportjob_id: str):
        return self.specific_bulkimportjob_query(bulkimportjob_id)

    async def get_create_bulkimportjob_query(self, bulkimportjob_data: BulkImportJob):
        return self.create_bulkimportjob_query(bulkimportjob_data)

    async def get_update_bulkimportjob_query(
        self, bulkimportjob_id: str, bulkimportjob_data: BulkImportJob
    ):
        return self.update_bulkimportjob_query(bulkimportjob_data)

    async def get_delete_bulkimportjob_query(self, bulkimportjob_id: str):
        return self.delete_bulkimportjob_query(bulkimportjob_id)
