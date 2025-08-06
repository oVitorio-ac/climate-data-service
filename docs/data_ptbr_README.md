# 📊 Pasta de Dados - Climate Data Service

Esta pasta contém todos os arquivos relacionados ao banco de dados e dados do sistema.

## 📁 Arquivos

### `init.sql`
Script de inicialização do banco de dados PostgreSQL. Este arquivo é executado automaticamente quando o container do PostgreSQL é criado pela primeira vez.

**Conteúdo:**
- Criação da tabela `clima`
- Índices para otimização de performance
- Comentários na estrutura do banco

### `backup.sql`
Script de backup do banco de dados. Contém instruções para fazer backup e restore dos dados.

**Comandos úteis:**
```bash
# Fazer backup
docker-compose exec postgres pg_dump -U climate_user -d climate_db > data/backup.sql

# Restaurar backup
docker-compose exec -T postgres psql -U climate_user -d climate_db < data/backup.sql
```

### `queries.sql`
Coleção de queries SQL úteis para análise dos dados coletados.

**Queries incluídas:**
- Estatísticas gerais
- Análise por cidade
- Performance dos índices
- Verificação de dados duplicados
- Relatórios de temperatura, umidade e vento

## 🔧 Como Usar

### 1. Executar Queries
```bash
# Conectar ao PostgreSQL
docker-compose exec postgres psql -U climate_user -d climate_db

# Executar uma query específica
\i data/queries.sql
```

### 2. Fazer Backup Manual
```bash
# Backup completo
docker-compose exec postgres pg_dump -U climate_user -d climate_db > data/backup_$(date +%Y%m%d_%H%M%S).sql

# Backup apenas da estrutura
docker-compose exec postgres pg_dump -U climate_user -d climate_db --schema-only > data/schema_$(date +%Y%m%d).sql
```

### 3. Restaurar Dados
```bash
# Restaurar backup completo
docker-compose exec -T postgres psql -U climate_user -d climate_db < data/backup.sql
```

## 📈 Análise de Dados

### Queries Mais Úteis

1. **Verificar dados de hoje:**
```sql
SELECT * FROM clima WHERE DATE(created_at) = CURRENT_DATE ORDER BY city, created_at DESC;
```

2. **Temperatura média por cidade (últimos 7 dias):**
```sql
SELECT city, AVG(temp_c) as temp_media 
FROM clima 
WHERE created_at >= CURRENT_DATE - INTERVAL '7 days'
GROUP BY city 
ORDER BY temp_media DESC;
```

3. **Cidade mais quente hoje:**
```sql
SELECT city, temp_c, created_at 
FROM clima 
WHERE DATE(created_at) = CURRENT_DATE 
ORDER BY temp_c DESC 
LIMIT 1;
```

## 🛠️ Manutenção

### Limpeza de Dados Antigos
```sql
-- Remover dados com mais de 90 dias
DELETE FROM clima WHERE created_at < CURRENT_DATE - INTERVAL '90 days';

-- Verificar espaço liberado
VACUUM ANALYZE clima;
```

### Otimização de Performance
```sql
-- Reindexar tabela
REINDEX TABLE clima;

-- Atualizar estatísticas
ANALYZE clima;
```

## 📊 Monitoramento

### Verificar Tamanho da Tabela
```sql
SELECT 
    schemaname,
    tablename,
    pg_size_pretty(pg_total_relation_size(schemaname||'.'||tablename)) as tamanho
FROM pg_tables 
WHERE tablename = 'clima';
```

### Verificar Crescimento
```sql
SELECT 
    DATE(created_at) as data,
    COUNT(*) as registros
FROM clima 
GROUP BY DATE(created_at)
ORDER BY data DESC
LIMIT 30;
``` 