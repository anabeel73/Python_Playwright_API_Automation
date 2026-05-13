from Config import config
from models.Deal import Deal


class DealApiQueries:
    def __init__(self):
        self.list_deal_query = f"""
        query{{
            fetchDeal{{
                code
                message
                status
                messageKey
                data{{
                        id
                        ownerId
                        name
                       recordStatus
                        phoneNumber
                        dealSource
                        expectedRevenue
                        description
                        email
                        currency
                        amount
                        dealSource
                        }}
                    }}
                }}
                """

        self.specific_deal_query = (
            lambda deal_id: f"""
            query{{
            fetchDeal(filters:[{{operator :"eq",name :"id",value: "{deal_id}"}}]){{
                code
                message
                status
                messageKey
                data{{
                        id
                        ownerId
                        name
                        recordStatus
                        phoneNumber
                        dealSource
                        expectedRevenue
                        description
                        email
                        currency
                        amount
                        dealSource
                        }}
                    }}
                }}
                """
        )

        self.create_deal_query = (
            lambda deal: f"""
            mutation{{
            createDeal(
                input:{{
                    name:"{deal.deal_name}"
                    ownerId:"7258c169-27eb-4b62-b5d9-9af889e3e5d6"
                    phoneNumber:"{deal.phone_number}"
                    email:"{deal.email}"
                    dealSource:"{deal.deal_source}"
                    currency:"d00b126c-8fcb-4be9-be00-4bf5b121f80e"
                    amount:{deal.amount}
                    dealPipelineId:"3c3e5fff-3ed2-4165-94a0-1938d9fbcf64"
                    dealStageId:"95d6122e-bb25-48bd-9fa8-0513509d376a"
                    description:"{deal.description}"  
                }})
                {{
                    code
                    message
                    status
                    messageKey
                    data{{
                        id
                        recordStatus
                        ownerId
                        phoneNumber
                        name
                        email
                        dealSource
                        currency
                        amount
                        dealPipelineId
                        dealStageId
                        description
                    }}
                }}
            }}
            """
        )

        self.update_deal_query = (
            lambda deal: f"""
            mutation{{
                updateDeal(id:"{deal.id}"
                input:{{
                    name:"{deal.deal_name}"
                    phoneNumber:"{deal.phone_number}"
                    email:"{deal.email}"
                    description:"{deal.description}"
                }}){{
                    code
                    message
                    messageKey
                    status
                    data{{
                        id
                        recordStatus
                        name
                        phoneNumber
                        email
                        description
                    }}
                }}
            }}
            """
        )

        self.delete_deal_query = (
            lambda deal_id: f"""
            mutation{{
                deleteDeal(id:"{deal_id}")
                {{
                    code
                    message
                    status
                    messageKey
                    data{{
                        id
                        recordStatus
                        ownerId
                    }}
                }}
            }}"""
        )

    async def get_list_deal_query(self):
        return self.list_deal_query

    async def get_specific_deal_query(self, deal_id: str):
        return self.specific_deal_query(deal_id)

    async def get_create_deal_query(self, deal_data: Deal):
        return self.create_deal_query(deal_data)

    async def get_update_deal_query(self, deal_id: str, deal_data: Deal):
        return self.update_deal_query(deal_data)

    async def get_delete_deal_query(self, deal_id: str):
        return self.delete_deal_query(deal_id)
