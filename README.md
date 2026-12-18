# Azure Event-Driven CI/CD Deployment

## Project Overview

This project demonstrates an automated, event-driven CI/CD pipeline using Microsoft Azure, GitHub Actions, Docker, and Azure Container Apps.

Whenever code changes are pushed to the GitHub repository, GitHub Actions automatically builds a Docker image and pushes it to Azure Container Registry (ACR). Azure Event Grid detects the new image and triggers an Azure Function App, which automatically updates the existing Azure Container App with the latest image.

The deployment process is automated, eliminating the need to manually update the container image or redeploy the application.

## Architecture Diagram

![Azure Event-Driven CI/CD Architecture](Screenshots/1%20azure-cicd-architecture.svg)

The architecture illustrates the complete automated deployment workflow, from a GitHub push to the deployment of an updated container image in Azure Container Apps.

## Technologies Used

- Microsoft Azure
- Azure Container Registry (ACR)
- Azure Container Apps
- Azure Functions
- Azure Event Grid
- GitHub Actions
- Docker
- Azure App Registrations
- Federated Credentials (OIDC)
- Azure Managed Identity
- Azure Role-Based Access Control (RBAC)

## Deployment Workflow

1. **Azure Container Registry and GitHub Actions setup**
   - Create an Azure Container Registry.
   - Register an application in Azure App Registrations.
   - Configure GitHub repository authentication using federated credentials.
   - Add the required GitHub repository secrets.
   - Assign the `AcrPush` role to the application.
   - Configure GitHub Actions to build and push Docker images to ACR.
   - Verify that the container image is successfully published to ACR.

2. **Azure Function App setup**
   - Create an Azure Function App using the Premium hosting plan.
   - Configure the Function App.
   - Enable its system-assigned managed identity.

3. **Configure RBAC permissions**
   - Assign the `Container Apps Contributor` role to the Function App's managed identity.
   - Configure the required RBAC permissions to allow the Function App to update the target Azure Container App.

4. **Deploy the Function code**
   - Publish the Azure Function code to the Function App.
   - Verify that the deployment completes successfully.

5. **Configure Azure Event Grid**
   - Create an Event Grid system topic for Azure Container Registry.
   - Create an event subscription.
   - Configure the subscription to trigger the Azure Function App when a new container image is pushed.

6. **Configure environment variables and permissions**
   - Add the Azure Subscription ID to the Function App's environment variables.
   - Configure the required resource-group-level role assignment for the Function App's managed identity.

7. **Test automated CI/CD**
   - Make changes to the application code and push them to GitHub.
   - GitHub Actions builds and pushes the updated Docker image to ACR.
   - Event Grid detects the new image and triggers the Azure Function App.
   - The Function App updates the existing Azure Container App.
   - Verify that the latest application changes are visible in the deployed application.

## Screenshots and Implementation

The screenshots below document each stage of the implementation, including the Azure infrastructure, identity and access configuration, GitHub Actions workflow, event subscription, and final automated deployment.

All screenshots are stored in the `Screenshots` directory at the root of this repository. The image captions correspond to the screenshot filenames, with the file extension omitted for readability.

### Step 1: Azure Container Registry and GitHub Actions

#### 1a — Create an ACR

![1a Create an ACR](Screenshots/1a%20Create%20an%20ACR.png)

#### 1b — Create an application in Azure App Registrations

![1b Create an application in the Azure App Registrations](Screenshots/1b%20Create%20an%20application%20in%20the%20Azure%20App%20Registrations.png)

#### 1b.2 — Copy the two secret values highlighted in orange

![1b.2 Copy the two secrets values highlighted by orange mark](Screenshots/1b.2%20Copy%20the%20two%20secrets%20values%20ad%20highlightd%20by%20orange%20mark.png)

#### 1b.3 — Add repository secrets

![1b.3 Add Repository secrets](Screenshots/1b.3%20Add%20Repository%20secrets.png)

#### 1c.1 — Add GitHub credentials to Azure App Registrations

![1c.1 We then add the github creds to the Azure App Registrations](Screenshots/1c.1%20We%20then%20add%20the%20github%20creds%20to%20the%20Azure%20App%20Registrations.png)

#### 1c.2 — Find the organization and repository IDs

![1c.2 Find Organization and Repo ID](Screenshots/1c.2%20Find%20Organization%20and%20Repo%20ID.png)

#### 1c.3 — Add federated credentials in Azure App Registrations

![1c.3 Adding github creds in the Azure App Registrations](Screenshots/1c.3%20Adding%20github%20creds%20in%20the%20Azure%20App%20Registrations.png)

#### 1c.4 — Add role assignments in the ACR IAM

