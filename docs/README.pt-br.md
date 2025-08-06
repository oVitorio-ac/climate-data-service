# 🌤️ Climate Data Service

Serviço de coleta de dados climáticos que implementa um pipeline ETL para monitorar condições meteorológicas de diferentes cidades brasileiras.

## 🏗️ Arquitetura

O projeto utiliza containers Docker para orquestrar:
- **ETL Service**: Pipeline Python para coleta de dados meteorológicos
- **API REST**: Aplicação Spring Boot para exposição dos dados
- **PostgreSQL**: Banco de dados para armazenamento

## 🚀 Como Executar

### Pré-requisitos
- Docker e Docker Compose instalados
- Chave da API WeatherAPI.com (gratuita)

### 1. Configuração Inicial

```bash
# Clone o repositório
git clone <seu-repositorio>
cd climate-data-service

# Copie o arquivo de exemplo de variáveis de ambiente
cp env.example .env

# Edite o arquivo .env e adicione sua chave da API
nano .env
```

### 2. Configurar Variáveis de Ambiente

Edite o arquivo `.env` e adicione sua chave da API:

```env
API_KEY=sua_chave_api_aqui
```

**Obtenha sua chave gratuita em:** https://www.weatherapi.com/

### 3. Executar com Docker Compose

```bash
# Construir e iniciar todos os serviços
docker-compose up -d

# Ver logs do serviço ETL
docker-compose logs -f climate-etl

# Ver logs do PostgreSQL
docker-compose logs -f postgres
```

### 4. Acessar os Serviços

- **API REST**: http://localhost:8081
  - Swagger UI: http://localhost:8081/swagger-ui.html
  - Health Check: http://localhost:8081/health
- **PostgreSQL**: `localhost:5432`

## 📊 Monitoramento

### Verificar Status dos Containers
```bash
docker-compose ps
```

### Ver Logs em Tempo Real
```bash
# Todos os serviços
docker-compose logs -f

# Apenas o ETL
docker-compose logs -f climate-etl
```

### Verificar Dados no Banco
```bash
# Conectar ao PostgreSQL
docker-compose exec postgres psql -U climate_user -d climate_db

# Consultar dados
SELECT * FROM weather ORDER BY created_at DESC LIMIT 10;

# Executar queries úteis
\i data/queries.sql
```

### Testar a API REST
```bash
# Listar todos os registros
curl http://localhost:8081/clima

# Buscar por cidade
curl http://localhost:8081/clima/Campinas

# Buscar dados de hoje para uma cidade
curl http://localhost:8081/clima/Campinas/hoje

# Health check da API
curl http://localhost:8081/health
```

## 🛠️ Comandos Úteis

```bash
# Parar todos os serviços
docker-compose down

# Parar e remover volumes (cuidado: apaga dados)
docker-compose down -v

# Reconstruir containers
docker-compose up --build -d

# Executar apenas o ETL (sem agendamento)
docker-compose run --rm climate-etl python etl_project/etl_pipeline.py

# Fazer backup do banco
docker-compose exec postgres pg_dump -U climate_user -d climate_db > data/backup_$(date +%Y%m%d_%H%M%S).sql
```

## 📁 Estrutura do Projeto

```
climate-data-service/
├── etl_project/          # Código do pipeline ETL
│   ├── config/          # Configurações
│   ├── utils/           # Utilitários
│   ├── main.py          # Ponto de entrada
│   ├── etl_pipeline.py  # Pipeline principal
│   ├── Dockerfile       # Container da aplicação ETL
│   └── requirements.txt # Dependências Python
├── api/                  # Aplicação Spring Boot
│   ├── src/main/java/   # Código Java
│   ├── src/main/resources/ # Configurações
│   ├── src/test/        # Testes
│   ├── Dockerfile       # Container da API
│   └── pom.xml          # Dependências Maven
├── data/                # Arquivos do banco de dados
│   ├── init.sql         # Script de inicialização
│   ├── backup.sql       # Script de backup
│   ├── queries.sql      # Queries úteis
│   └── README.md        # Documentação dos dados
├── logs/                # Logs da aplicação
├── docker-compose.yml   # Orquestração dos containers
├── env.example         # Exemplo de variáveis de ambiente
└── .gitignore          # Arquivos ignorados pelo Git
```

## 🔧 Configuração

### Cidades Monitoradas
Edite `etl_project/config/config.yaml` para alterar as cidades:

```yaml
cities:
  - Campinas
  - Limeira
  - Americana
  - Sao Paulo
  - Rio de Janeiro
```

### Frequência de Coleta
No arquivo `etl_project/config/config.yaml`, altere o intervalo:

```yaml
schedule:
  interval:
    value: 30
    unit: seconds
```

## 📈 Dados Coletados

O sistema coleta automaticamente:
- **Temperatura** (Celsius)
- **Velocidade do vento** (km/h)
- **Umidade relativa** (%)
- **Localização** (cidade, região, país)
- **Timestamp** da coleta

## 🐛 Troubleshooting

### Problema: Container ETL não inicia
```bash
# Verificar logs
docker-compose logs climate-etl

# Verificar se o PostgreSQL está saudável
docker-compose ps postgres
```

### Problema: Erro de conexão com banco
```bash
# Verificar se as variáveis de ambiente estão corretas
docker-compose exec climate-etl env | grep POSTGRESQL
```

### Problema: API não responde
- Verifique se a chave da API está correta no arquivo `.env`
- Confirme se a API está funcionando: https://www.weatherapi.com/

## 📝 Logs

Os logs são salvos em:
- `./logs/` (volume montado no container)
- Console do container (via `docker-compose logs`)

## 🔒 Segurança

- As credenciais do banco são definidas no docker-compose.yml
- A chave da API deve ser mantida segura no arquivo `.env`
- O arquivo `.env` não deve ser commitado no repositório

## 📞 Suporte

Para problemas ou dúvidas:
1. Verifique os logs: `docker-compose logs`
2. Consulte a documentação da WeatherAPI.com
3. Abra uma issue no repositório

## 🎯 **Adequação ao Desafio Técnico**

### ✅ **Requisitos Atendidos:**

1. **ETL com Python** ✅
   - Script Python 3 consumindo API meteorológica
   - Consulta por cidade configurável
   - Tratamento e validação de dados
   - Agendamento periódico

2. **PostgreSQL** ✅
   - Estrutura de banco relacional
   - Scripts de criação (init.sql)
   - Integridade e normalização

3. **API REST com Spring Boot** ✅
   - `GET /clima` - Lista todos os registros
   - `GET /clima/{cidade}` - Filtra por cidade
   - `GET /clima/{cidade}/hoje` - Dados mais recentes do dia

4. **Containerização** ✅
   - Container Python (ETL)
   - Container PostgreSQL
   - Container Spring Boot (API)
   - docker-compose.yml para orquestração

### 🚀 **Diferenciais Implementados:**

- **Documentação Swagger**: Interface interativa da API
- **Health Checks**: Monitoramento de saúde dos serviços
- **Logs estruturados**: Facilita debugging
- **Testes automatizados**: Estrutura de testes configurada
- **Multi-stage Docker builds**: Otimização de imagens