from Config import config
from models.CustomField import CustomField


class FieldApiQueries:
    def __init__(self):
        self.create_int_field_query = (
            lambda int_field: f"""
            mutation{{
            CreateNumberFieldInput(
                input:{{
                    moduleUniqueName:"{int_field.module}"
                    moduleName:"{int_field.module}"
  	                label:{{en:"{int_field.label_name}"}}
                    name:"{int_field.displayed_name}"
                    dataType:{int_field.data_type_list[0]}
                    validations:{{
                        minVal:2
                        maxVal:100        
                    }}
                    visible:true
                    mandatory:true
                    readOnly:false
                    allowQuickCreate:true
                    order:4
                }})
                {{
                    code
                    message
                    messageKey
                    data{{
                        id
                        recordStatus
                        name
                        dataType
                        moduleName
                        moduleUniqueName
                        label{{en}}
                        uniqueName
                        validations{{
                            minVal
                            maxVal
                        }}
                        visible
                        mandatory
                        readOnly
                        allowQuickCreate
                        order  
                    }}
                }}
            }}
            """
        )

        self.create_date_field_query = (
            lambda date_field: f"""
            mutation{{
                CreateDateField(
                    input:{{
                        moduleUniqueName:"{date_field.module}"                        
                        moduleName:"{date_field.module}"
  	                    label:{{en:"{date_field.label_name}"}}
                        name:"{date_field.displayed_name}"
                        dataType:{date_field.data_type_list[2]}
                        visible:"true"
                        validations:{{minVal:"5",maxVal:"50"}}
                        mandatory:"true"
                        readOnly:"false"
                        allowQuickCreate:"true"
                        order:3
                    }})
                    {{
                        code
                        message
                        status
                        messageKey
                        data{{
                            id
                            recordStatus
                          moduleUniqueName
                          moduleName
                            label{{en}}
                            name
                          uniqueName
                          dataType
                          validations{{minVal
                          maxVal}}
                          visible
                          mandatory
                          readOnly
                          allowQuickCreate
                          order
                        }}
                        
                    }}
                }}
                """
        )

        self.create_general_field_query = (
            lambda gen_field: f"""
            mutation{{
                CreateGeneralField(input:{{
                    moduleUniqueName:"{gen_field.module}"
                    moduleName:"{gen_field.module}"
                    label:{{en:"{gen_field.label_name}"}}
                    name:"{gen_field.displayed_name}"
                    dataType:{gen_field.data_type}
                    visible:"true"
                    validations:{{minVal:5,maxVal:50}}
                    mandatory:"true"
                    readOnly:"false"
                    allowQuickCreate:"true"}}){{
                    code
                    message
                    messageKey
                    status
                    data{{
                        id
                        recordStatus
                        moduleUniqueName
                        moduleName
                        label{{en}}
                        name
                        uniqueName
                        dataType 
                        validations{{
                        minVal
                        maxVal
                      }}
                        visible
                        mandatory
                      	readOnly
                        allowQuickCreate
                        order
                        }}
                    }}
                }}
                """
        )

        self.update_int_query = (
            lambda int_field: f"""
            mutation{{
                UpdateNumberFieldInput(id:"{int_field.id}"
                input:{{
                    label:{{en:"{int_field.label_name}"}}
                    validations:{{minVal:0,maxVal:100}}
                    visible:"true"
                    mandatory:"true"
                    readOnly:"false"
                    allowQuickCreate:"true"
                    order:"5"}})
                    {{
                        code
                        message
                        messageKey
                        data
                        {{id
                        recordStatus
                        moduleUniqueName
                        moduleName
                        name
                        uniqueName
                        label{{en}}
                        validations{{
                            minVal
                            maxVal
                        }}
                        visible
                        mandatory
                        readOnly
                        dataType
                        allowQuickCreate
                        order
                    }}
                }}
            }}
            """
        )

        self.update_date_query = (
            lambda date_field: f"""
            mutation{{
                UpdateDateField(id:"{date_field.id}"
                input:{{
                    label:{{en:"{date_field.label_name}"}}
                    name:"ddate"
                    validations:{{minVal:"0",maxVal:"80"}}
                    visible:true
                    mandatory:true
                    readOnly:true
                    allowQuickCreate:true
                    order:"1"}})
                    {{
                    code
                    message
                    status
                    messageKey
                    data{{
                        id
                        recordStatus
                        moduleName
                        label{{
                            en
                        }}
                        name
                        dataType
                        validations{{
                            minVal
                            maxVal
                        }}
                        visible
                        mandatory
                        readOnly
                        allowQuickCreate
                        order 
                    }}
                }}
            }}
                """
        )

        self.update_gen_query = (
            lambda gen_field: f"""
            mutation{{
                UpdateGeneralField(id:"{gen_field.id}"
                input:{{
                    label:{{en:"{gen_field.label_name}"}}
                    dataType:singleline
                    validations:{{minVal:0 maxVal:60}}
                    visible:true
                    mandatory:true
                    readOnly:true
                    allowQuickCreate:true
                    order:"1"
                }})
                {{
                    code
                    message
                    messageKey
                    status
                    data{{
                        id
                        recordStatus
                        moduleName
                        moduleUniqueName
                        label{{en}}
                        name
                        uniqueName
                        dataType
                        validations{{minVal maxVal}}
                        visible
                        mandatory
                        readOnly
                        allowQuickCreate
                        order      
                    }}
                }}
            }}
            """
        )

        self.delete_int_field_query = (
            lambda int_field_id: f"""
            mutation{{
                DeleteNumberField(id:"{int_field_id}")
                {{
                    code
                    message
                    messageKey
                    data{{
                        id
                        recordStatus
                        moduleUniqueName
                        moduleName
                        name
                        uniqueName
                        label{{
                            en
                        }}
                        validations{{
                            minVal
                            maxVal
                        }}
                        visible
                        mandatory
                        readOnly
                        dataType
                        allowQuickCreate
                        order
                    }}
                }}
            }}
            """
        )

        self.delete_date_field_query = (
            lambda date_field_id: f"""
            mutation{{
                DeleteDateField(id:""{date_field_id})
                {{
                    code
                    message
                    messageKey
                    data
                    {{
                        id
                        recordStatus
                        moduleUniqueName
                        moduleName
                        name
                        uniqueName
                        label{{
                            en
                        }}
                        validations{{
                            minVal
                            maxVal
                        }}
                        visible
                        mandatory
                        readOnly
                        dataType
                        allowQuickCreate
                        order
                    }}
                }}
            }}
            """
        )

        self.delete_gen_field_query = (
            lambda gen_field_id: f"""
            mutation{{
                DeleteGeneralField(id:"{gen_field_id}")
                {{
                    code
                    message
                    messageKey
                    data
                    {{
                        id
                        recordStatus
                        moduleUniqueName
                        moduleName
                        name
                        uniqueName
                        label{{
                            en
                        }}
                        validations{{
                            minVal
                            maxVal
                        }}
                        visible
                        mandatory
                        readOnly
                        dataType
                        allowQuickCreate
                        order
                    }}
                }}
            }}
            """
        )

    async def get_create_int_field_query(self, int_field_data: CustomField):
        return self.create_int_field_query(int_field_data)

    async def get_create_date_field_query(self, date_field_data: CustomField):
        return self.create_date_field_query(date_field_data)

    async def get_create_general_field_query(self, gen_field_data: CustomField):
        return self.create_general_field_query(gen_field_data)

    async def get_update_int_field_query(
        self, int_field_id: str, int_field_data: CustomField
    ):
        return self.update_int_query(int_field_data)

    async def get_update_date_field_query(
        self, date_field_id: str, date_field_data: CustomField
    ):
        return self.update_date_query(date_field_data)

    async def get_update_general_field_query(
        self, gen_field_id: str, gen_field_data: CustomField
    ):
        return self.update_gen_query(gen_field_data)
