from fastapi import FastAPI, Query, Path
from typing import Annotated


app = FastAPI()

@app.get("/")
def home():
    return {"message": "Bosh sahifaga hush kelibsiz!"}


@app.get("/total/{price}")
def get_total(price: int, quantity: int = 1):
    return {"total": price * quantity}

@app.get("/checked-total/{price}")
def checked_total(
    price: Annotated[int, Path(gt=0)],
    quantity: Annotated[int, Query(ge = 1, le=50)] = 1
) -> dict[str, int]:
    return {"total":price*quantity}

@app.get("/customer")
def check_name(
    name: Annotated[str, Query(min_length=1, max_length=25)]
):
    return {
        "name":name,
        "length":len(name)
    }