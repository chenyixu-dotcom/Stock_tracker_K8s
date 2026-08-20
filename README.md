Kubernetes Stock Tracker

A simple stock tracking web application built with Flask, yfinance, and Plotly, containerized with Docker and deployed on Kubernetes.

I also use Argo Workflows to automatically test whether stock data can be successfully retrieved.


Kubernetes

The application runs with two replicas in the stock-tracker namespace.

Deployment → Pods
Service → exposes the application

The Flask application runs on port 5000, while the Kubernetes Service exposes it through a NodePort.

Deploy with:

kubectl apply -f stock_tracker_v1_deployment.yaml -n stock-tracker
kubectl apply -f stock_tracker_v1_service.yaml -n stock-tracker

Check the application:

kubectl get all -n stock-tracker

Argo Workflow

Argo runs a stock-data health check.

Fetch stock data
      ↓
   Success?
   /      \
 Yes       No
 ↓          ↓
GOOD      Retry
           ↓
      Max 3 attempts

If Yahoo Finance returns valid data, the workflow prints a success message and timestamp.

If the request fails, Argo automatically retries it.

Submit the workflow:
    argo submit stock_tracker_workflow.yaml -n stock-tracker

View the logs:
    argo logs <workflow-name> -n stock-tracker

Files
    Dockerfile
    requirements.txt
    stock_tracker_v1_deployment.yaml
    stock_tracker_v1_service.yaml
    stock_tracker_workflow.yaml
    stock_tracker_rbac.yaml

Technologies
    * Python / Flask
    * yfinance
    * Plotly
    * Docker
    * Kubernetes
    * Calico
    * Argo Workflows