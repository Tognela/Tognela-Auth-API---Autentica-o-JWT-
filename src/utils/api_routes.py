"""
Rotas da API de autenticação Tognela Auth.
"""

from fastapi import APIRouter, HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel
from src.services.auth_service import AuthService
from src.utils.jwt_handler import verify_token

router = APIRouter()
auth = AuthService()
security = HTTPBearer()


# Modelos de requisição
class RegisterRequest(BaseModel):
    name: str
    email: str
    password: str

class LoginRequest(BaseModel):
    email: str
    password: str

class RefreshRequest(BaseModel):
    refresh_token: str

class ResetRequest(BaseModel):
    email: str

class ResetPasswordRequest(BaseModel):
    email: str
    token: str
    new_password: str


# Dependência: protege rotas
def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)):
    """Valida o token e retorna o usuário."""
    token = credentials.credentials
    user = auth.get_user_by_token(token)
    if not user:
        raise HTTPException(status_code=401, detail="Token invalido ou expirado")
    return user


@router.get("/")
def root():
    return {
        "app": "Tognela Auth API",
        "version": "1.0",
        "docs": "/docs",
        "endpoints": [
            "POST /registro",
            "POST /login",
            "GET /perfil (protegido)",
            "POST /refresh",
            "POST /recuperar-senha",
            "POST /resetar-senha"
        ]
    }


@router.post("/registro")
def registrar(data: RegisterRequest):
    """Cria uma nova conta de usuário."""
    if not data.name or len(data.name) < 2:
        raise HTTPException(status_code=400, detail="Nome deve ter pelo menos 2 caracteres")
    
    if "@" not in data.email:
        raise HTTPException(status_code=400, detail="Email invalido")
    
    if len(data.password) < 6:
        raise HTTPException(status_code=400, detail="Senha deve ter pelo menos 6 caracteres")
    
    user = auth.register(data.email, data.name, data.password)
    
    if user is None:
        raise HTTPException(status_code=400, detail="Email ja cadastrado")
    
    return {
        "status": "success",
        "message": f"Usuario {data.name} registrado com sucesso",
        "user": user.to_dict()
    }


@router.post("/login")
def login(data: LoginRequest):
    """Autentica usuário e retorna tokens JWT."""
    result = auth.login(data.email, data.password)
    
    if result is None:
        raise HTTPException(status_code=401, detail="Email ou senha incorretos")
    
    return {
        "status": "success",
        "message": "Login realizado com sucesso",
        **result
    }


@router.get("/perfil")
def perfil(user: dict = Depends(get_current_user)):
    """Retorna os dados do usuário autenticado (rota protegida)."""
    return {
        "status": "success",
        "user": user.to_dict()
    }


@router.post("/refresh")
def refresh_token(data: RefreshRequest):
    """Gera um novo access token usando o refresh token."""
    new_token = auth.refresh_access_token(data.refresh_token)
    
    if new_token is None:
        raise HTTPException(status_code=401, detail="Refresh token invalido ou expirado")
    
    return {
        "status": "success",
        "access_token": new_token,
        "token_type": "bearer"
    }


@router.post("/recuperar-senha")
def solicitar_recuperacao(data: ResetRequest):
    """Solicita token de recuperação de senha."""
    token = auth.request_password_reset(data.email)
    
    if token is None:
        raise HTTPException(status_code=404, detail="Email nao encontrado")
    
    return {
        "status": "success",
        "message": "Token de recuperacao gerado",
        "reset_token": token,
        "instrucao": "Use este token no endpoint /resetar-senha"
    }


@router.post("/resetar-senha")
def resetar_senha(data: ResetPasswordRequest):
    """Reseta a senha usando token de recuperação."""
    success = auth.reset_password(data.email, data.token, data.new_password)
    
    if not success:
        raise HTTPException(status_code=400, detail="Token invalido ou senha muito curta")
    
    return {
        "status": "success",
        "message": "Senha alterada com sucesso"
    }


@router.get("/usuarios")
def listar_usuarios():
    """Lista todos os usuários cadastrados."""
    users = auth.list_users()
    return {
        "status": "success",
        "count": len(users),
        "users": users
    }