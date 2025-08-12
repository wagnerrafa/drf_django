# Projeto Base BaseDjango Django

### O QUE É

> * Este é um projeto base em Django voltado para abstrair as camadas de model, view, schemas, admin e test. O objetivo
    principal é fornecer uma estrutura sólida para que desenvolvedores possam começar a desenvolver suas aplicações
    imediatamente, sem se preocupar com a estruturação básica do projeto. Contém também a configuração de SSO
    habilitada, swagger para documentação de API e locust para teste de carga da plataforma

### A QUEM SE DESTINA / OBJETIVO

> * Usuários da BaseDjango que utilizam o Django como tecnologia de back-end podem aproveitar os benefícios de diminuir o
    tempo de implementação de funções padrão que todas as soluções obrigatoriamente utilizam. Além disso, o uso da base
    permite centralizar essas funções para manter uma manutenibilidade mais simples e segura.

## Instalação

1. Clone o repositório ou faça o download do código-fonte.
2. Crie um ambiente virtual: `python3 -m venv venv`
3. Ative o ambiente virtual: Linux - `source venv/bin/activate`, Windows - `venv/Scripts/activate`
4. Instale as dependências: `pip install -r requirements.txt`
5. Crie as migrações: `python manage.py makemigrations`
6. Execute as migrações: `python manage.py migrate`
7. Crie um superusuário: `python manage.py createsuperuser`
8. Inicie o servidor: `python manage.py runserver`

## Configurações Servidor

#### dependências

* requirements.txt

## Uso

Para começar a desenvolver a sua aplicação, você pode seguir os seguintes passos:

1. Defina os modelos em `models.py`, utilizando a classe `AbstractModel` como base.
2. Crie os serializers em `schema.py`, utilizando a classe `AbstractSchema` como base.
3. Crie as views em `views.py`, utilizando as classes `AbstractApi`, .
4. Crie os testes em `tests.py`, utilizando a classe `AbstractTest` como base.
5. (Opcional) Defina as configurações do admin em `admin.py`.

Comece criando um novo app com o comando `python manage.py startapp app_name --template=base/app_template`

# Configurações do Projeto

Este projeto suporta diferentes ambientes de execução, como desenvolvimento, produção, homologação e Azure. Você pode
especificar o ambiente desejado utilizando o argumento `--env` ao executar o script Python.

## Utilizando o Argumento --env

Para carregar as configurações do ambiente desejado, siga as instruções abaixo:

1. Certifique-se de ter os arquivos `.env.dev`, `.env.prod`, `.env.hml` ou `.env.azure` criado com as configurações
   adequadas para o ambiente que deseja usar.

