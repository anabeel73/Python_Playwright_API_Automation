from Config import config
from models.Contact import Contact


class ContactApiQueries:
    def __init__(self):
        self.list_contact_query = f"""
        query{{
            fetchContact{{
                code
                message
                status
                messageKey
                data{{
                    id
                    recordStatus
                    title
                    firstName
                    name
                    email
                    phoneNumber
                    jobTitle
                    skype
                    twitter
                    dob
                    organizationId
                    secondaryEmail
                    reportingToId
                    ownerId
                    industryId
                    parentContactId
                    leadSource
                    relationshipTypeId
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
                    createdBy
                    createdAt
                    updatedBy
                    updatedAt
                    layoutId
                    recordImage
                }}
            }}
        }}
        """
        self.specific_contact_query = (
            lambda contact_id: f"""
        query{{
            fetchContact(
                filters:[{{name: "id", operator: "eq", value: "{contact_id}"}}]
            ){{
                code
                message
                status
                messageKey
                data{{
                    id
                    recordStatus
                    title
                    firstName
                    name
                    email
                    phoneNumber
                    jobTitle
                    skype
                    twitter
                    dob
                    organizationId
                    secondaryEmail
                    reportingToId
                    ownerId
                    industryId
                    parentContactId
                    leadSource
                    relationshipTypeId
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
                    createdBy
                    createdAt
                    updatedBy
                    updatedAt
                    layoutId
                    recordImage
                }}
            }}
        }}
        """
        )
        self.create_contact_query = (
            lambda contact: f"""
                mutation{{
                    createContact(
                        input:{{
                        name: "{contact.last_name}"
                        ownerId: "68795f13-f388-4126-98e1-eb2635de469e"
                        title: "{contact.title}"
                        firstName: "{contact.first_name}"
                        email: "{contact.email}"
                        phoneNumber: "{contact.phone_number}"
                        jobTitle: "{contact.job_title}"
                        skype: "{contact.skype}"
                        twitter: "{contact.twitter}"
                        dob: "{contact.dob_for_api}"
                        organizationId: "3482ac56-ec53-4b49-9ed9-dfb4169e4e23"
                        secondaryEmail: "{contact.secondary_email}"
                        reportingToId: "9aba5512-4696-4858-9c01-ff01bc8d7862"
                        industryId: "55cbc233-d0b8-4821-bcdb-a3663ffe0e7c"
                        parentContactId:"9aba5512-4696-4858-9c01-ff01bc8d7862"
                        leadSource: "{contact.lead_source}"
                        relationshipTypeId: "f17e3a39-4c69-4781-8d83-967330eaea18"
                        billingAddress: "{contact.billing_address}"
                        billingCity: "{contact.billing_city}"
                        billingState: "{contact.billing_state}"
                        billingCountry: "{contact.billing_country}"
                        billingZipcode: "{contact.billing_zipcode}"
                        shippingAddress: "{contact.shipping_address}"
                        shippingCity: "{contact.shipping_city}"
                        shippingState: "{contact.shipping_state}"
                        shippingCountry: "{contact.shipping_country}"
                        shippingZipcode: "{contact.shipping_zipcode}"
                        description: "{contact.description}"
                    }}){{
                        code
                        message
                        messageKey
                        status
                        data{{
                            id
                            recordStatus
                            title
                            firstName
                            name
                            email
                            phoneNumber
                            jobTitle
                            skype
                            twitter
                            dob
                            organizationId
                            secondaryEmail
                            reportingToId
                            ownerId
                            industryId
                            parentContactId
                            leadSource
                            relationshipTypeId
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
                            createdBy
                            createdAt
                            updatedBy
                            updatedAt
                            layoutId
                            recordImage
                        }}
                    }}
                }}
                """
        )

        self.update_contact_query = (
            lambda contact: f"""
            mutation{{
            updateContact(
                id:"{contact.id}"
                input:{{
                    description: "{contact.description}"                  
                    name:"{contact.last_name}"
                    dob: "{contact.dob_for_api}"
                    jobTitle:"{contact.job_title}"
                    leadSource:"{contact.lead_source}"
                    phoneNumber:"{contact.phone_number}"
                    title:"{contact.title}"
                    email:"{contact.email}"
                    billingAddress:"{contact.billing_address}"
                    shippingAddress:"{contact.shipping_address}"
                }}
            ){{
                code
                message
                messageKey
                status
                data{{
                    id
                    recordStatus
                    title
                    firstName
                    name
                    email
                    phoneNumber
                    jobTitle
                    skype
                    twitter
                    dob
                    organizationId
                    secondaryEmail
                    reportingToId
                    ownerId
                    industryId
                    parentContactId
                    leadSource
                    relationshipTypeId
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
                    createdBy
                    createdAt
                    updatedBy
                    updatedAt
                    layoutId
                    recordImage
                }}
            }}
                }}
        """
        )
        self.delete_contact_query = (
            lambda contact_id: f"""
             mutation{{
               deleteContact(
                id: "{contact_id}")
              {{                           
                status
                code
                message
                messageKey
                data{{
                       id
                      recordStatus
                      title
                      firstName
                      name
                      email
                      phoneNumber
                      jobTitle
                      skype
                      twitter
                      dob
                      organizationId
                      secondaryEmail
                      reportingToId
                      ownerId
                      industryId
                      parentContactId
                      leadSource
                      relationshipTypeId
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
                  createdBy
                  createdAt
                  updatedBy
                  updatedAt
                  layoutId
                  recordImage
                }}
              }}
             }}
        """
        )

    async def get_list_contact_query(self):
        return self.list_contact_query

    async def get_specific_contact_query(self, contact_id: str):
        return self.specific_contact_query(contact_id)

    async def get_create_contact_query(self, contact_data: Contact):
        return self.create_contact_query(contact_data)

    async def get_update_contact_query(self, contact_data: Contact):
        return self.update_contact_query(contact_data)

    async def get_delete_contact_query(self, contact_id: str):
        return self.delete_contact_query(contact_id)
