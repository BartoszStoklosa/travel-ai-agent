from dataclasses import dataclass
import os
from dotenv import load_dotenv

@dataclass
class Config:
    OPENAI_API_KEY: str
    MODEL_NAME: str
    MAX_ITERATIONS: int
    ENABLE_LANGFUSE: bool
    USER_ID: str

def load_config():
    load_dotenv()
    return Config(
        OPENAI_API_KEY=os.getenv("OPENAI_API_KEY"),
        MODEL_NAME=os.getenv("MODEL_NAME", "gpt-4o-mini"),
        MAX_ITERATIONS=int(os.getenv("MAX_ITERATIONS", 3)),
        ENABLE_LANGFUSE=os.getenv("ENABLE_LANGFUSE", "false") == "true",
        USER_ID=os.getenv("USER_ID", "user-1")
    )