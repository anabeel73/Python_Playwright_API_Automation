from Config import config
from models.User import BaseUser


class UserApiQueries:
    def __init__(self):
        self.list_user_query = f"""
        query{{
                fetchUser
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
                            phoneNumber
                            firstName
                            lastName
                            middleName
                            email
                            roleIds
                            address
                            city
                            state
                            country
                            zipcode
                            language
                            countryLocale
                            dateFormat
                            timezone
                            timeFormat
                            isActive
                            mobileNumber
                            dateOfBirth
                            street
                            externalSourceId
                        }}
                    }}
                }}
                """

        self.specific_user_query = (
            lambda user_id: f"""
            query{{
            fetchUser(filters:{{
                    operator:"eq"
                    name:"id"
                    value:"{user_id}"}})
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
                            phoneNumber
                            firstName
                            lastName
                            middleName
                            email
                            roleIds
                            address
                            city
                            state
                            country
                            zipcode
                            language
                            countryLocale
                            dateFormat
                            timezone
                            timeFormat
                            isActive
                            mobileNumber
                            dateOfBirth
                            street
                            externalSourceId
                        }}
                    }}
                }}
                """
        )

        self.create_user_query = (
            lambda user: f"""
            mutation{{
                createUser(input:{{phoneNumber: "{user.phone_number}"
                firstName: "{user.first_name}"
                lastName: "{user. last_name}"
                middleName: "{user.middle_name}"
                email: "{user.email}"
                roleIds: "dec04262-1e74-4037-bf3f-04e5794608c4"
                address: "{user.address}"
                city: "{user.city}"
                country: "hgsjbsjbs"
                timezone : "Asia/Kolkata"
                zipcode: "{user.zipcode}"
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
                    phoneNumber
                    firstName
                    lastName
                    middleName
                    email
                    roleIds
                    address
                    city
                    state
                    country
                    zipcode
                    language
                    countryLocale
                    dateFormat
                    timezone
                    timeFormat
                    isActive
                    mobileNumber
                    dateOfBirth
                    street
                    externalSourceId
                }}
            }}
        }}
         """
        )

        self.update_user_query = (
            lambda user: f"""
             mutation{{
                updateUser(id:"{user.id}"
                input:{{
                firstName:"{user.first_name}"
                lastName:"{user. last_name}"
                email:"{user.email}"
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
                    phoneNumber
                    firstName
                    lastName
                    middleName
                    email
                    roleIds
                    address
                    city
                    state
                    country
                    zipcode
                    language
                    countryLocale
                    dateFormat
                    timezone
                    timeFormat
                    isActive
                    mobileNumber
                    dateOfBirth
                    street
                    externalSourceId
                }}
            }}
        }}
        """
        )

        self.delete_user_query = (
            lambda user_id: f"""
            mutation{{
                deleteUser(id:"{user_id}")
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
                        phoneNumber
                        firstName
                        lastName
                        middleName
                        email
                        roleIds
                        address
                        city
                        state
                        country
                        zipcode
                        language
                        countryLocale
                        dateFormat
                        timezone
                        timeFormat
                        isActive
                        mobileNumber
                        dateOfBirth
                        street
                        externalSourceId
                    }}
                }}
            }}
            """
        )

    async def get_list_user_query(self):
        return self.list_user_query

    async def get_specific_user_query(self, user_id: str):
        return self.specific_user_query(user_id)

    async def get_create_user_query(self, user_data: BaseUser):
        return self.create_user_query(user_data)

    async def get_update_user_query(self, user_id: str, user_data: BaseUser):
        return self.update_user_query(user_data)

    async def get_delete_user_query(self, user_id: str):
        return self.delete_user_query(user_id)
