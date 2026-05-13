from Config import config
from models.CallLog import CallLog


class CalllogApiQueries:
    def __init__(self):
        self.list_calllog_query = f"""
            query {{
                fetchCallLog {{
                    code
                    message
                    status
                    messageKey
                    data {{
                        id
                        recordStatus
                        createdBy
                        createdAt
                        updatedBy
                        updatedAt
                        name
                        ownerId
                        statusId
                        relatedTo {{
                            moduleName
                            recordId
                        }}
                        closedBy
                        closedAt
                        layoutId
                        startedAt
                        endedAt
                        callPurpose
                        callAgenda
                        callResult
                        outgoingCallStatus
                        callType
                        description
                    }}
                }}
            }}
        """

        self.specific_calllog_query = (
            lambda calllog_id: f"""
            query {{
                fetchCallLog(
                    filters: {{
                        operator: "eq", 
                        name: "id", 
                        value: "{calllog_id}"
                    }}
                ) {{
                    code
                    message
                    status
                    messageKey
                    data {{
                        id
                        recordStatus
                        createdBy
                        createdAt
                        updatedBy
                        updatedAt
                        name
                        ownerId
                        statusId
                        relatedTo {{
                            moduleName
                            recordId
                        }}
                        closedBy
                        closedAt
                        layoutId
                        startedAt
                        endedAt
                        callPurpose
                        callAgenda
                        callResult
                        outgoingCallStatus
                        callType
                        description  
                    }}
                }}
            }}
            """
        )

        self.customview_calllog_query = (
            lambda calllog: f"""
            query {{
                fetchCallLog(
                    filters: [
                        {{
                            operator: "eq" 
                            name: "statusId" 
                            value: "4ba1754c-de7d-4f05-94e7-bf6a61ca91ef" 
                            logicalOperator: "OR"
                        }},
                        {{
                            operator: "eq" 
                            name: "name" 
                            value: "{calllog.name}"
                        }}
                    ]
                    orderBy: [
                        {{
                            name: "statusId" 
                            order: ASC
                        }}
                    ]
                    customViewId: "5229520c-377a-4d45-aab3-467efa7ce7fc"
                    pageNumber: 1
                    recordsPerPage: 50
                ){{
                    code
                    message
                    status
                    messageKey
                    data {{
                        id
                        recordStatus
                        createdBy
                        createdAt
                        updatedBy
                        updatedAt
                        name
                        ownerId
                        statusId
                        relatedTo {{
                            moduleName
                            recordId
                        }}
                        closedBy
                        closedAt
                        layoutId
                        startedAt
                        endedAt
                        callPurpose
                        callAgenda
                        callResult
                        outgoingCallStatus
                        callType
                        description 
                    }}
                }}
            }}
            """
        )

        self.create_calllog_query = (
            lambda calllog: f"""
            mutation {{
                createCallLog(input: {{
                    name: "{calllog.name}",
                    ownerId: "68795f13-f388-4126-98e1-eb2635de469e",
                    startedAt: "2023-02-27T07:30:25.000059+00:00",
                    statusId: "4ba1754c-de7d-4f05-94e7-bf6a61ca91ef",
                    endedAt: "2023-02-27T07:40:25.000060+00:00",
                    callPurpose: "671566cb-6b8f-4896-af2d-b19d2480784c",
                    callAgenda: "{calllog.agenda}",
                    relatedTo: {{
                        moduleName: "lead",
                        recordId: "2a4ec7cd-415d-4019-a78f-2125819137ec"
                    }},
                    callResult: "2a2e2141-2d54-452f-8cd5-dee9023596ea",
                    outgoingCallStatus: "76540bdd-b671-4f8e-83b4-9f647d39695d",
                    callType: "ba45bff9-eeb0-4e6f-95d9-a168bb8d9ec6",
                    description: {{
                        type: "doc",
                        content: [
                            {{
                                type: "paragraph",
                                content: [
                                    {{
                                        text: "{calllog.description}",
                                        type: "text"
                                    }}
                                ]
                            }}
                        ]
                    }}
                }}) {{
                    code
                    message
                    messageKey
                    status
                    data {{
                        id
                        recordStatus
                        createdBy
                        createdAt
                        updatedBy
                        updatedAt
                        name
                        ownerId
                        statusId
                        relatedTo {{
                            moduleName
                            recordId
                        }}
                        closedBy
                        closedAt
                        layoutId
                        startedAt
                        endedAt
                        callType
                        callPurpose
                        callAgenda
                        callResult
                        outgoingCallStatus
                        description
                    }}
                }}
            }}
            """
        )

        self.update_calllog_query = (
            lambda calllog_id, calllog: f"""
            mutation {{
               updateCallLog(
                    id: "{calllog_id}",
                    input: {{
                        name: "{calllog.name}",
                        relatedTo: {{
                            moduleName: "callLog",
                            recordId: "2456f39c-0ba6-4ac2-82ab-256d5b4f8a6d"
                        }},
                        description: {{
                            type: "doc",
                            content: [
                                {{
                                    type: "paragraph",
                                    content: [
                                        {{
                                            type: "text",
                                            text: "{calllog.description}"
                                        }}
                                    ]
                                }}
                            ]
                        }}
                    }}
                ){{
                    code
                    message
                    messageKey
                    status
                    data {{
                        id
                        recordStatus
                        createdBy
                        createdAt
                        updatedBy
                        name
                        ownerId
                        statusId
                        relatedTo {{
                            moduleName
                            recordId
                        }}
                        closedBy
                        closedAt
                        layoutId
                        startedAt
                        endedAt
                        callType
                        callPurpose
                        callAgenda
                        callResult
                        outgoingCallStatus
                        description
                    }}
                }}
            }}
            """
        )

        self.delete_calllog_query = (
            lambda calllog_id: f"""
            mutation{{
                deleteCallLog(id:"{calllog_id}")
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
                        name
                        ownerId
                        statusId
                        relatedTo{{
                            moduleName
      		                recordId
                        }} 
                        closedBy
                        closedAt
                        layoutId
                        startedAt
                        endedAt
                        callType
                        callPurpose
                        callAgenda
                        callResult
                        outgoingCallStatus
                        callType
                        description{{
                            type
                        content{{
                            type
                            content{{
                                type
                            }}
                        }}
                    }}                  
                }}
            }}
            }}
            """
        )

    async def get_list_calllog_query(self):
        return self.list_calllog_query

    async def get_specific_calllog_query(self, calllog_id: str):
        return self.specific_calllog_query(calllog_id)

    async def get_customview_calllog_query(self, calllog_data: CallLog):
        return self.customview_calllog_query(calllog_data)

    async def get_create_calllog_query(self, calllog_data: CallLog):
        return self.create_calllog_query(calllog_data)

    async def get_update_calllog_query(self, calllog_id: str, calllog_data: CallLog):
        return self.update_calllog_query(calllog_id, calllog_data)

    async def get_delete_calllog_query(self, calllog_id: str):
        return self.delete_calllog_query(calllog_id)
