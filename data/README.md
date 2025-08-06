# 📁 Pasta data/

Esta pasta contém os scripts e utilitários relacionados ao banco de dados do projeto Climate Data Service.

## Arquivos

- **init.sql**: Script de criação da tabela `weather` e índices. Executado automaticamente ao subir o container do PostgreSQL.
- **queries.sql**: Consultas SQL úteis para análise dos dados meteorológicos.
- **backup.sql**: Exemplos de comandos para backup e restore do banco.

## Como usar

### Inicialização automática
Ao subir o container do PostgreSQL, o script `init.sql` é executado automaticamente e cria a tabela `weather` caso não exista.

### Consultas úteis
Você pode executar as queries do arquivo `queries.sql` dentro do psql:

```bash
docker-compose exec postgres psql -U climate_user -d climate_db
\i data/queries.sql
```

### Backup e restore
Veja exemplos no arquivo `backup.sql`.

---

**Dúvidas? Consulte o README principal do projeto.** 