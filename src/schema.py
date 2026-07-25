from pydantic import BaseModel, Field, model_validator
from typing import Literal

class Correo(BaseModel):
    input_usuario: str = Field(
        description="""
        Input corto y conciso que el usuario proporcionara y que servira como prompt para que la IA genere una respuesta al email
        """
    )
    correo_a_responder:str=Field(description="Correo del cual se debe generas una respuesta con inteligencia artifical mediante un input corto y conciso")
    extension:int=Field(description="Extension de la respuesta generada por IA en numero de palabras")
    tono:Literal["formal","informal"]=Field(description="Tono que se desea en la respuesta generada por IA")
    respuesta_generada: str | None = Field(
        default=None,
        description="El texto final o borrador redactado por la IA para la revisión humana",
    )
    feedback:str|None=Field(description="feedback recibido por el usuario acerca del correo generado que servira para realizar cambios posteriores",
                            default=None)



class Satisfecho(BaseModel):
    satisfaccion:bool = Field(
        description="""Muestra si el usuario está o no satisfecho con la respuesta generada por IA. Es simplemente un valor booleano"""
    )
    feedback:str|None=Field(description="""
    En caso de que el usuario no haya quedado satisfecho con la respuesta generada por la IA al correo electrónico, este campo recogerá el feedback de por qué
    el usuario no ha quedado satisfecho para poder posteriormente aplicar correcciones y áreas de mejora al correo inicial hasta alcanzar la version correcta
    """)

    @model_validator(mode="after")
    def validar_feedback(self):
        if not self.satisfaccion and not self.feedback:
            raise ValueError("Se debe proporcionar un feedback cuando no se está satisfecho")
        else:
            return self