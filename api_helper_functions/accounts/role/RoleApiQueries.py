from Config import config
from models.Roles import Roles


class RoleApiQueries:
    def __init__(self):
        self.create_Role_query = (
            lambda role: f"""
            mutation{{
            createRole(role:"{role}")
            {{
                code
                status
                message
                messageKey
                data
                {{
                    id
                    companyId
                    role
                }}
            }}
        }}
        """
        )

    async def get_create_role_query(self, role_data: Roles):
        return self.create_role_query(role_data)
