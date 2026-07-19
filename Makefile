db-up:
	docker compose up postgres -d


db-migrate:
	alembic upgrade head


db-rollback:
	alembic downgrade -1


db-current:
	alembic current