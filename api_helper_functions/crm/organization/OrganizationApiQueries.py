from Config import config
from models.Organization import Organization


class OrganizationApiQueries:
    def __init__(self):
        self.list_organization_query = f"""
        query{{
            fetchOrganization{{
                code
                message
                status
                messageKey
                data{{
                    id
                    ownerId
                    recordStatus
                    name
                    phoneNumber
                    email
                    website
                    parentOrganizationId
                    industryId
                    currency
                    registrationNumber
                    billingAddress
                    billingCity
                    billingState
                    billingAddress
                    billingCountry
                    billingZipcode
                    shippingAddress
                    shippingCity
                    shippingState
                    shippingCountry
                    shippingZipcode
                    description
                }}
            }}
        }}
        """

        self.specific_organization_query = (
            lambda organization_id: f"""
            query{{
                fetchOrganization(filters:{{
                    operator:"eq", 
                    name:"id", 
                    value:"{organization_id}"}})
                    {{
                        code
                        message
                        status
                        messageKey
                        data{{
                            id
                            ownerId
                            recordStatus
                            name
                            phoneNumber
                            email
                            website
                            parentOrganizationId
                            industryId
                            currency
                            registrationNumber
                            billingAddress
                            billingCity
                            billingState
                            billingAddress
                            billingCountry
                            billingZipcode
                            shippingAddress
                            shippingCity
                            shippingState
                            shippingCountry
                            shippingZipcode
                            description
                        }}
                    }}
            }}
            """
        )

        self.create_organization_query = (
            lambda organization: f"""
            mutation{{
                createOrganization(input:{{
                    name:"{organization.organization_name}"
                    ownerId:"7258c169-27eb-4b62-b5d9-9af889e3e5d6"
                    phoneNumber:"{organization.phone_number}"
                    email:"{organization.email}"
                    website:"{organization.website}"
                    currency:"d00b126c-8fcb-4be9-be00-4bf5b121f80e"
                    billingCity:"{organization.billing_city}"
                    billingState:"{organization.billing_state}"
                    billingAddress:"{organization.billing_address}"
                    billingCountry:"{organization.billing_country}"
                    billingZipcode:"{organization.billing_zipcode}"
                    shippingCity:"{organization.shipping_city}"
                    shippingState:"{organization.shipping_state}"
                    shippingCountry:"{organization.shipping_country}"
                    shippingAddress:"{organization.shipping_address}"
                    shippingZipcode:"{organization.shipping_zipcode}"
                }}){{
                    code
                    message
                    messageKey
                    status
                    data{{
                        id
                        name
                        ownerId
                        phoneNumber
                        email
                        website
                        billingCity
                        billingState
                        billingAddress
                        billingCountry
                        billingZipcode
                        shippingCity
                        shippingState
                        shippingCountry
                        shippingAddress
                        shippingZipcode
                    }}
                }}
            }}
            """
        )

        self.update_organization_query = (
            lambda organization: f"""
            mutation{{updateOrganization(
                id:"{organization.id}"
                input:{{
                    name:"{organization.organization_name}"
                    phoneNumber:"{organization.phone_number}"
                    email:"{organization.email}"      
    	            description:"{organization.description}"
    	            website:"{organization.website}"
    	            billingAddress:"{organization.billing_address}"
    	            billingCity:"{organization.billing_city}"
    	            billingCountry:"{organization.billing_country}"
    	            billingState:"{organization.billing_state}"
    	            billingZipcode:"{organization.billing_zipcode}"
    	            shippingAddress:"{organization.shipping_address}"
    	            shippingCountry:"{organization.shipping_country}"
    	            shippingCity:"{organization.shipping_city}"
    	            shippingState:"{organization.shipping_state}"
    	            shippingZipcode:"{organization.shipping_zipcode}"}})
                    {{
                        code
                        message
                        messageKey
                        status
                        data{{
                            recordStatus
                            name
                            id
                            phoneNumber
                            email
                            description
                            website
                        }}
                    }}
            }}
            """
        )

        self.delete_organization_query = (
            lambda organization_id: f"""
            mutation{{deleteOrganization(
                id:"{organization_id}"){{
                    code
                    message
                    messageKey
                    status
                    data{{
                        id
                        recordStatus
                        ownerId
                        name
                        email
                        website
                        phoneNumber
                        employees
                        currency
                        createdBy
                        createdAt
                        updatedBy
                        updatedAt
                    }}
                }}
  
            }}
            """
        )

    async def get_list_organization_query(self):
        return self.list_organization_query

    async def get_specific_organization_query(self, organization_id: str):
        return self.specific_organization_query(organization_id)

    async def get_create_organization_query(self, organization_data: Organization):
        return self.create_organization_query(organization_data)

    async def get_update_organization_query(
        self, organization_id: str, organization_data: Organization
    ):
        return self.update_organization_query(organization_data)

    async def get_delete_organization_query(self, organization_id: str):
        return self.delete_organization_query(organization_id)
