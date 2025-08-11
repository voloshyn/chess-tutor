import os
import ollama
import openai
from typing import Optional


class LLM:
    def __init__(
        self,
        provider: str,
        model: str,
        api_key: Optional[str] = None,
        temperature: float = 0.7,
        base_url: Optional[str] = None,
    ):
        self.provider = provider.lower()
        self.model = model
        self.temperature = temperature

        if self.provider == "openai":
            self._init_openai(api_key)
        elif self.provider == "ollama":
            self._init_ollama(base_url or "http://localhost:11434")
        else:
            raise ValueError(
                f"Unsupported provider: {provider}. Use 'openai' or 'ollama'"
            )

    def _init_openai(self, api_key: Optional[str]):
        try:

            self.api = openai.OpenAI(api_key=api_key or os.getenv("OPENAI_API_KEY"))
        except ImportError:
            raise ImportError("OpenAI library not installed. Run: pip install openai")
        except Exception as e:
            raise ValueError(f"Failed to initialize OpenAI: {e}")

    def _init_ollama(self, base_url: str):
        try:
            self.api = ollama.Client(host=base_url)
        except ImportError:
            raise ImportError("Ollama library not installed. Run: pip install ollama")
        except Exception as e:
            raise ValueError(f"Failed to initialize Ollama: {e}")

    def query(self, system: str, user_prompt: str) -> str:
        if self.provider == "openai":
            return self._query_openai(system, user_prompt)
        elif self.provider == "ollama":
            return self._query_ollama(system, user_prompt)

    def _query_openai(self, system: str, user_prompt: str) -> str:
        try:
            response = self.api.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system},
                    {"role": "user", "content": user_prompt},
                ],
                temperature=self.temperature,
            )
            return response.choices[0].message.content
        except Exception as e:
            raise RuntimeError(f"OpenAI query failed: {e}")

    def _query_ollama(self, system: str, user_prompt: str) -> str:
        try:
            response = self.api.chat(
                model=self.model,
                messages=[
                    {"role": "system", "content": system},
                    {"role": "user", "content": user_prompt},
                ],
                options={"temperature": self.temperature},
            )
            return response["message"]["content"]
        except Exception as e:
            raise RuntimeError(f"Ollama query failed: {e}")


def create_openai(
    model: str = "gpt-4", api_key: Optional[str] = None, temperature: float = 0.7
) -> LLM:
    # Use provided API key or environment variable
    if api_key is None:
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise ValueError("OpenAI API key not provided. Set OPENAI_API_KEY environment variable or pass api_key parameter.")
    return LLM("openai", model, api_key, temperature)


def create_ollama(
    model: str = "qwen3", base_url: Optional[str] = None, temperature: float = 0.7
) -> LLM:
    return LLM("ollama", model, temperature=temperature, base_url=base_url)
