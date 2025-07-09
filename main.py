from fastapi import FastAPI, APIRouter

app = FastAPI(
    title='CLRD Ticketing API',
    description='A ticketing system for real-time complaint logging'
    version='1.0.0'
)

@app.get('/')
async def root():
    return {'message': 'CLRD Ticketing API is running!'}

@app.get('/health')
async def health_check():
    return {'status': 'CLRD Ticketing API is...wait for it>>> healthy!'}