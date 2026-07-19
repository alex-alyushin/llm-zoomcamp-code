include .env.app
export

run:
	uv run python assistant.py

chat:
	uv run streamlit run app.py

network:
	docker network inspect monitoring >/dev/null 2>&1 || \
	docker network create monitoring

postgres: network
	docker run -it \
		--name course-assistant-pg \
		--network monitoring \
		-e POSTGRES_DB=POSTGRES_DB \
		-e POSTGRES_USER=POSTGRES_USER \
		-e POSTGRES_PASSWORD=POSTGRES_PASSWORD \
		-p 5432:5432 \
		-v pgdata:/var/lib/postgresql/data \
		postgres:17
