import asyncio
from agent_framework import WorkflowBuilder
from executor import CrearCorreo, Satisfaccion
from agents import generador_correos
from schema import Correo, Satisfecho
from client import close_resources


async def main():
    crear=CrearCorreo("crear-correo")
    revisar=Satisfaccion(id="revisar-correo")

    workflow=(
        WorkflowBuilder(start_executor=crear)
        .add_edge(crear,generador_correos)
        .add_edge(generador_correos,revisar)
        .add_edge(revisar,crear)
        .build()
        )