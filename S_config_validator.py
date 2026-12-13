from typing import Annotated
from pydantic import BaseModel, Field, model_validator, ConfigDict


class MazeConfig(BaseModel):

    model_config = ConfigDict(extra="allow")  # check if i need to forbid, allow or ignore

    WIDTH: int = Field(ge=1, le=100)
    HEIGHT: int = Field(ge=1, le=100)

    ENTRY: tuple[
        Annotated[int, Field(ge=0)],
        Annotated[int, Field(ge=0)]
    ]

    EXIT: tuple[
        Annotated[int, Field(ge=0)],
        Annotated[int, Field(ge=0)]
    ]

    OUTPUT_FILE: str = Field(
        min_length=1,
        pattern=r"^[\w.-]+\.txt$")  # talk about it with druci

    PERFECT: bool = False

    SEED: int | None = None

    @model_validator(mode="after")
    def validate_maze(self) -> "MazeConfig":
        """Validate maze coordinates and entry/exit positions."""

        if self.ENTRY[0] >= self.WIDTH:
            raise ValueError("Entry X coordinate is outside the maze.")

        if self.ENTRY[1] >= self.HEIGHT:
            raise ValueError("Entry Y coordinate is outside the maze.")

        if self.EXIT[0] >= self.WIDTH:
            raise ValueError("Exit X coordinate is outside the maze.")

        if self.EXIT[1] >= self.HEIGHT:
            raise ValueError("Exit Y coordinate is outside the maze.")

        if self.ENTRY == self.EXIT:
            raise ValueError("Entry and exit cannot be the same.")

        return self
