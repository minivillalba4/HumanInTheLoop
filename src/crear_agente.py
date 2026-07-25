from typing import Any
from agent_framework import Agent
from agent_framework.openai import OpenAIChatOptions
from client import client,credential


def create_agent (
        agent_name:str,
        agent_instructions:str,
        tools=None,
        response_format=None
):
    opciones= OpenAIChatOptions[Any](response_format=response_format) if response_format else None
    return Agent(
        client=client,
        name=agent_name,
        instructions=agent_instructions,
        tools=tools,
        default_options=opciones
    )