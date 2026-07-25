from crear_agente import create_agent
from schema import Correo,Satisfecho
generador_correos=create_agent(agent_name="Generar-correo",
             agent_instructions="""Genera una respuesta cordial al correo que ha recibido el usuario en base a un input muy breve y poco detallado""",
             tools=None,
             response_format=Correo)
