from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes.ticket import router as ticket_router
from app.routes.admin import router as admin_router

app = FastAPI(
    title='CLRD Ticketing API',
    description='A ticketing system for real-time complaint logging',
    version='1.0.0'
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*'],
)

app.include_router(ticket_router)
app.include_router(admin_router)

@app.get('/')
async def root():
    return {'message': 'CLRD Ticketing API is running!'}

@app.get('/health')
async def health_check():
    return {'status': 'CLRD Ticketing API is...wait for it>>> healthy!'}