![1c.4 Add role assignments in the ACR IAM](Screenshots/1c.4%20Add%20role%20assignments%20in%20the%20ACR's%20IAM.png)

#### 1c.5 — Add the AcrPush role assignment

![1c.5 Adding Acr Push role assignment](Screenshots/1c.5%20Adding%20Acr%20Push%20role%20assignment.png)

#### 1c.6 — Select access level and members

![1c.6 Select access to and members](Screenshots/1c.6%20select%20access%20to%20and%20members.png)

#### 1d — Push code changes to GitHub

![1d Push the code changes to the github](Screenshots/1d%20Push%20the%20code%20changes%20to%20the%20github.png)

#### 1d.2 — GitHub Actions workflow completed

![1d.2 GitActions has been completed](Screenshots/1d.2%20GitActions%20has%20been%20completed.png)

#### 1d.3 — Image pushed to Azure Container Registry

![1d.3 Image has been pushed to the ACR](Screenshots/1d.3%20Image%20has%20been%20pushed%20to%20the%20ACR.png)

### Step 2: Azure Function App

#### 2a — Create a Premium Function App

![2a Create a Premiums FunctionApp](Screenshots/2a%20Create%20a%20Premiums%20FunctionApp.png)

#### 2a.2 — Configure the Function App

![2a.2 Function App Configs](Screenshots/2a.2%20Function%20App%20Configs.png)

#### 2a.3 — Enable system-assigned managed identity

![2a.3 Turn on system assigned status for functionAPP](Screenshots/2a.3%20turn%20on%20system%20assigned%20status%20for%20functionAPP.png)

### Step 3: Configure RBAC Permissions

#### 3a — Add the Function App role assignment to the Container App

![3a Add role assignment of function app to the container app](Screenshots/3a%20Add%20role%20assignment%20of%20function%20app%20to%20the%20container%20app.png)

#### 3a.2 — Assign the Container Apps Contributor role

![3a.2 Adding container apps contributer role](Screenshots/3a.2%20adding%20container%20apps%20contributer%20role.png)

#### 3a.3 — Select the Function App as a member

![3a.3 Selecting functionapp for the members portion](Screenshots/3a.3%20selecting%20functionapp%20for%20the%20members%20portion.png)

### Step 4: Publish Azure Function Code

#### 4a — Publish the code to the Function App

![4a Publishing the code to the functionApp](Screenshots/4a%20Publishing%20the%20code%20to%20the%20functionApp.png)

#### 4b — Confirm that the code was published

![4b Code published](Screenshots/4b%20Code%20published.png)

### Step 5: Configure Azure Event Grid

#### 5a — Create an Event Grid system topic

![5a Create an event grid system topic](Screenshots/5a%20Create%20an%20event%20grid%20system%20topic.png)

#### 5a.2 — Create an event subscription in the system topic

![5a.2 Create event subscription in the system topic](Screenshots/5a.2%20Create%20event%20subscription%20in%20the%20system%20topic.png)

#### 5a.3 — Configure the event subscription

![5a.3 Event Subscription configs](Screenshots/5a.3%20Event%20Subscription%20configs.png)

### Step 6: Environment Variables and Permissions

#### 6a — Add the Subscription ID environment variable to the Function App

![6a Add Subscription Id env to the functionapp](Screenshots/6a%20Add%20Subsription%20Id%20env%20to%20the%20functionapp.png)

#### 6a.2 — Add the role assignment to the resource group

![6a.2 Add role assignment to the resource group](Screenshots/6a.2%20Add%20role%20assignment%20to%20the%20resource%20group.png)

### Step 7: Automated CI/CD Demonstration

#### 7a — Make code changes and push to GitHub

![7a Make code changes and push to github](Screenshots/7a%20Make%20code%20changes%20and%20push%20to%20github.png)

#### 7a.2 — Verify the changes in the deployed application

![7a.2 Changes are shown in the app this shows CI-CD](Screenshots/7a.2%20Changes%20are%20shown%20in%20the%20app.%20this%20shows%20CI-CD.png)

## Final Result

The project successfully demonstrates an event-driven CI/CD pipeline on Microsoft Azure.

A simple GitHub push initiates the complete automated deployment process:

**GitHub → GitHub Actions → Azure Container Registry → Azure Event Grid → Azure Function App → Azure Container Apps**

The updated Docker image is automatically deployed to the existing Azure Container App without requiring a manual image update or redeployment.

## Key Learning Outcomes

- Implementing CI/CD pipelines using GitHub Actions.
- Building and publishing Docker images to Azure Container Registry.
- Configuring Azure authentication using federated credentials (OIDC).
- Implementing event-driven automation using Azure Event Grid.
- Developing and publishing Azure Functions.
- Managing Azure resources using Managed Identity and RBAC.
- Configuring permissions for automated infrastructure operations.
- Automating container deployments to Azure Container Apps.
- Integrating multiple Azure services into an end-to-end deployment architecture.
