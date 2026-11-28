"""Lógica de dominio: Generador de texto asistido por IA local (DeepSeek)."""
from server.services.ollama import OllamaClient


class TextGeneratorService:
    """Servicio que construye el prompt y delega la generación en Ollama."""

    FALLBACK = "No content generated."

    def __init__(self, client: OllamaClient) -> None:
        """Guarda el cliente de Ollama inyectado.

        :param client: Cliente configurado para el modelo local.
        :type client: server.services.ollama.OllamaClient
        """
        self._client = client

    def generate(self, prompt: str, word_limit: int = 100, language: str = "English") -> str:
        """Construye el prompt de dominio y devuelve el texto generado.

        :returns: Respuesta del modelo o el texto de reserva.
        :rtype: str
        """
        full_prompt = (
            f"Write a {language}-language text to Generate a response within "
            f"{word_limit} words:\n\n{prompt}"
        )
        return self._client.generate(full_prompt, self.FALLBACK)
