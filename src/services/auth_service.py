"""
Serviço de autenticação.
Gerencia usuários, hash de senhas e validação de credenciais.
"""

from src.models.user import User
from src.utils.jwt_handler import (
    create_access_token,
    create_refresh_token,
    verify_token,
    get_email_from_token
)
import hashlib
import os
from typing import Optional


class AuthService:
    """Serviço principal de autenticação."""
    
    def __init__(self):
        self._users = {}
        self._reset_tokens = {}
    
    def _hash_password(self, password: str) -> str:
        """Transforma a senha em hash SHA-256 com salt."""
        salt = os.urandom(32).hex()
        hashed = hashlib.sha256((password + salt).encode()).hexdigest()
        return f"{salt}${hashed}"
    
    def _verify_password(self, plain_password: str, hashed_password: str) -> bool:
        """Verifica se a senha corresponde ao hash."""
        try:
            salt, stored_hash = hashed_password.split("$", 1)
            new_hash = hashlib.sha256((plain_password + salt).encode()).hexdigest()
            return new_hash == stored_hash
        except (ValueError, AttributeError):
            return False
    
    def register(self, email: str, name: str, password: str) -> Optional[User]:
        """Registra um novo usuário."""
        if email in self._users:
            return None
        
        if len(password) < 6:
            return None
        
        hashed = self._hash_password(password)
        user = User(email, name, hashed)
        self._users[email] = user
        return user
    
    def login(self, email: str, password: str) -> Optional[dict]:
        """Autentica usuário e retorna tokens."""
        user = self._users.get(email)
        if not user:
            return None
        
        if not self._verify_password(password, user.hashed_password):
            return None
        
        access_token = create_access_token(data={"sub": user.email})
        refresh_token = create_refresh_token(data={"sub": user.email})
        
        return {
            "access_token": access_token,
            "refresh_token": refresh_token,
            "token_type": "bearer",
            "user": user.to_dict()
        }
    
    def refresh_access_token(self, refresh_token: str) -> Optional[str]:
        """Gera um novo access token a partir do refresh token."""
        payload = verify_token(refresh_token)
        if not payload or payload.get("type") != "refresh":
            return None
        
        email = payload.get("sub")
        user = self._users.get(email)
        if not user:
            return None
        
        return create_access_token(data={"sub": user.email})
    
    def get_user_by_token(self, token: str) -> Optional[User]:
        """Obtém o usuário a partir do token."""
        email = get_email_from_token(token)
        if email:
            return self._users.get(email)
        return None
    
    def get_user(self, email: str) -> Optional[User]:
        """Busca usuário por email."""
        return self._users.get(email)
    
    def request_password_reset(self, email: str) -> Optional[str]:
        """Solicita recuperação de senha."""
        user = self._users.get(email)
        if not user:
            return None
        
        reset_token = create_access_token(data={"sub": email, "purpose": "reset"})
        self._reset_tokens[email] = reset_token
        return reset_token
    
    def reset_password(self, email: str, token: str, new_password: str) -> bool:
        """Reseta a senha com token válido."""
        if len(new_password) < 6:
            return False
        
        user = self._users.get(email)
        if not user:
            return False
        
        saved_token = self._reset_tokens.get(email)
        if saved_token != token:
            return False
        
        payload = verify_token(token)
        if not payload or payload.get("purpose") != "reset":
            return False
        
        user.hashed_password = self._hash_password(new_password)
        del self._reset_tokens[email]
        return True
    
    def list_users(self) -> list:
        """Lista todos os usuários cadastrados."""
        return [user.to_dict() for user in self._users.values()]