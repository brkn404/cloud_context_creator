#!/usr/bin/env python3
"""
ABACUS Client Interface
Simple interface for querying local models through ABACUS
"""
import asyncio
import logging
import subprocess
import json
import os
from typing import Dict, Any, Optional
from pathlib import Path

logger = logging.getLogger(__name__)

class ABACUSClient:
    """Client for interacting with ABACUS local models"""
    
    def __init__(self, abacus_path: Optional[str] = None):
        """
        Initialize ABACUS client
        
        Args:
            abacus_path: Path to ABACUS executable, defaults to environment variable
        """
        self.abacus_path = abacus_path or os.getenv("ABACUS_PATH", "abacus")
        self.models_config = self._load_models_config()
    
    def _load_models_config(self) -> Dict[str, Any]:
        """Load models configuration from environment or default paths"""
        return {
            "gpt_oss": {
                "name": "GPT-OSS-20B",
                "path": os.getenv("GPT_OSS_PATH", "/Volumes/evo4TB/kit/KIT-AI/models/gpt-oss-20b.gguf"),
                "gpu_layers": int(os.getenv("GPT_OSS_GPU_LAYERS", "35")),
                "context_length": 8192,
                "temperature": 0.7
            },
            "dolphin_mistral": {
                "name": "Dolphin-Mistral",
                "path": os.getenv("DOLPHIN_MISTRAL_PATH", "/Volumes/evo4TB/kit/KIT-AI/models/dolphin-mistral.gguf"),
                "gpu_layers": int(os.getenv("DOLPHIN_MISTRAL_GPU_LAYERS", "20")),
                "context_length": 4096,
                "temperature": 0.8
            },
            "llama3": {
                "name": "Llama3",
                "path": os.getenv("LLAMA3_PATH", "/Volumes/evo4TB/kit/KIT-AI/models/llama3.gguf"),
                "gpu_layers": int(os.getenv("LLAMA3_GPU_LAYERS", "25")),
                "context_length": 8192,
                "temperature": 0.6
            }
        }
    
    async def query_model(self, model_id: str, prompt: str, 
                         context: Optional[str] = None, 
                         max_tokens: int = 2048) -> str:
        """
        Query a local model through ABACUS
        
        Args:
            model_id: ID of the model to use
            prompt: The prompt to send to the model
            context: Optional context to include
            max_tokens: Maximum tokens to generate
            
        Returns:
            Model response as string
        """
        if model_id not in self.models_config:
            raise ValueError(f"Unknown model ID: {model_id}")
        
        model_config = self.models_config[model_id]
        
        # Prepare the full prompt with context
        full_prompt = self._prepare_prompt(prompt, context)
        
        try:
            # Call ABACUS with the model
            response = await self._call_abacus_model(
                model_config, full_prompt, max_tokens
            )
            return response
            
        except Exception as e:
            logger.error(f"Failed to query model {model_id}: {e}")
            raise
    
    def _prepare_prompt(self, prompt: str, context: Optional[str] = None) -> str:
        """Prepare the full prompt with context"""
        if context:
            return f"Context: {context}\n\nPrompt: {prompt}\n\nResponse:"
        return f"Prompt: {prompt}\n\nResponse:"
    
    async def _call_abacus_model(self, model_config: Dict[str, Any], 
                                prompt: str, max_tokens: int) -> str:
        """
        Call ABACUS model with the given configuration
        
        This is a placeholder implementation - you'll need to adapt this
        to your actual ABACUS setup and command-line interface
        """
        
        # Example ABACUS command structure (adapt to your actual setup)
        cmd = [
            self.abacus_path,
            "infer",
            "--model", model_config["path"],
            "--prompt", prompt,
            "--max-tokens", str(max_tokens),
            "--temperature", str(model_config["temperature"]),
            "--gpu-layers", str(model_config["gpu_layers"])
        ]
        
        try:
            # Run ABACUS command
            process = await asyncio.create_subprocess_exec(
                *cmd,
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.PIPE
            )
            
            stdout, stderr = await process.communicate()
            
            if process.returncode == 0:
                return stdout.decode().strip()
            else:
                error_msg = stderr.decode().strip()
                raise RuntimeError(f"ABACUS failed: {error_msg}")
                
        except Exception as e:
            logger.error(f"Failed to execute ABACUS command: {e}")
            raise
    
    async def list_models(self) -> Dict[str, Any]:
        """List available models and their configurations"""
        return {
            model_id: {
                "name": config["name"],
                "path": config["path"],
                "exists": Path(config["path"]).exists(),
                "gpu_layers": config["gpu_layers"],
                "context_length": config["context_length"]
            }
            for model_id, config in self.models_config.items()
        }
    
    async def test_model(self, model_id: str) -> Dict[str, Any]:
        """Test if a model is working correctly"""
        try:
            test_prompt = "Please respond with 'Model is working correctly' and nothing else."
            response = await self.query_model(model_id, test_prompt, max_tokens=50)
            
            return {
                "status": "working",
                "response": response,
                "model_id": model_id
            }
            
        except Exception as e:
            return {
                "status": "failed",
                "error": str(e),
                "model_id": model_id
            }
    
    async def batch_query(self, model_id: str, prompts: list, 
                         max_tokens: int = 1024) -> list:
        """
        Query a model with multiple prompts in batch
        
        Args:
            model_id: ID of the model to use
            prompts: List of prompts to process
            max_tokens: Maximum tokens per response
            
        Returns:
            List of responses
        """
        responses = []
        
        for i, prompt in enumerate(prompts):
            try:
                response = await self.query_model(model_id, prompt, max_tokens=max_tokens)
                responses.append({
                    "prompt_index": i,
                    "prompt": prompt,
                    "response": response,
                    "status": "success"
                })
            except Exception as e:
                responses.append({
                    "prompt_index": i,
                    "prompt": prompt,
                    "error": str(e),
                    "status": "failed"
                })
        
        return responses

# Example usage and testing
async def test_abacus_client():
    """Test the ABACUS client"""
    client = ABACUSClient()
    
    # List available models
    models = await client.list_models()
    print("Available models:")
    for model_id, config in models.items():
        status = "✅" if config["exists"] else "❌"
        print(f"{status} {config['name']}: {config['path']}")
    
    # Test a model if available
    for model_id, config in models.items():
        if config["exists"]:
            print(f"\nTesting {config['name']}...")
            test_result = await client.test_model(model_id)
            print(f"Status: {test_result['status']}")
            if test_result['status'] == 'working':
                print(f"Response: {test_result['response']}")
            else:
                print(f"Error: {test_result['error']}")
            break

if __name__ == "__main__":
    asyncio.run(test_abacus_client())