2. Execute o script Python com o argumento `--env` seguido do nome do ambiente desejado. Por exemplo, para carregar as
   configurações do ambiente de desenvolvimento, execute o seguinte comando:

   ```bash
   python manage.py runserver --env dev

## Variáveis de Configuração

Este projeto possui algumas variáveis de configuração que podem ser definidas nos arquivos `.env`.
Abaixo estão as variáveis disponíveis e como utilizá-las.

### APP_NAME

Variável que define o nome da aplicação. Caso não seja definida, o valor padrão é 'app'.

### DEBUG

Variável booleana que define se o modo de depuração está ativado ou desativado. O valor padrão é False.

### ENABLE_DRF

Variável booleana que define se o drf_standardized_errors(output padrão de erros na resposta) está habilitado ou
desabilitado. O valor padrão é True.

### ENABLE_CACHE

Variável booleana que define se o cache está habilitado ou desabilitado. O valor padrão é False.

### ENABLE_SSO

Variável booleana que define se o Single Sign-On (SSO) está habilitado ou desabilitado. O valor padrão é True.

### EXTERNAL_DATABASE

Variável booleana que define se o banco de dados externo está habilitado ou desabilitado. O valor padrão é False. Essa
opção funciona apenas para ambiente DEV, em produção é configurado automaticamente para DB externo

### TOKEN_TEST

Variável que armazena o token utilizado para execução de testes em ambientes controlados.

### ENVIRONMENT

Variável que define o ambiente de execução do projeto. O valor padrão é 'dev'. Outros ambientes são  'prod', 'hml' e '
azure'

### LIST_ALLOWED_HOSTS

Variável que define uma lista separada por vírgulas dos hosts permitidos para acesso ao projeto. Caso não seja definida,
o valor padrão é uma string vazia.

### PASSWD_DEV

Variável que armazena a senha do usuário de desenvolvimento. O valor padrão é 'fake_passwd'.

### USER_DEV

Variável que armazena o nome do usuário de desenvolvimento. O valor padrão é 'dev_user'.

### USER_ADM_DEV

Variável que armazena o nome do usuário administrador de desenvolvimento. O valor padrão é 'dev_admin'.

### DTT_EMAIL

Variável que armazena o endereço de e-mail do administrador de desenvolvimento.

### FERNET_KEY

Variável que armazena a chave Fernet utilizada para criptografia.

### API_VERSION

Variável que define a versão da API. O valor padrão é 'v1'.

### LOG_URL_MSAL

Variável que define a URL de login do MSAL (Microsoft Authentication Library). O valor padrão é 'drfmsal'.

# Documentação da API

A API deste projeto possui uma documentação interativa fornecida pelo Swagger. Para acessar a documentação, siga as instruções abaixo:

1. Certifique-se de ter o servidor em execução.

2. Abra o seu navegador da web e digite a seguinte URL: `http://127.0.0.1:8000/app/api/v1/docs/swagger/`  
   Substitua `http://127.0.0.1:8000` pela URL do servidor em que a aplicação está sendo executada.  
   Substitua `v1` pela variável API_VERSION que está configurada na sua .env .  

3. A página do Swagger será exibida, mostrando todos os endpoints disponíveis, os parâmetros necessários, as respostas esperadas e outras informações relevantes sobre a API.

4. Utilize a interface do Swagger para explorar e testar os endpoints da API. Você pode enviar solicitações HTTP diretamente pela interface do Swagger e visualizar as respostas correspondentes.


# Executando Testes com python manage.py test
O comando python manage.py test é usado para executar testes em um projeto Django. É um comando de gerenciamento fornecido pelo Django que ajuda a automatizar o processo de execução de testes para a sua aplicação.
## Como Executar

### Testes via Django:
1. Abra um terminal ou prompt de comando.
2. Navegue até o diretório raiz do seu projeto Django.
3. Execute o seguinte comando `python manage.py test`
4. O Django irá automaticamente descobrir e executar todos os testes definidos no 

### Testes via Locust:
1. Abra um terminal ou prompt de comando.
2. Navegue até o diretório raiz do seu projeto Django.
3. Execute o seguinte comando `python manage.py run locust`
4. Acesse a url(default) http://localhost:8089/
5. Escolha o tipo de teste(UserClasses):
    * MaxRequests: é projetada para enviar um número limitado de solicitações a endpoints de uma aplicação web. Semelhante à UnlimitedRequests, cada instância representa um endpoint específico, mas limita o número de solicitações enviadas durante o teste.
    * UnlimitedRequests: é projetada para enviar um número ilimitado de solicitações a endpoints de uma aplicação web. Cada instância dessa classe representa um endpoint específico a ser testado, permitindo a execução de testes de carga com múltiplos endpoints simultaneamente.
6. Escolha o número de usuários(Number of users). O "Número de usuários" se refere à quantidade máxima de usuários simulados que serão utilizados durante o teste de carga. Cada usuário simulado representa uma entidade (humana ou máquina) que está interagindo com a aplicação de forma concorrente. Esse valor representa o pico de concorrência que será atingido durante o teste
7. Escolha a Taxa de spawn (usuários iniciados por segundo): A "Taxa de spawn" representa a taxa na qual novos usuários simulados são adicionados ao teste em cada segundo. Isso significa quantos usuários serão iniciados por segundo até que o número máximo de usuários (definido como pico de concorrência) seja alcançado.
8. Escolha o Host: O "Host" é o endereço do sistema que será testado, por exemplo, http://127.0.0.1:8000)
9. Acompanhe as métricas de requisições, falhas, tempo e tamanho de resposta