# Local ML Model Deployment with Oracle VirtualBox

## Goal

Build and deploy a house-price prediction model using an Ubuntu virtual
machine in Oracle VirtualBox, FastAPI, Docker, Minikube, GitHub Actions,
Prometheus and Grafana. Focus on deployment and operations.

## 1. Technology stack

  ----------------------------------------------------------------------------
  Stage                   Technology              Purpose
  ----------------------- ----------------------- ----------------------------
  Development             VS Code + GitHub        Coding
                          Copilot                 

  Environment             Oracle VirtualBox +     Linux development
                          Ubuntu                  environment

  Data                    CSV, Pandas, NumPy      Data loading and preparation

  Model                   Scikit-learn            Model training

  Experiment tracking     MLflow                  Parameters, metrics and
                                                  artifacts

  Serialization           Joblib                  Save/load trained model

  API                     FastAPI + Uvicorn       Prediction service

  Validation              Pydantic                Validate API inputs

  Testing                 Pytest                  Unit and API tests

  Version control         Git + GitHub            Source control

  Containerization        Docker                  Package API and model

  Orchestration           Kubernetes + Minikube   Run containers locally

  CI/CD                   GitHub Actions          Automate tests and image
                                                  builds

  Metrics                 Prometheus              Collect metrics

  Dashboards              Grafana                 Visualize service health

  Later                   Terraform, Ansible      Infrastructure
                                                  provisioning/configuration
  ----------------------------------------------------------------------------

## 2. End-to-end workflow

1.  Load CSV data with Pandas.
2.  Validate schema, missing values and target column.
3.  Preprocess data using a Scikit-learn Pipeline.
4.  Train a baseline model and evaluate it.
5.  Track parameters, metrics and artifacts with MLflow.
6.  Save the fitted model pipeline with Joblib.
7.  Expose predictions through FastAPI.
8.  Test model and API with Pytest.
9.  Build a Docker image containing the API, dependencies and model.
10. Run and verify the container locally.
11. Deploy the image to Minikube using Kubernetes manifests.
12. Use GitHub Actions for automated testing and image builds.
13. Collect metrics with Prometheus and visualize them in Grafana.

## 3. Deployment architecture

``` text
Client / Postman
       |
       v
FastAPI prediction service
       |
       v
Docker container
(Python + dependencies + API + model)
       |
       v
Minikube / Kubernetes
       |
       +---- Pod 1: model API
       +---- Pod 2: model API
       |
       v
Prometheus ----> Grafana
(metrics)        (dashboards)
```

### Key concepts

-   **Docker image:** Package containing the application and runtime
    dependencies.
-   **Container:** Running instance of an image.
-   **Pod:** Kubernetes' smallest deployable unit.
-   **Deployment:** Defines desired replicas and manages updates.
-   **Service:** Stable network endpoint for pods.
-   **Ingress:** HTTP/HTTPS routing into the cluster.
-   **Readiness probe:** Determines whether a pod should receive
    traffic.
-   **Liveness probe:** Determines whether Kubernetes should restart a
    stuck container.
-   **Prometheus:** Collects time-series metrics.
-   **Grafana:** Visualizes metrics and alerts.

## 4. Suggested repository structure

``` text
ml-deployment/
├── data/
│   └── housing.csv
├── src/
│   ├── __init__.py
│   ├── data_preprocessing.py
│   ├── train.py
│   └── evaluate.py
├── artifacts/
│   └── model.joblib
├── api/
│   ├── __init__.py
│   ├── main.py
│   └── schemas.py
├── tests/
│   ├── test_model.py
│   └── test_api.py
├── monitoring/
│   └── prometheus.yml
├── k8s/
│   ├── deployment.yaml
│   ├── service.yaml
│   └── ingress.yaml
├── .github/
│   └── workflows/
│       └── ci-cd.yml
├── Dockerfile
├── requirements.txt
├── .gitignore
└── README.md
```

Keep large datasets and generated artifacts out of Git. Do not commit
credentials or private data.

## 5. Set up Oracle VirtualBox and Ubuntu

1. Install Oracle VirtualBox on Windows.
2. Create an Ubuntu 24.04 LTS virtual machine.
3. Assign at least 4 GB RAM and 4 CPU cores for the complete stack.
   Use 8 GB RAM or more if available.
