class UserManagementService:

    def create_user(self, name, email):
        if not name or not email:
            raise ValueError("Name and email are required")

        return {
            "name": name,
            "email": email
        }