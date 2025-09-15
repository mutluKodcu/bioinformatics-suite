from fastapi import FastAPI
from fastapi.responses import FileResponse
import matplotlib.pyplot as plt
import io

app = FastAPI()

@app.post('/plot')
def plot(data: dict):
    # minimal example: data = {'labels':['A','B'],'values':[1,2]}
    labels = data.get('labels', [])
    values = data.get('values', [])
    plt.figure()
    plt.bar(labels, values)
    buf = io.BytesIO()
    plt.savefig(buf, format='png')
    buf.seek(0)
    return FileResponse(buf, media_type='image/png')
