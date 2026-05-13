from Config import config
from models.Meeting import Meeting


class MeetingApiQueries:
    def __init__(self):
        self.list_meeting_query = f"""
        query{{
            fetchMeeting{{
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
                    ownerId
                    relatedTo
                    assigneeId
                    statusId
                    layoutId
                    startedAt
                    endedAt
                    attendeesId
                    meetingTypeId
                    priorityId
                    reminder
                    description    
                }}
            }}
        }}
        """

        self.specific_meeting_query = (
            lambda meeting_id: f"""
            query{{
                fetchMeeting(filters:{{
                    operator:"eq" 
                    name:"id" 
                    value:"{meeting_id}"}}){{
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
                            ownerId
                            relatedTo
                            assigneeId
                            statusId
                            layoutId
                            startedAt
                            endedAt
                            attendeesId
                            meetingTypeId
                            priorityId
                            reminder
                            description
                        }}
                    }}
                }}
                """
        )

        self.create_meeting_query = (
            lambda meeting: f"""
            mutation{{
                createMeeting(
                    input:{{
                        name:"{meeting.name}"
                        ownerId:"7258c169-27eb-4b62-b5d9-9af889e3e5d6"
                        assigneeId:"c1034596-4728-477d-bfac-e02c1ff2b479"
                        statusId:"4ba1754c-de7d-4f05-94e7-bf6a61ca91ef"
                        startedAt:"2023-02-23T18:30:00+00:00"
                        endedAt:"2023-02-24T18:30:00+00:00"
                        attendeesId:["c1034596-4728-477d-bfac-e02c1ff2b479"]
                        meetingTypeId:"b2eea65e-0d4c-43b6-ba5a-3a5f0c7828e9"
                        priorityId:"4d179267-8413-4e07-8c8c-7d11456cf9fc"
                        reminder:"{meeting.reminder}"}})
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
                                ownerId                                
                                assigneeId
                                statusId
                                layoutId
                                startedAt
                                endedAt
                                attendeesId
                                meetingTypeId
                                priorityId
                                reminder
                            }}
                        }}
                    }}
                    """
        )

        self.update_meeting_query = (
            lambda meeting: f"""
            mutation{{
                updateMeeting(id:"{meeting.id}"
                input:{{
                    name:"{meeting.name}"}})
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
                            ownerId
                            relatedTo
                            assigneeId
                            statusId
                            layoutId
                            startedAt
                            endedAt
                            attendeesId
                            meetingTypeId
                            priorityId
                            reminder
                            description
                        }}
                    }}
                }}
                """
        )

        self.delete_meeting_query = (
            lambda meeting_id: f"""
            mutation{{
                deleteMeeting(id:"{meeting_id}"){{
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
                        ownerId
                        relatedTo
                        assigneeId
                        statusId
                        layoutId
                        startedAt
                        endedAt
                        attendeesId
                        meetingTypeId
                        priorityId
                        reminder
                        description
                    }}
                }}
            }}
            """
        )

    async def get_list_meeting_query(self):
        return self.list_meeting_query

    async def get_specific_meeting_query(self, meeting_id: str):
        return self.specific_meeting_query(meeting_id)

    async def get_create_meeting_query(self, meeting_data: Meeting):
        return self.create_meeting_query(meeting_data)

    async def get_update_meeting_query(self, meeting_id: str, meeting_data: Meeting):
        return self.update_meeting_query(meeting_data)

    async def get_delete_meeting_query(self, meeting_id: str):
        return self.delete_meeting_query(meeting_id)
