# Task 1: My First Dockerfile

This project packages a minimal Flask application in a Docker image. The `/` route returns a simple “Hello, World!” page. Flask is installed during the image build, so you do not need to install it on your machine.

## Build and run

With Docker running, execute these commands from the directory containing the Dockerfile:

```bash
docker build -t first-flask .
docker run -d --name first-flask-web -p 127.0.0.1:8080:5000 first-flask
```

The first command builds the image. The second starts a container and maps port `8080` on your machine to Flask’s port `5000` inside the container.

## Verify the response

```bash
curl -i http://127.0.0.1:8080/
```

Expected result: HTTP status `200 OK` and the response body `<p>Hello, World!</p>`.

## Stop the container

```bash
docker stop first-flask-web
```
