"""
AEGIS Configuration Module
Configuration loading and management.
"""

import os
from dataclasses import dataclass, field
from typing import Dict, List, Optional
from pathlib import Path

import yaml


@dataclass
class ModelConfig:
    """Model configuration."""
    provider: str = "xiaomi-mimo"
    name: str = "mimo-v2.5-pro"
    api_key: str = ""
    base_url: str = "https://platform.xiaomimimo.com/v1"
    max_tokens: int = 4096
    temperature: float = 0.7


@dataclass
class AgentConfig:
    """Agent-specific configuration."""
    model: str = "mimo-v2.5-lite"
    max_concurrent: int = 3
    timeout: int = 300
    max_retries: int = 3
    backoff_multiplier: float = 2.0


@dataclass
class ToolConfig:
    """Tool configuration."""
    terminal: bool = True
    browser: bool = True
    file_system: bool = True
    git: bool = True
    database: bool = True
    http: bool = True


@dataclass
class Config:
    """Main AEGIS configuration."""
    # Model settings
    orchestrator_model: str = "mimo-v2.5-pro"
    code_agent_model: str = "mimo-v2.5-lite"
    security_agent_model: str = "mimo-v2.5-pro"
    research_agent_model: str = "mimo-v2.5-lite"
    data_agent_model: str = "mimo-v2.5-lite"
    
    # API settings
    api_key: str = ""
    api_base_url: str = "https://platform.xiaomimimo.com/v1"
    
    # Agent settings
    max_concurrent_agents: int = 3
    agent_timeout: int = 300
    max_retries: int = 3
    backoff_multiplier: float = 2.0
    
    # Tool settings
    enable_terminal: bool = True
    enable_browser: bool = True
    enable_file_system: bool = True
    enable_git: bool = True
    enable_database: bool = True
    enable_http: bool = True
    
    # Logging
    verbose: bool = False
    log_file: Optional[str] = None


def load_config(config_path: str = "config.yaml") -> Config:
    """Load configuration from YAML file."""
    config = Config()
    
    if not os.path.exists(config_path):
        return config
    
    try:
        with open(config_path, 'r') as f:
            data = yaml.safe_load(f)
        
        if not data:
            return config
        
        # Load model settings
        if 'models' in data:
            models = data['models']
            config.orchestrator_model = models.get('orchestrator', config.orchestrator_model)
            config.code_agent_model = models.get('code_agent', config.code_agent_model)
            config.security_agent_model = models.get('security_agent', config.security_agent_model)
            config.research_agent_model = models.get('research_agent', config.research_agent_model)
            config.data_agent_model = models.get('data_agent', config.data_agent_model)
        
        # Load API settings
        if 'api' in data:
            api = data['api']
            config.api_key = api.get('key', config.api_key)
            config.api_base_url = api.get('base_url', config.api_base_url)
        
        # Load agent settings
        if 'agents' in data:
            agents = data['agents']
            config.max_concurrent_agents = agents.get('max_concurrent', config.max_concurrent_agents)
            config.agent_timeout = agents.get('timeout', config.agent_timeout)
            config.max_retries = agents.get('max_retries', config.max_retries)
            config.backoff_multiplier = agents.get('backoff_multiplier', config.backoff_multiplier)
        
        # Load tool settings
        if 'tools' in data:
            tools = data['tools']
            config.enable_terminal = tools.get('terminal', config.enable_terminal)
            config.enable_browser = tools.get('browser', config.enable_browser)
            config.enable_file_system = tools.get('file_system', config.enable_file_system)
            config.enable_git = tools.get('git', config.enable_git)
            config.enable_database = tools.get('database', config.enable_database)
            config.enable_http = tools.get('http', config.enable_http)
        
        # Load API key from environment if not in config
        if not config.api_key:
            config.api_key = os.environ.get('MIMO_API_KEY', '')
        
    except Exception as e:
        print(f"Warning: Failed to load config from {config_path}: {e}")
    
    return config
