IMAGE_NAME=adk-tw-aqi
PORT=8000

.PHONY: build run dev clean

build:
	docker build -t $(IMAGE_NAME) .

run:
	docker run -p $(PORT):8000 --env-file .env $(IMAGE_NAME)

dev:
	# Run local ADK Web with reload
	adk web . --reload_agents --port $(PORT)

clean:
	docker rmi $(IMAGE_NAME) || true
