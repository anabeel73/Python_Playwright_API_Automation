from Config import config
from models.Lead import Lead


class LeadApiQueries:
    def __init__(self):
        self.list_lead_query = f"""
        query{{
            fetchLead{{
                code
                message
                messageKey
                status
                data{{
                        id
                        name
                        ownerId
                        phoneNumber
                        billingAddress
                        billingCity
                        billingState
                        billingCountry
                        billingZipcode 
                        shippingAddress
                        shippingCity
                        shippingState
                        shippingCountry
                        shippingZipcode
                        description
                        website
                        email
                        company
                        expectedRevenue
                        convertedOn
                        convertedBy
                    }}
    
                }}
            }}
            """
        self.specific_lead_query = (
            lambda lead_id: f"""
            query{{
            fetchLead(filters:[{{name: "id", operator: "eq", value: "{lead_id}"}}]){{
                code
                message
                messageKey
                status
                data{{
                        id
                        name
                        ownerId
                        phoneNumber
                        billingAddress
                        billingCity
                        billingState
                        billingCountry
                        billingZipcode 
                        shippingAddress
                        shippingCity
                        shippingState
                        shippingCountry
                        shippingZipcode
                        description
                        website
                        email
                        company
                        expectedRevenue
                        convertedOn
                        convertedBy
                    }}
    
                }}
            }}
            """
        )
        self.create_lead_query = (
            lambda lead: f"""
            mutation{{
            createLead(
                input:{{
                    name:"{lead.last_name}" 
                    ownerId:"7258c169-27eb-4b62-b5d9-9af889e3e5d6"
                    phoneNumber:"{lead.phone_number}"
                    billingAddress:"{lead.billing_address}"
                    billingCountry:"{lead.billing_country}"
                    billingState:"{lead.billing_state}"
                    billingCity:"{lead.billing_city}"
                    billingZipcode:"{lead.billing_zipcode}"
                    shippingAddress:"{lead.shipping_address}"
                    shippingCountry:"{lead.shipping_country}"
                    shippingState:"{lead.shipping_state}"
                    shippingCity:"{lead.shipping_city}"
                    shippingZipcode:"{lead.shipping_zipcode}"
                    description:"{lead.description}"
                    website:"{lead.website}"
                    email:"{lead.email}"
                    company:"{lead.company}"
                }})
                {{
                    code
                    message
                    messageKey
                    data{{
                        name
                        ownerId
                        phoneNumber
                        id
                        billingAddress
                        billingCountry
                        billingState
                        billingCity
                        billingZipcode
                        shippingAddress
                        shippingCountry
                        shippingState
                        shippingCity
                        shippingZipcode
                        description
                        website
                        email
                        company                      
                    }}
                }}
            }}
            """
        )

        self.update_lead_query = (
            lambda lead: f"""
            mutation{{
            updateLead(
                id: "{lead.id}",
                input:{{
                    description: "{lead.description}",
                    name:"{lead.generic}",
                }}
                ){{
                    code
                    message
                    messageKey
                    status
                }}
            }}
            """
        )

        self.delete_lead_query = (
            lambda lead_id: f"""
            mutation{{
            deleteLead(
                id:"{lead_id}")
                {{
                    code
                    message
                    status
                    messageKey
                }}
            }}         
            """
        )

    async def get_list_lead_query(self):
        return self.list_lead_query

    async def get_specific_lead_query(self, lead_id: str):
        return self.specific_lead_query(lead_id)

    async def get_create_lead_query(self, lead_data: Lead):
        return self.create_lead_query(lead_data)

    async def get_update_lead_query(self, lead_id: str, lead_data: Lead):
        return self.update_lead_query(lead_data)

    async def get_delete_lead_query(self, lead_id: str):
        return self.delete_lead_query(lead_id)
