from pydantic import BaseModel
from pydantic_settings import BaseSettings
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DB_PATH = BASE_DIR / 'db.sqlite3'

class DBSetting(BaseModel):
    url: str = f"sqlite+aiosqlite:///{DB_PATH}"
    echo: bool = True
    pool_size: int = 15
    max_overflow: int = 5
    
class ApiV1Prefix(BaseModel):
    login: str = "/auth/access_token"
    registration: str = "/auth/register"
    verify: str = "/auth/verify"
    reset_password: str = "/auth/reset_password"
    users: str = "/users"
    todo: str = "/task"
    
class RunApp(BaseModel):
    host: str = "0.0.0.0"
    port: int = 8000
    
class AuthSetting(BaseModel):
    private_key: str = BASE_DIR / "certs" / "private_key.pem"

class Settings(BaseSettings):
    
    run: RunApp = RunApp()
    prefix: ApiV1Prefix = ApiV1Prefix()
    auth: AuthSetting = AuthSetting()
    db: DBSetting = DBSetting()
    
settings = Settings()