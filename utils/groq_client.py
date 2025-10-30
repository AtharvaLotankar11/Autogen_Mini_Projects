"""
Custom Groq model client for Autogen
"""
import os
from typing import Any, Dict, List, Optional, Sequence, Union
from autogen_core.models import (
    ChatCompletionClient,
    LLMMessage,
    UserMessage,
    AssistantMessage,
    SystemMessage,
    CreateResult,
    RequestUsage,
)
import groq


class GroqChatCompletionClient(ChatCompletionClient):
    """A simple Groq chat completion client for Autogen."""
    
    def __init__(self, model: str, api_key: Optional[str] = None):
        self._model = model
        self._client = groq.Groq(api_key=api_key or os.getenv("AUTOGEN_API_KEY"))
        self._total_usage = RequestUsage(prompt_tokens=0, completion_tokens=0)
    
    async def create(
        self,
        messages: Sequence[LLMMessage],
        **kwargs: Any,
    ) -> CreateResult:
        """Create a chat completion using Groq API."""
        
        # Convert autogen messages to Groq format
        groq_messages = []
        for msg in messages:
            if isinstance(msg, UserMessage):
                groq_messages.append({"role": "user", "content": msg.content})
            elif isinstance(msg, AssistantMessage):
                groq_messages.append({"role": "assistant", "content": msg.content})
            elif isinstance(msg, SystemMessage):
                groq_messages.append({"role": "system", "content": msg.content})
        
        try:
            # Filter out autogen-specific kwargs that Groq doesn't understand
            filtered_kwargs = {k: v for k, v in kwargs.items() 
                             if k not in ['cancellation_token', 'json_output', 'extra_create_args']}
            
            # Make the API call
            response = self._client.chat.completions.create(
                model=self._model,
                messages=groq_messages,
                **filtered_kwargs
            )
            
            # Convert response back to autogen format
            content = response.choices[0].message.content or ""
            
            # Update usage tracking
            usage = RequestUsage(
                prompt_tokens=response.usage.prompt_tokens if response.usage else 0,
                completion_tokens=response.usage.completion_tokens if response.usage else 0,
            )
            
            self._total_usage = RequestUsage(
                prompt_tokens=self._total_usage.prompt_tokens + usage.prompt_tokens,
                completion_tokens=self._total_usage.completion_tokens + usage.completion_tokens,
            )
            
            return CreateResult(
                content=content,
                usage=usage,
                finish_reason=response.choices[0].finish_reason,
                cached=False,
                logprobs=None,
                thought=None,
            )
            
        except Exception as e:
            raise RuntimeError(f"Groq API error: {e}")
    
    async def create_stream(self, messages: Sequence[LLMMessage], **kwargs: Any):
        """Streaming not implemented."""
        raise NotImplementedError("Streaming not implemented")
    
    @property
    def model_info(self):
        """Return model info."""
        from autogen_core.models import ModelInfo, ModelFamily
        return {
            "vision": False,
            "function_calling": False,
            "json_output": True,
            "family": ModelFamily.ANY,
            "structured_output": True,
            "multiple_system_messages": False,
        }
    
    @property
    def actual_usage(self) -> RequestUsage:
        """Return actual usage."""
        return self._total_usage
    
    @property
    def total_usage(self) -> RequestUsage:
        """Return total usage."""
        return self._total_usage
    
    async def close(self) -> None:
        """Close the client."""
        pass
    
    @property
    def capabilities(self):
        """Return capabilities."""
        from autogen_core.models import ModelCapabilities
        return ModelCapabilities(
            vision=False,
            function_calling=False,
            json_output=True,
        )
    
    def count_tokens(self, messages: Sequence[LLMMessage]) -> int:
        """Count tokens (approximation)."""
        total = 0
        for msg in messages:
            if hasattr(msg, 'content'):
                total += len(str(msg.content).split()) * 1.3  # Rough approximation
        return int(total)
    
    def remaining_tokens(self, messages: Sequence[LLMMessage]) -> int:
        """Return remaining tokens."""
        used = self.count_tokens(messages)
        return max(0, 4096 - used)  # Assuming 4k context window