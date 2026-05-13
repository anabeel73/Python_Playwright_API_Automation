from Config import config
from models.Instance import Instance


class InstanceApiQueries:
    def __init__(self):
        self.check_subdomain_query = (
            lambda instance_subdomain: f"""
        query{{
            checkSubdomain(
                subdomain: "{instance_subdomain}"
            ){{
                code
                status
                message
                messageKey
            }}
        }}
        """
        )
        self.list_instances_query = """
        query{
          instances{
            code
            message
            messageKey
            count
            data{
              id
              name
              subdomain
              description
              instanceAdmins
            }
          }
        }
        """
        self.specific_instance_query = (
            lambda instance_id: f"""
        query{{
            instance(
                id:"{instance_id}"
            ){{
                code
                message
                messageKey
                data{{
                    id
                    name
                    subdomain
                    description
                    instanceAdmins
                }}
            }}
        }}
        """
        )
        self.create_instances_query = (
            lambda instance_admin_email, instance_name, sub_domain, description: f"""
        mutation{{
          createInstance(
            instance:{{
              description: "{description}",
              instanceAdmins: ["{instance_admin_email}"],
              isSample:true,
              name: "{instance_name}",
              region: "in",
              subdomain: "{sub_domain}",
            }}
          ){{
            code
            message
            messageKey
            status
            data{{
              id
              name
              subdomain
              description
              instanceAdmins
            }}
          }}
        }}
        """
        )
        self.update_instance_query = (
            lambda instance_id, instance_admin_email, instance_name, description: f"""
        mutation{{
            updateInstance(
                id: "{instance_id}",
                instance:{{
                    description: "{description}",
                    instanceAdmins: ["{instance_admin_email}"],
                    name:"{instance_name}",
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
        self.delete_instances_query = (
            lambda instance_id: f"""
            mutation{{
                deleteInstance(
                id:"{instance_id}"){{
                    status
                    code
                    message
                    messageKey
                    data {{
                        id
                    }}
                }}
            }}
            """
        )

    async def get_check_subdomain_query(self, instance_data: Instance):
        return self.check_subdomain_query(instance_data.subdomain)

    async def get_list_instances_query(self):
        return self.list_instances_query

    async def get_specif_instance_query(self, instance_id: str):
        return self.specific_instance_query(instance_id)

    async def get_create_instances_query(self, instance_data: Instance):
        return self.create_instances_query(
            config.login_email,
            instance_data.name,
            instance_data.subdomain,
            instance_data.description,
        )

    async def get_update_instances_query(
        self, instance_id: str, instance_data: Instance
    ):
        return self.update_instance_query(
            instance_id,
            config.login_email,
            instance_data.name,
            instance_data.description,
        )

    async def get_delete_instances_query(self, instance_id: str):
        return self.delete_instances_query(instance_id)
