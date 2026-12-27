from pydantic import BaseModel, ConfigDict, Field


class HouseFeatures(BaseModel):
    model_config = ConfigDict(extra="forbid")

    Area: float = Field(gt=0, allow_inf_nan=False)
    Bedrooms: int = Field(ge=0)
    Bathrooms: int = Field(ge=0)
    Floors: int = Field(gt=0)
    YearBuilt: int = Field(gt=0)
    Location: str = Field(min_length=1)
    Condition: str = Field(min_length=1)
    Garage: str = Field(min_length=1)


class PredictionResponse(BaseModel):
    predicted_price: float