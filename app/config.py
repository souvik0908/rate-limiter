import os
from dotenv import load_dotenv
load_dotenv()

class Settings:
    REDIS_HOST: str = os.getenv("REDIS_HOST", "localhost")
    REDIS_PORT: int=os.getenv("REDIS_PORT",6379)
    REDIS_DB: int= os.getenv("REDIS_DB",0)
    RATE_LIMIT_REQUESTS: int = os.getenv("RATE_LIMIT_REQUESTS", 100)
    RATE_LIMIT_WINDOW_SECONDS: int = os.getenv("RATE_LIMIT_WINDOW_SECONDS", 60)
    
settings = Settings()