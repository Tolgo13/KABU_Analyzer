from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.api.routes import router as api_router
from src.core.config import settings

app = FastAPI(
    title=settings.APP_NAME,
    description="株式売買予測マルチエージェントAPI",
    version="1.0.0"
)

# CORS設定 (Reactフロントエンドからのアクセスを許可)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # 開発環境用。本番では適切に設定する
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# APIルーターの登録
app.include_router(api_router, prefix=settings.API_V1_STR)

@app.get("/")
def read_root():
    return {"message": "Welcome to KABU Analyzer API"}

if __name__ == "__main__":
    import uvicorn
    # 開発用サーバー起動設定
    uvicorn.run("src.main:app", host="0.0.0.0", port=8000, reload=True)
