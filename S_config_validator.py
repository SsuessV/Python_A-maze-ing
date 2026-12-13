from typing import Annotated
from pydantic import BaseModel, Field, model_validator, ConfigDict


class MazeConfig(BaseModel):
    """Define and validate the maze configuration parameters.

    Validate maze dimensions, entry and exit coordinates, output
    filename, and maze generation mode.
    """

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
        pattern=r"^[\w.-]+\.txt$")

    PERFECT: bool = False

    SEED: int | None = None

    @model_validator(mode="after")
    def validate_maze(self) -> "MazeConfig":
        """Validate maze coordinates and entry/exit positions.

        Check that entry and exit coordinates are within the maze
        boundaries and that they do not occupy the same position.

        Returns:
            The validated MazeConfig instance.

        Raises:
            ValueError: If entry or exit is outside the maze boundaries,
                or if entry and exit occupy the same position.
        """

        if self.ENTRY[0] >= self.HEIGHT:
            raise ValueError("Entry row is outside the maze.")

        if self.ENTRY[1] >= self.WIDTH:
            raise ValueError("Entry column is outside the maze.")

        if self.EXIT[0] >= self.HEIGHT:
            raise ValueError("Exit row is outside the maze.")

        if self.EXIT[1] >= self.WIDTH:
            raise ValueError("Exit column is outside the maze.")

        if self.ENTRY == self.EXIT:
            raise ValueError("Entry and exit cannot be the same.")

        return self
