from agent_framework.foundry import FoundryChatClient
from azure.identity.aio import AzureCliCredential
from config import settings


credential=AzureCliCredential()

client=FoundryChatClient(
    project_endpoint=settings.foundry_project_endpoint,
    model=settings.model_name,
    credential=credential
)


async def close_resources():
    await client.project_client.close()
    await credential.close()