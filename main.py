from fastapi import FastAPI

app = FastAPI()

robots = [
    {
        "id": 1,
        "name": "Вега",
        "battery": 15,
    },
    {
        "id": 2,
        "name": "Hero02",
        "battery": 80,
    },
    {
        "id": 3,
        "name": "Fold03",
        "battery": 40,
    },
]

@app.get("/robots")
def get_robots(needs_charging: bool = False):
    if needs_charging:
        return [
            robot
            for robot in robots
            if robot["battery"] <= 20
        ]
    return robots
