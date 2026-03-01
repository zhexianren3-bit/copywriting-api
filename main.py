"""
热门文案 API - 获取短视频热门文案
"""
from fastapi import FastAPI
import random

app = FastAPI(title="热门文案API", version="1.0.0")

@app.get("/")
def root():
    return {"message": "热门文案API"}

@app.get("/hot")
def hot_copywriting():
    """热门文案"""
    list = [
        "今天又是元气满满的一天！",
        "这个真的绝了，推荐给所有姐妹！",
        "学会了这一点，你也能月入过万",
        "再也不熬夜了，皮肤状态好到爆炸",
    ]
    return {"success": True, "data": [{"content": random.choice(list)}]}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
