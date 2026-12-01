from typing import Annotated
from pydantic import BaseModel, Field, ValidationError

class MazeConfig(BaseModel):
    WIDTH: int = Field(ge=0)
    HEIGHT: int = Field(ge=0)
    ENTRY: tuple[
        Annotated[int, Field(ge=0)],
        Annotated[int, Field(ge=0)]
    ]
    EXIT = tuple[
        Annotated[int, Field(ge=0)],
        Annotated[int, Field(ge=0)]
    ]
    OUTPUT_FILE: str = Field(
        min_length=1,
        pattern=r"^[\w.-]+\.txt$")

