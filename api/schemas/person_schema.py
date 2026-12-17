from pydantic import BaseModel


class PersonSchema(BaseModel):
    time_spent_alone: int
    stage_fear: int
    social_event_attendance: int
    going_outside: int
    drained_after_socializing: int
    friends_circle_size: int
    post_frequency: int

def return_personality(personality: str):
    return {"personality": personality}