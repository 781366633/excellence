class AuthenticationService:

    def login(self, email, password):
        if not email or not password:
            raise ValueError("Email and password are required")

        return {
            "authenticated": True,
            "email": email
        }