4. Use a NAT or bridged network adapter. NAT plus port forwarding is a
   simple starting point.
5. Create at least 30 GB of dynamically allocated disk storage.
6. Start the VM and create a Linux user.

Inside the Ubuntu VM:

``` bash
sudo apt update && sudo apt upgrade -y

sudo apt install -y \
  python3 python3-venv python3-pip \
  git curl unzip build-essential

mkdir -p ~/projects/ml-deployment
cd ~/projects/ml-deployment
```

Open the project through VS Code using **Remote - SSH** if SSH is
configured, or edit files from the VM directly. Keep project files under
`~/projects/` inside the VM for better Linux filesystem performance.

Verify network access:

``` bash
hostname -I
curl -I http://localhost
```

For SSH access from Windows, configure the VM, install the SSH server
inside Ubuntu and forward an unused host port to port 22:

``` bash
sudo apt install -y openssh-server
sudo systemctl enable --now ssh
```

Forward the selected host port through VirtualBox's
**NAT > Port Forwarding** settings, then connect from Windows:

``` bash
ssh -p <host-port> <linux-user>@localhost
```

## 6. Configure Python

From the project root in Ubuntu:

``` bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
```

Create `requirements.txt`:

``` text
pandas
numpy
scikit-learn
joblib
mlflow
fastapi
uvicorn[standard]
pydantic
pytest
httpx
prometheus-client
```

Install:

``` bash
pip install -r requirements.txt
```

## 7. Implementation sequence

Build and verify one stage before moving to the next.

### Step 1 --- Project foundation

-   Create the folder structure, `requirements.txt` and `.gitignore`.
-   Initialize Git and make the first commit.

``` bash
git init
git add .
git commit -m "chore: initialize ML deployment project"
```

### Step 2 --- Data pipeline

-   Load CSV with Pandas.
-   Validate required columns and target.
-   Handle missing values.
-   Split features and target.
-   Create train/test split.
-   Use `Pipeline` and `ColumnTransformer` to avoid preprocessing
    leakage.

**Deliverable:** Repeatable data preparation pipeline.

### Step 3 --- Model training and MLflow

-   Train `LinearRegression` as a baseline.
-   Train `RandomForestRegressor` for comparison.
-   Calculate MAE, RMSE and R² on held-out test data.
-   Log parameters, metrics and model artifacts in MLflow.
-   Save the selected fitted pipeline using Joblib.

Run the MLflow UI:

``` bash
mlflow ui --host 0.0.0.0 --port 5000
```

Open `http://localhost:5000`.

**Deliverable:** Reproducible training run, metrics and saved model.

### Step 4 --- FastAPI prediction service

Implement: - `GET /health` --- service health. - `POST /predict` ---
validate input and return prediction. - `GET /metrics` --- expose
Prometheus metrics.

Load the model once when the API starts, not for every request. Use
Pydantic for input validation.

Run:

``` bash
uvicorn api.main:app --host 0.0.0.0 --port 8000 --reload
```

Open: - API docs: `http://localhost:8000/docs` - Health:
`http://localhost:8000/health`

**Deliverable:** Working prediction API.

### Step 5 --- Automated tests

Use Pytest to test preprocessing, model loading, prediction output,
valid/invalid API requests and the health endpoint.

``` bash
pytest -v
```

**Deliverable:** Repeatable automated tests.

### Step 6 --- Docker

Install Docker Engine directly in the Ubuntu VM:

``` bash
sudo apt install -y ca-certificates
sudo install -m 0755 -d /etc/apt/keyrings
sudo curl -fsSL https://download.docker.com/linux/ubuntu/gpg \
  -o /etc/apt/keyrings/docker.asc
sudo chmod a+r /etc/apt/keyrings/docker.asc

echo \
  "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.asc] https://download.docker.com/linux/ubuntu $(. /etc/os-release && echo \"$VERSION_CODENAME\") stable" \
  | sudo tee /etc/apt/sources.list.d/docker.list > /dev/null

sudo apt update
sudo apt install -y docker-ce docker-ce-cli containerd.io \
  docker-buildx-plugin docker-compose-plugin

sudo usermod -aG docker "$USER"
newgrp docker
```

Verify Docker from Ubuntu:

``` bash
docker --version
docker compose version
```

