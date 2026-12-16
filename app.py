from fastapi import FastAPI
app=FastAPI(title='-')
@app.get('/api/health')
def h(): return {'status':'ok','node':'-'}
