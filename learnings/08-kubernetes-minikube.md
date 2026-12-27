# Kubernetes & Minikube: Quick-Start & Intuition Note

## 1. The 30-Second Plain-English Summary

Kubernetes manages containers: it tries to keep the desired number running and provides ways to reach them.
Minikube creates a small Kubernetes cluster (a group of managed machines) for learning on your VM.

## 2. Real-World Analogy & Practical Example

- **Analogy:** A restaurant manager keeps enough cooks on duty and replaces one who cannot work.
- **Example:** A Deployment asks for two API copies; a Service provides a stable way to reach the available copies.

## 3. Prerequisites (Only What I Actually Need)

- **Docker image:** Kubernetes needs an image to start a container.
- **Ports and HTTP:** A Service forwards requests to matching application ports.
- **Linux terminal:** You use `minikube` and `kubectl` inside Ubuntu.

## 4. Core Mechanics (How It Works Step-by-Step)

```text
Client -> Service -> Pod (container)
                   -> Pod (container)
          Deployment keeps the requested Pods running
```

- A **Pod** is the smallest Kubernetes unit that runs one or more containers.
- A **Deployment** describes the image and desired number of Pods.
- A **Service** offers a stable address for matching Pods.
- **Readiness** decides whether a Pod receives traffic; **liveness** helps detect when it needs a restart.
- For this project, load the API image into Minikube before deploying it.

## 5. Minimal Working Example

With Docker, `kubectl` and a running Minikube cluster already installed in Ubuntu, try a separate example service:

```bash
# Explicitly target Minikube; this creates a demo Deployment and Service.
kubectl --context minikube create deployment study-web --image=nginx:alpine
kubectl --context minikube expose deployment study-web --port=80
kubectl --context minikube get pods,services

# Leave this open, then visit http://127.0.0.1:8081 in the VM.
kubectl --context minikube port-forward service/study-web 8081:80
```

Wait until the Pod is ready before port-forwarding. Stop forwarding with Ctrl+C. The demo resources remain; when finished, remove only these resources:

```bash
kubectl --context minikube delete service study-web
kubectl --context minikube delete deployment study-web
```

This example uses Nginx, not the house API. To access the forwarded port from Windows, use an SSH tunnel as described in the networking note.

## 6. Common Beginner Mistakes & Gotchas

- **Image not found:** Load your local image into Minikube and use a suitable image pull policy.
- **Pod not ready:** Check `kubectl describe pod` and `kubectl logs` for the actual error.
- **Port-forward stops working:** The forwarding command must stay running in its terminal.
- **Not enough resources:** Begin with one API replica and add monitoring only when the VM has capacity.

## 7. Going Deeper (Next Steps)

1. Set resource requests and limits, plus readiness and liveness probes.
2. Learn rolling updates and how to roll back a bad deployment.
3. Explore Ingress (HTTP routing), configuration and secret management.
