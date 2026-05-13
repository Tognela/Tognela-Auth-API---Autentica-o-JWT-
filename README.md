\# 🔐 Tognela Auth API

API de autenticação e autorização com JWT desenvolvida como parte do ecossistema Tognela.

\## 📋 Funcionalidades

\- ✅ Registro de usuários com senha criptografada (SHA-256 + salt)

\- ✅ Login com retorno de token JWT (access + refresh)

\- ✅ Rotas protegidas (acesso apenas com token válido)

\- ✅ Refresh token (renovar access token sem fazer login)

\- ✅ Recuperação de senha com token

\- ✅ Documentação Swagger interativa

\## 🏗️ Estrutura do Projeto

tognela-auth/

├── api.py

├── requirements.txt

├── README.md

├── .gitignore

└── src/

&#x20;   ├── models/

&#x20;   │   └── user.py

&#x20;   ├── services/

&#x20;   │   └── auth\_service.py

&#x20;   └── utils/

&#x20;       ├── api\_routes.py

&#x20;       └── jwt\_handler.py

\## 🔄 Fluxo de Autenticação

1\. POST /registro → Cria conta com senha hash

2\. POST /login → Recebe access\_token + refresh\_token

3\. GET /perfil → Usa access\_token (Bearer)

4\. POST /refresh → Renova access\_token expirado

5\. POST /recuperar-senha → Solicita token de reset

6\. POST /resetar-senha → Redefine senha com token

\## 🚀 Como Executar

git clone https://github.com/Tognela/Tognela-Auth-API---Autentica-o-JWT-.git

cd Tognela-Auth-API---Autentica-o-JWT-

pip install fastapi uvicorn pyjwt python-jose python-multipart

python api.py

Acesse: http://localhost:8000/docs

\## 📚 Endpoints da API

| Método | Rota | Protegida | Descrição |

|--------|------|-----------|-----------|

| POST | /registro | Não | Criar nova conta |

| POST | /login | Não | Autenticar e receber tokens |

| GET | /perfil | Sim | Dados do usuário logado |

| POST | /refresh | Não | Renovar access token |

| POST | /recuperar-senha | Não | Solicitar recuperação |

| POST | /resetar-senha | Não | Redefinir senha |

| GET | /usuarios | Não | Listar todos os usuários |

\## 🔒 Segurança

\- Senhas armazenadas com hash SHA-256 + salt (32 bytes aleatórios)

\- Tokens JWT assinados com algoritmo HS256

\- Access token expira em 30 minutos

\- Refresh token expira em 7 dias

\- Rotas protegidas exigem header Authorization: Bearer

\## 🛠️ Tecnologias

\- Python 3

\- FastAPI

\- JWT (JSON Web Tokens)

\- SHA-256 (hash de senhas)

\- Uvicorn

\- Pydantic

\## 💡 Aprendizados

\- Autenticação stateless com JWT

\- Hash de senhas com salt

\- Proteção de rotas com dependências FastAPI

\- Refresh token pattern

\- Separação de responsabilidades (Models, Services, Utils)

\- Documentação automática com Swagger

\## 🔜 Próximos Passos

\- Banco de dados real (PostgreSQL)

\- OAuth2 com Google/GitHub

\- Verificação de email

\- Rate limiting

\- Logs de auditoria

\## 👤 Autor

Gustavo Tognela

\- GitHub: Tognela (https://github.com/Tognela)

\- Email: gustavo.tognella@gmail.com

\---

Parte do ecossistema Tognela de projetos:

\- 🏦 Bank Tognela (https://github.com/Tognela/bank-system-python)

\- 🛒 Tognela Store (https://github.com/Tognela/tognela-store)

\- 🔐 Tognela Auth (este projeto)

