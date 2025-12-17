from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# 允许前端访问
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # Vue 默认端口
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "欢迎使用 FastAPI!"}

@app.get("/api/data")
def get_data():
    return {"data": ["兔子干妈","越越干妈", "记者妈妈", "胖子爸爸", "卷王外婆"]}