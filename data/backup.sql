-- Example: Backup and restore commands for PostgreSQL

-- Backup
-- Run from the host (not inside the container):
-- docker-compose exec postgres pg_dump -U climate_user -d climate_db > data/backup_$(date +%Y%m%d_%H%M%S).sql

-- Restore
-- docker-compose exec -T postgres psql -U climate_user -d climate_db < data/backup_20230806_120000.sql 