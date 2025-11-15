# Django API

Neste tutorial, exploramos três métodos de autenticação para o Django REST Framework: Autenticação de Sessão, Autenticação JWT e Autenticação OAuth2.

## Principais Conclusões

### Autenticação de Sessão

- Utiliza os mecanismos de sessão e cookies integrados do Django.
- Ideal para aplicativos web tradicionais renderizados no servidor.
- Lida automaticamente com a proteção contra CSRF.

### Autenticação JWT

- Sem estado e funciona bem para SPAs e clientes móveis.
- Os tokens contêm informações do usuário e podem ser verificados sem consultar o banco de dados.
- Requer um gerenciamento cuidadoso da expiração e armazenamento do token no cliente.

### Autenticação OAuth2

- Padrão da indústria para acesso delegado seguro.
- Suporta vários tipos de concessão (Senha, Credenciais do Cliente, Código de Autorização).
- Ideal para integrações com terceiros e microsserviços.

## Configurações

### Apply database migrations

> python manage.py migrate

> python manage.py makemigrations

### Create a superuser for admin access

> python manage.py createsuperuser

## Rodando a aplicação

> python manage.py runserver 8000
