"""Modelos de respuesta del servicio AI Text Generator."""
from pydantic import BaseModel, Field


class TextResponse(BaseModel):
    """Respuesta del endpoint principal."""

    text: str = Field(..., description="Texto generado por el modelo.")
