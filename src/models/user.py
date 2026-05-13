class User:
    """Modelo de usuário do sistema de autenticação."""
    
    def __init__(self, email: str, name: str, hashed_password: str):
        self.email = email
        self.name = name
        self.hashed_password = hashed_password
        self.is_active = True
    
    def to_dict(self) -> dict:
        return {
            "email": self.email,
            "name": self.name,
            "is_active": self.is_active
        }
    
    def __str__(self) -> str:
        return f"User({self.email}, {self.name})"