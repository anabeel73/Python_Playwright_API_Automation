from Config import config
from models.Task import Task


class TaskApiQueries:
    def __init__(self):
        self.list_task_query = f"""
        query{{
            fetchTask{{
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
                    closedBy
                    closedAt
                    layoutId
                    dueDate
                    reminder
                    priorityId
                    taskTypeId
                    description
                    repeat
                }}
            }}
        }}
        """

        self.specific_task_query = (
            lambda task_id: f"""
            query{{fetchTask(
                filters:{{operator:"eq" name:"id" value:"{task_id}"}}){{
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
                        closedBy
                        closedAt
                        layoutId
                        dueDate
                        reminder
                        priorityId
                        taskTypeId
                        description
                        repeat
                    }}
                }}
            }}
            """
        )

        self.create_task_query = (
            lambda task: f"""
            mutation{{
                createTask(input:{{
                    name:"{task.name}"
                    ownerId:"7258c169-27eb-4b62-b5d9-9af889e3e5d6"
                    statusId:"0fbf5883-621a-4c2b-bbb2-b12adaf6fde1"}}){{
                        code
                        message
                        messageKey
                        status
                        data{{
                            id
                            ownerId
                            recordStatus
                            createdBy
                            createdAt
                            updatedBy
                            updatedAt
                            name
                            relatedTo
                            assigneeId
                            statusId
                            closedBy
                            closedAt
                            layoutId
                            dueDate
                            reminder
                            priorityId
                            taskTypeId
                            description
                            repeat
                        }}
                    }}
                }}
                """
        )

        self.update_task_query = (
            lambda task: f"""
            mutation{{
                updateTask(id: "{task.id}"
                input:{{
                    name:"nehu"
                    dueDate:"{task.due_date}"
                    description:"i m getting updated"}}){{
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
                            statusId
                            assigneeId
                            closedBy
                            closedAt
                            layoutId
                            dueDate
                            reminder
                            priorityId
                            taskTypeId
                            description
                            repeat
                        }}
                    }}
                }}
                """
        )

        self.delete_task_query = (
            lambda task_id: f"""
            mutation{{
                deleteTask(id:"{task_id}"){{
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
                        statusId
                        assigneeId
                        closedBy
                        closedAt
                        layoutId
                        dueDate
                        reminder
                        priorityId
                        taskTypeId
                        description
                        repeat 
                        customKatie
                        customNicole
                        customAngela
                        customMaureen
                        customBrittney
                    }}
                }}
            }}
            """
        )

    async def get_list_task_query(self):
        return self.list_task_query

    async def get_specific_task_query(self, task_id: str):
        return self.specific_task_query(task_id)

    async def get_create_task_query(self, task_data: Task):
        return self.create_task_query(task_data)

    async def get_update_task_query(self, task_id: str, task_data: Task):
        return self.update_task_query(task_data)

    async def get_delete_task_query(self, task_id: str):
        return self.delete_task_query(task_id)
