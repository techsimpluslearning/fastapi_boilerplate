from fastapi import FastAPI
from router.user import router as userRouter
from router.qna import router as qnaRouter

app = FastAPI()

app.include_router(userRouter)
app.include_router(qnaRouter)