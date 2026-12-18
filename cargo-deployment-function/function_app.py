import azure.functions as func
import logging
import json
import os

from azure.identity import DefaultAzureCredential
from azure.mgmt.appcontainers import ContainerAppsAPIClient

app = func.FunctionApp()

@app.event_grid_trigger(arg_name="event")
def acr_image_pushed(event: func.EventGridEvent):

    logging.info("ACR image push event received!")

    event_data = event.get_json()

    repository = event_data.get("target", {}).get("repository")
    tag = event_data.get("target", {}).get("tag")

    logging.info("Repository: %s", repository)
    logging.info("Image tag: %s", tag)

    if repository != "cargo-backend":
        logging.info("Ignoring unrelated repository: %s", repository)
        return

    if not tag:
        logging.error("No image tag found in event.")
        return

    subscription_id = os.environ["AZURE_SUBSCRIPTION_ID"]
    resource_group = "rg-fastapi-inventory"
    container_app_name = "cargo-backend-container"

    image = f"cargobackendacr.azurecr.io/{repository}:{tag}"

    credential = DefaultAzureCredential()

    client = ContainerAppsAPIClient(
        credential=credential,
        subscription_id=subscription_id
    )

    try:
        container_app = client.container_apps.get(
            resource_group_name=resource_group,
            container_app_name=container_app_name
        )

        container_app.template.containers[0].image = image

        poller = client.container_apps.begin_update(
            resource_group_name=resource_group,
            container_app_name=container_app_name,
            container_app_envelope=container_app
        )

        result = poller.result()

        logging.info("Container App updated successfully!")
        logging.info("New image: %s", image)

    except Exception:
        logging.exception("Container App deployment failed.")
        raise
    finally:
        credential.close()
        client.close()

