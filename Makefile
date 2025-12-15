.PHONY: install run-api run-ui run

install:
	pip install -r requirements.txt

run-api:
	uvicorn main:app --reload --port 8000

run-ui:
	streamlit run ui/app.py --server.port 8501

# Run both concurrently
run:
	@echo "Starting API and UI..."
	@trap 'kill %1' SIGINT; \
	make run-api & \
	make run-ui