Create a production-oriented Dockerfile: - Use a maintained slim Python
base image. - Install runtime dependencies only. - Copy API code and
model artifact. - Run as a non-root user. - Expose port 8000. - Start
Uvicorn.

Build and run:

``` bash
docker build -t ml-predictor:local .
docker run --rm -p 8000:8000 ml-predictor:local
```

Test `/health` and `/docs`.

**Deliverable:** The API works inside a container.

### Step 7 --- Kubernetes with Minikube

Install `kubectl` and Minikube using their official instructions. Use
Docker as the Minikube driver.

``` bash
minikube start --driver=docker
kubectl get nodes
```

Load the local image into Minikube:

``` bash
minikube image load ml-predictor:local
```

Create: - `deployment.yaml`: image, replicas, ports, resource
requests/limits and health probes. - `service.yaml`: stable endpoint for
the pods. - `ingress.yaml`: optional HTTP routing after enabling an
ingress controller.

Apply and inspect:

``` bash
kubectl apply -f k8s/
kubectl get deployments
kubectl get pods
kubectl get services
kubectl describe pod <pod-name>
kubectl logs <pod-name>
```

For a simple local test:

``` bash
kubectl port-forward service/ml-predictor 8000:8000
```

Call `http://localhost:8000/health` and `POST /predict`.

**Deliverable:** Kubernetes-managed model API.

### Step 8 --- Prometheus and Grafana

-   Instrument FastAPI with request count, latency and error metrics.
-   Configure Prometheus to scrape `/metrics`.
-   Run Prometheus and Grafana locally first, or deploy them into
    Minikube later.
-   Build a dashboard for request rate, latency, errors and resource
    usage.

**Deliverable:** Observable model service.

### Step 9 --- GitHub Actions CI/CD

Create `.github/workflows/ci-cd.yml`.

On each push or pull request: 1. Check out the repository. 2. Set up
Python. 3. Install dependencies. 4. Run tests and linting. 5. Build the
Docker image. 6. Optionally scan image and dependencies. 7. Publish the
image from the intended branch when registry credentials are configured.

**Important:** A GitHub-hosted runner cannot directly access Minikube
running on your laptop. For automated deployment to that local cluster,
use a carefully configured self-hosted runner, or deploy to a remote
cluster later. Initially, let CI validate manifests and build the image.

**Deliverable:** Automated testing and image building.

## 8. GitHub Copilot prompts

Give Copilot **one prompt at a time**. Ask it to explain changed files,
avoid unnecessary dependencies and run relevant tests.

### Prompt 01 --- Project foundation

> Create a modular Python ML deployment project. Set up the folder
> structure, requirements.txt, .gitignore and README. Use clean, typed,
> maintainable code. Do not implement all features yet.

### Prompt 02 --- Data pipeline

> Implement CSV loading, schema validation, missing-value handling,
> preprocessing and train/test splitting using Pandas and Scikit-learn.
> Use Pipeline and ColumnTransformer to prevent data leakage. Add unit
> tests.

### Prompt 03 --- Model training

> Train LinearRegression and RandomForestRegressor models. Evaluate
> using MAE, RMSE and R². Track parameters, metrics and model artifacts
> with MLflow. Save the selected fitted pipeline using Joblib. Add
> reproducible random seeds and tests.

### Prompt 04 --- FastAPI

> Create a FastAPI application with GET /health, POST /predict and GET
> /metrics. Load the trained model once at startup. Use Pydantic for
> request validation. Return clear errors and add API tests.

### Prompt 05 --- Docker

> Create a production-oriented Dockerfile using a maintained slim Python
> base image. Install runtime dependencies, copy application code and
> model artifacts, use a non-root user and run Uvicorn. Explain image
> layers and create a .dockerignore.

### Prompt 06 --- Kubernetes

> Create Kubernetes Deployment and Service manifests for the prediction
> API. Configure two replicas, container ports, readiness and liveness
> probes, resource requests and limits. Use a local image suitable for
> Minikube. Explain each manifest field.

### Prompt 07 --- Monitoring

> Instrument FastAPI with Prometheus metrics for request count, latency
> and errors. Create a Prometheus scrape configuration and Grafana
> dashboard. Include local verification steps.

### Prompt 08 --- CI/CD

> Create a GitHub Actions workflow that installs dependencies, runs
> tests and builds the Docker image on pull requests and pushes. Publish
> the image only from the intended branch when registry credentials are
> configured. Do not expose secrets.

