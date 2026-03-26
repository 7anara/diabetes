import uvicorn
from fastapi import FastAPI
from mysite import predict

diabet_app = FastAPI()
diabet_app.include_router(predict.predict_router)


if __name__ == '__main__':
    uvicorn.run(diabet_app, host='127.0.0.1', port=8001 )