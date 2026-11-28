"""Dependencias reutilizables para inyección en las rutas HTTP.

FastAPI resuelve estas funciones automáticamente. En las pruebas se pueden
sustituir mediante ``app.dependency_overrides``.
"""
from typing import Annotated

from fastapi import Depends

from server.config import Settings, get_settings
from server.services.text_generation import TextGeneratorService
from server.services.ollama import OllamaClient

SettingsDep = Annotated[Settings, Depends(get_settings)]
"""Alias de tipo para inyectar la configuración del servicio."""


def get_ollama_client(settings: SettingsDep) -> OllamaClient:
    """Construye un cliente de Ollama con la configuración actual.

    :param settings: Configuración inyectada por FastAPI.
    :type settings: server.config.Settings
    :returns: Cliente listo para generar texto.
    :rtype: server.services.ollama.OllamaClient
    """
    return OllamaClient(settings)


OllamaClientDep = Annotated[OllamaClient, Depends(get_ollama_client)]
"""Alias de tipo para inyectar el cliente de Ollama en una ruta."""


def get_text_generation_service(client: OllamaClientDep) -> TextGeneratorService:
    """Construye el servicio de dominio con el cliente inyectado.

    :param client: Cliente de Ollama inyectado por FastAPI.
    :type client: server.services.ollama.OllamaClient
    :returns: Servicio listo para atender la petición.
    :rtype: server.services.text_generation.TextGeneratorService
    """
    return TextGeneratorService(client)


TextGeneratorServiceDep = Annotated[TextGeneratorService, Depends(get_text_generation_service)]
"""Alias de tipo para inyectar el servicio de dominio en una ruta."""