### Prompt 09 --- Documentation

> Document local setup, data preparation, training, MLflow tracking, API
> usage, testing, Docker build/run, Minikube deployment, monitoring and
> troubleshooting. Include exact commands and expected results.

## 9. Verification checklist

Work through these steps in order, marking an item complete only after
verifying it. The model artifact already exists; verify it before moving
on.

### Model and API on Windows

1.  [ ✔ ] Activate the Python environment and install the project dependencies.
2.  [ ✔ ] Verify the training data loads and the required columns are valid.
3.  [ ✔ ] Verify training and evaluation results; record metrics and model version.
4.  [ ✔ ] Reload the saved pipeline and verify a sample prediction.
5.  [ ✔ ] Document the model's required input fields and expected output.
6.  [ ✔ ] Start the FastAPI application and check `/health`.
7.  [ ✔ ] Send valid input through `/docs` and verify `/predict` returns a prediction.
8.  [ ✔ ] Verify invalid input returns a suitable error.
9.  [ ] Run the model and API tests with Pytest.

### Deploy to the Ubuntu VM

10. [ ] Verify Ubuntu starts in VirtualBox and can be accessed from Windows.
11. [ ] Copy the application, dependencies and model artifact to the VM.
12. [ ] Install Docker Engine in Ubuntu and verify it works.
13. [ ] Build the Docker image with the API and model artifact.
14. [ ] Run the container and verify `/health` and `/predict` inside the VM.
15. [ ] Access the API from the Windows browser and test a prediction.

### Kubernetes, monitoring and automation

16. [ ] Install `kubectl` and Minikube in the VM and start the cluster.
17. [ ] Deploy the container; verify the pods are Ready and the Service works.
18. [ ] Verify the Kubernetes-hosted API from Windows.
19. [ ] Configure Prometheus and verify it collects API metrics.
20. [ ] Configure Grafana and verify it displays metrics.
21. [ ] Configure GitHub Actions to run tests and build the image.

### Optional frontend

22. [ ] Build a simple browser form that sends inputs to `/predict` and
    displays the result.

## 10. Learning priorities

  Area                        Suggested effort
  ------------------------- ------------------
  Data and model training                  15%
  FastAPI and testing                      15%
  Docker                                   20%
  Kubernetes                               20%
  CI/CD                                    12%
  Monitoring                               13%
  Other                                     5%

Prioritize understanding deployment rather than spending too long tuning
a simple model.

## 11. Scope and cost notes

-   Start with a small Scikit-learn model. Do not introduce PyTorch or
    LLMs until this deployment lifecycle works.
-   A VirtualBox VM is not a production server. It is a local learning
    environment for practicing Linux, Docker and Kubernetes workflows.
-   NAT networking is sufficient for this project. Forward VM ports
    8000, 5000, 9090 and 3000 to matching host ports if Windows needs
    direct browser access.
-   Docker Compose is useful for running multiple local services;
    introduce Kubernetes after Docker works.
-   Minikube is a local learning cluster, not a production cloud
    cluster.
-   Terraform is not required for a local Minikube deployment. Learn it
    later for cloud infrastructure.
-   Ansible is optional here; it is more useful for configuring remote
    machines.
-   Kubernetes and monitoring can consume significant RAM. Start with
    one API replica and add components incrementally; increase to two
    replicas when resources permit.
-   Never commit API keys, passwords, tokens or private datasets.
-   Stop Minikube, Docker services and the Ubuntu VM when not in use to
    free Windows system resources.

## 12. Final outcome

``` text
CSV data
   |
   v
Preprocessing
   |
   v
Model training + evaluation
   |
   v
MLflow tracking + Joblib artifact
   |
   v
FastAPI prediction service
   |
   v
Pytest
   |
   v
Docker image
   |
   v
Minikube / Kubernetes
   |
   v
Prometheus + Grafana
   |
   v
GitHub Actions CI/CD
```

**Portfolio outcome:** An end-to-end, locally deployed ML inference
service with reproducible training, experiment tracking, API testing,
containerization, Kubernetes orchestration, CI automation and
monitoring.

The strongest interview story is not that you used many tools. It is
that you can explain how a trained model becomes a reliable, testable,
observable service---and how you debug it when something fails.
