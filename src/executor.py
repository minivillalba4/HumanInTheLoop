from agent_framework import (
    AgentExecutorRequest,
    AgentExecutorResponse,
    Executor,
    Message,
    WorkflowContext,
    handler,
    response_handler
)
from schema import Correo,Satisfecho

class CrearCorreo(Executor):
    @handler
    async def crear_correo(self,correo:Correo,ctx:WorkflowContext[AgentExecutorRequest]):
        prompt=f"""crea un correo de respuesta a este correo {correo.correo_a_responder}. El usuario te ha dado
        las siguientes indicaciones basicas de respuesta {correo.input_usuario}. El tono del correo debe ser {correo.tono}"""
        if correo.feedback:
            prompt += f"\n\nCorrección del usuario a tener en cuenta: {correo.feedback}"
        await ctx.send_message(AgentExecutorRequest(messages=[Message(
            role="user",contents=[prompt])
            ]))

class Satisfaccion(Executor):
    @handler
    async def solicitar_revision_humana(self,response:AgentExecutorResponse,ctx:WorkflowContext):
        correo=response.agent_response.value
        await ctx.request_info(correo,Satisfecho)

    @response_handler
    async def procesar_revision_humana(self,correo:Correo,satisfecho:Satisfecho ,ctx:WorkflowContext[Correo,Correo]):
        if satisfecho.satisfaccion:
            await ctx.yield_output(correo)
        else:
            correo.feedback=satisfecho.feedback
            await ctx.send_message(correo)
