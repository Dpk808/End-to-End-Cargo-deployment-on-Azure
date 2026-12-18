# Azure Event-Driven CI/CD Deployment

## Project Overview

This project demonstrates an automated, event-driven CI/CD pipeline
using Microsoft Azure, GitHub Actions, Docker, and Azure Container Apps.

Whenever code changes are pushed to the GitHub repository, GitHub
Actions automatically builds a Docker image and pushes it to Azure
Container Registry (ACR). Azure Event Grid detects the new image and
triggers an Azure Function App, which automatically updates the existing
Azure Container App with the latest image.

The entire deployment process is automated, eliminating the need to
manually update container images or redeploy the application.

## Architecture Diagram

![Azure Event-Driven CI/CD
Architecture](Screenshots/1%20azure-cicd-architecture.svg)

The architecture illustrates the complete automated deployment workflow,
from a GitHub push to the deployment of an updated container image in
Azure Container Apps.

## Technologies Used

-   Microsoft Azure
-   Azure Container Registry (ACR)
-   Azure Container Apps
-   Azure Functions
-   Azure Event Grid
-   GitHub Actions
-   Docker
-   Azure App Registrations
-   Federated Credentials (OIDC)
-   Azure Managed Identity
-   Azure Role-Based Access Control (RBAC)

## Deployment Workflow

### 1. Azure Container Registry and GitHub Actions Setup

-   Create an Azure Container Registry.
-   Register an application in Azure App Registrations.
-   Configure GitHub repository authentication using federated
    credentials.
-   Add the required GitHub repository secrets.
-   Assign the `AcrPush` role to the application.
-   Configure GitHub Actions to build and push Docker images to ACR.
-   Verify that the container image is successfully published to ACR.

### 2. Azure Function App Setup

-   Create an Azure Function App using the Premium hosting plan.
-   Configure the Function App.
-   Enable its system-assigned managed identity.

### 3. Configure RBAC Permissions

-   Assign the `Container Apps Contributor` role to the Function App's
    managed identity.
-   Configure the required RBAC permissions to allow the Function App to
    update the target Azure Container App.

### 4. Deploy the Function Code

-   Publish the Azure Function code to the Function App.
-   Verify that the deployment completes successfully.

### 5. Configure Azure Event Grid

-   Create an Event Grid system topic for Azure Container Registry.
-   Create an event subscription.
-   Configure the subscription to trigger the Azure Function App when a
    new container image is pushed.

### 6. Configure Environment Variables and Permissions

-   Add the Azure Subscription ID to the Function App's environment
    variables.
-   Configure the required resource group-level role assignment for the
    Function App's managed identity.

### 7. Test Automated CI/CD

-   Make changes to the application code.
-   Push the changes to GitHub.
-   GitHub Actions automatically builds and pushes the updated Docker
    image to ACR.
-   Event Grid detects the new image and triggers the Azure Function
    App.
-   The Function App updates the existing Azure Container App.
-   Verify that the latest application changes are visible in the
    deployed application.

## Screenshots and Implementation

The following screenshots document the Azure infrastructure setup,
configuration, permissions, and automated deployment process.

All screenshots are stored in the `Screenshots` directory at the root of
this repository.

### Step 1: Azure Container Registry and GitHub Actions

![Create Azure Container
Registry](Screenshots/1a%20Create%20an%20ACR.png)

![Create Azure App
Registration](Screenshots/1b%20Create%20an%20application%20in%20the%20Azure%20App%20Registrations.png)

![Add GitHub Repository
Secrets](Screenshots/1b.3%20Add%20Repository%20secrets.png)

![Configure GitHub Federated
Credentials](Screenshots/1c.3%20Adding%20github%20creds%20in%20the%20Azure%20App%20Registrations.png)

![Assign ACR Push
Role](Screenshots/1c.5%20Adding%20Acr%20Push%20role%20assignment.png)

![GitHub Actions Workflow
Completed](Screenshots/1d.2%20GitActions%20has%20been%20completed.png)

![Docker Image Successfully Pushed to
ACR](Screenshots/1d.3%20Image%20has%20been%20pushed%20to%20the%20ACR.png)

### Step 2: Azure Function App

![Create Azure Function
App](Screenshots/2a%20Create%20a%20Premiums%20FunctionApp.png)

![Azure Function App
Configuration](Screenshots/2a.2%20Function%20App%20Configs.png)

![Enable System Assigned Managed
Identity](Screenshots/2a.3%20turn%20on%20system%20assigned%20status%20for%20functionAPP.png)

### Step 3: Configure RBAC Permissions

![Assign Container Apps Contributor
Role](Screenshots/3a.2%20adding%20container%20apps%20contributer%20role.png)

![Select Function App Managed
Identity](Screenshots/3a.3%20selecting%20functionapp%20for%20the%20members%20portion.png)

### Step 4: Publish Azure Function Code

![Publish Azure Function
Code](Screenshots/4a%20Publishing%20the%20code%20to%20the%20functionApp.png)

![Azure Function Code Successfully
Published](Screenshots/4b%20Code%20published.png)

### Step 5: Configure Azure Event Grid

![Create Event Grid System
Topic](Screenshots/5a%20Create%20an%20event%20grid%20system%20topic.png)

![Create Event Grid
Subscription](Screenshots/5a.2%20Create%20event%20subscription%20in%20the%20suystem%20topic.png)

![Event Subscription
Configuration](Screenshots/5a.3%20Event%20Subscription%20configs.png)

### Step 6: Environment Variables and Permissions

![Configure Function App Subscription
ID](Screenshots/6a%20Add%20Subsription%20Id%20env%20to%20the%20functionapp.png)

![Configure Resource Group Role
Assignment](Screenshots/6a.2%20Add%20role%20assignment%20to%20the%20resource%20group.png)

### Step 7: Automated CI/CD Demonstration

![Push Application Changes to
GitHub](Screenshots/7a%20Make%20code%20changes%20and%20push%20to%20github.png)

![Updated Application After Automated
Deployment](Screenshots/7a.2%20Changes%20are%20shown%20in%20the%20app.%20this%20shows%20CI-CD.png)

## Final Result

The project successfully demonstrates an event-driven CI/CD pipeline on
Microsoft Azure.

A simple GitHub push initiates the complete automated deployment
process:

**GitHub → GitHub Actions → Azure Container Registry → Azure Event Grid
→ Azure Function App → Azure Container Apps**

The updated Docker image is automatically deployed to the existing Azure
Container App without requiring a manual image update or redeployment.

## Key Learning Outcomes

-   Implementing CI/CD pipelines using GitHub Actions.
-   Building and publishing Docker images to Azure Container Registry.
-   Configuring Azure authentication using federated credentials (OIDC).
-   Implementing event-driven automation using Azure Event Grid.
-   Developing and publishing Azure Functions.
-   Managing Azure resources using Managed Identity and RBAC.
-   Configuring permissions for automated infrastructure operations.
-   Automating container deployments to Azure Container Apps.
-   Integrating multiple Azure services into an end-to-end deployment
    architecture.
