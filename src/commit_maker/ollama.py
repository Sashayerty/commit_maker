# Класс для использования API Ollama
from typing import Optional

import requests
import rich.console

console = rich.console.Console()


class Ollama:
    """Класс для общения с локальными моделями Ollama.
    Написан с помощью requests."""

    def __init__(
        self,
        model: str,
    ):
        """Инициализация класса"""
        self.model = model
        self.url = "http://localhost:11434/api/generate"
        self.headers = {
            "Content-Type": "application/json",
            "Accept": "application/json",
        }

    def message(
        self,
        message: str,
        system: str,
        timeout: Optional[int],
        temperature: float = 0.7,
    ) -> str:
        """Функция сообщения

        Args:
            message (str): Текст сообщения
            system (str): Системный промпт для ИИ
            timeout (int): Таймаут ожидания сообщения
            temperature (float, optional): Температура общения. Defaults to 0.7

        Returns:
            str: Json-ответ/Err
        """
        data = {
            "model": self.model,
            "prompt": message,
            "system": system,
            "options": {
                "temperature": temperature,
            },
            "think": False,
            "stream": False,
        }

        try:
            response = requests.post(
                url=self.url,
                json=data,
                headers=self.headers,
                timeout=timeout,
            )
            response.raise_for_status()  # выбросит ошибку при плохом статусе
            return response.json()["response"]

        except requests.exceptions.RequestException:
            console.print_exception()
        except KeyError:
            console.print_exception()
