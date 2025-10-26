from fastapi import FastAPI, Depends
from app.actions.dummy_action import DummyAction, get_dummy_action
from app.tasks.dummy_task import get_dummy_task

app = FastAPI()


@app.get("/")
async def root():
    return {"message": "Hello World"}


@app.get("/dummy")
async def dummy_action(action: DummyAction = Depends(get_dummy_action)):
    result = action.execute()
    return {"result": result}


@app.post("/trigger_worker", status_code=201)
def dummy_action_task(dummy_task=Depends(get_dummy_task)):
    task_result = dummy_task.delay("from trigger_worker")
    return {"task_id": task_result.id}