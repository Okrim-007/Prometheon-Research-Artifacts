import json
import os
from dataclasses import dataclass
from typing import List

@dataclass
class Config:
    document_dir: str
    index_dir: str
    query_log_path: str


def load_config(config_path: str = 'config.json') -> Config:
    if not os.path.exists(config_path):
        # Provide default config if config file does not exist
        default_config = {
            "document_dir": "documents",
            "index_dir": "indexes",
            "query_log_path": "query_log.txt"
        }
        os.makedirs(default_config["document_dir"], exist_ok=True)
        os.makedirs(default_config["index_dir"], exist_ok=True)
        with open(config_path, 'w', encoding='utf-8') as f:
            json.dump(default_config, f, indent=2)

    with open(config_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    return Config(
        document_dir=data.get('document_dir', 'documents'),
        index_dir=data.get('index_dir', 'indexes'),
        query_log_path=data.get('query_log_path', 'query_log.txt')
    )
