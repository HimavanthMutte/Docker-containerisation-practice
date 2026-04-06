from fastapi import FastAPI, Request
import uvicorn
app = FastAPI()
@app.post('/convert')
async def convert(request: Request):
    text = (await request.body()).decode()
    return {'html': f'<p>{text}</p>'} 
if __name__ == '__main__':
    uvicorn.run(app, host='0.0.0.0', port=8000)