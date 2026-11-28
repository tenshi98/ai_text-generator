"""Rutas HTTP del servicio AI Text Generator.

Expone la página de inicio y el endpoint ``/generate/``. La comunicación
con Ollama se delega en :class:`server.services.text_generation.TextGeneratorService`,
inyectado por FastAPI.
"""
import logging
from typing import Annotated

from fastapi import APIRouter, Form, HTTPException
from fastapi.responses import FileResponse

from server.config import get_settings
from server.dependencies import TextGeneratorServiceDep
from server.schemas.responses import TextResponse
from server.services.ollama import OllamaRequestError, OllamaResponseError

logger = logging.getLogger(__name__)

router = APIRouter()
"""Enrutador con los endpoints públicos del servicio."""


@router.get("/", response_class=FileResponse, summary="Sirve la interfaz web")
def serve_homepage() -> FileResponse:
    """Devuelve el archivo ``static/index.html``.

    :returns: Respuesta con el HTML de la aplicación.
    :rtype: fastapi.responses.FileResponse
    """
    settings = get_settings()
    return FileResponse(settings.static_dir / "index.html")


@router.post("/generate/", response_model=TextResponse, summary="Genera texto a partir de un prompt")
def generate_text(
    service: TextGeneratorServiceDep,
    prompt: Annotated[str, Form(description="Tema o instrucción para el modelo.")],
    word_limit: Annotated[int, Form(ge=50, le=500, description="Número aproximado de palabras que debe generar el modelo.")] = 100,
    language: Annotated[str, Form(description="Idioma en el que se generará el texto.")] = "English",
) -> TextResponse:
    """Genera texto a partir de un prompt.

    :param service: Servicio de dominio inyectado por FastAPI.
    :returns: Resultado generado por el modelo.
    :rtype: server.schemas.responses.TextResponse
    :raises fastapi.HTTPException: ``500`` si la comunicación con Ollama falla.
    """
    try:
        result = service.generate(prompt, word_limit, language)
    except OllamaRequestError as exc:
        logger.error("Fallo al contactar con Ollama: %s", exc)
        raise HTTPException(
            status_code=500,
            detail=f"Request to Ollama failed: {exc}",
        ) from exc
    except OllamaResponseError as exc:
        logger.error("Respuesta inválida de Ollama: %s", exc)
        raise HTTPException(status_code=500, detail=str(exc)) from exc

    return TextResponse(text=result)
