import os
from typing import Optional

from .logger import setup_logger

logger = setup_logger(__name__)


class LLMClient:
    
    def __init__(self, provider: str = 'openai'):
        self.provider = provider
        self.api_key = self._get_api_key()
        self.client = self._initialize_client()
        
    def _get_api_key(self) -> Optional[str]:
        if self.provider == 'openai':
            return os.getenv('OPENAI_API_KEY')
        elif self.provider == 'anthropic':
            return os.getenv('ANTHROPIC_API_KEY')
        return None
    
    def _initialize_client(self):
        try:
            if self.provider == 'openai' and self.api_key:
                import openai
                openai.api_key = self.api_key
                return openai
            elif self.provider == 'anthropic' and self.api_key:
                import anthropic
                return anthropic.Anthropic(api_key=self.api_key)
        except ImportError as e:
            logger.warning(f"Could not import {self.provider} library: {e}")
        except Exception as e:
            logger.warning(f"Could not initialize {self.provider} client: {e}")
        
        return None
    
    def generate(self, prompt: str, max_tokens: int = 500, temperature: float = 0.7) -> str:
        if not self.client:
            logger.warning("LLM client not initialized, using fallback")
            return self._fallback_response(prompt)
        
        try:
            if self.provider == 'openai':
                response = self.client.ChatCompletion.create(
                    model="gpt-4",
                    messages=[{"role": "user", "content": prompt}],
                    max_tokens=max_tokens,
                    temperature=temperature
                )
                return response.choices[0].message.content
            
            elif self.provider == 'anthropic':
                response = self.client.messages.create(
                    model="claude-3-sonnet-20240229",
                    max_tokens=max_tokens,
                    temperature=temperature,
                    messages=[{"role": "user", "content": prompt}]
                )
                return response.content[0].text
        
        except Exception as e:
            logger.error(f"Error generating with LLM: {e}")
            return self._fallback_response(prompt)
    
    def _fallback_response(self, prompt: str) -> str:
        return "LLM analysis unavailable. Using rule-based analysis."
