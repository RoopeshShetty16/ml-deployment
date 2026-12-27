# Docker: Quick-Start & Intuition Note

## 1. The 30-Second Plain-English Summary

Docker packages an application and its dependencies into an image.
A container is a running instance of that image, making it easier to run the same application in different environments.

## 2. Real-World Analogy & Practical Example

- **Analogy:** An image is a recipe for a packed lunch; a container is one lunch made from it.
- **Example:** A Docker image can include Python, the FastAPI code and the saved model, then run the prediction API in Ubuntu.

## 3. Prerequisites (Only What I Actually Need)

- **Linux terminal:** You will build and run containers inside Ubuntu.
- **Application dependencies:** The image must contain the libraries and model file the API needs.
- **Ports:** A port lets you reach a running service.

## 4. Core Mechanics (How It Works Step-by-Step)

- A Dockerfile gives instructions for building an image.
- `docker build` creates an image from those instructions and selected project files.
- `docker run` starts a container from the image.
- Port mapping connects a port on the VM to a port inside the container.
- For this project, the API loads the model from the container and returns predictions.

## 5. Minimal Working Example

With Docker Engine installed and working inside Ubuntu, run a small example web server:

```bash
# Start a public example image; leave this terminal open.
docker run --rm -p 127.0.0.1:8080:80 nginx:alpine
```

In another Ubuntu terminal:

```bash
# Check that the container serves a page.
curl http://127.0.0.1:8080
```

Stop the container with Ctrl+C in the first terminal. This uses an example server, not the house model; a project Dockerfile must be created before building the API image.

## 6. Common Beginner Mistakes & Gotchas

- **Confusing an image with a container:** Build or download an image first; run a container from it.
- **Model missing from the image:** Include the artifact in the build context and copy it in the Dockerfile.
- **Port mapping is wrong:** The host port and container port may be different; confirm both.
- **Using `127.0.0.1` inside the container for the API:** A published container port typically needs the app to listen on `0.0.0.0` inside the container; limit host exposure separately.

## 7. Going Deeper (Next Steps)

1. Use a non-root user and a small, maintained base image.
2. Use `.dockerignore` and separate build-time from runtime dependencies.
3. Learn image versioning, vulnerability scanning and reproducible builds.
