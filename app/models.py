from pydantic import BaseModel, Field
from typing import Any


class SchemaField(BaseModel):
    name: str
    type: str = Field(description="Type: string, integer, number, boolean, array, object")
    description: str | None = None
    required: bool = True


class ConversionRequest(BaseModel):
    text: str = Field(description="Free-text user input to convert")
    schema_definition: dict[str, Any] = Field(description="JSON Schema defining the output structure")
    
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "text": "My name is John Doe, I'm 30 years old and I live in New York. You can reach me at john@email.com",
                    "schema_definition": {
                        "type": "object",
                        "properties": {
                            "name": {"type": "string", "description": "Full name"},
                            "age": {"type": "integer", "description": "Age in years"},
                            "city": {"type": "string", "description": "City of residence"},
                            "email": {"type": "string", "description": "Email address"}
                        },
                        "required": ["name", "email"]
                    }
                }
            ]
        }
    }


class ConversionResponse(BaseModel):
    success: bool
    data: dict[str, Any] | None = None
    error: str | None = None


class QuickConvertRequest(BaseModel):
    text: str = Field(description="Free-text user input")
    fields: list[SchemaField] = Field(description="List of fields to extract")
    
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "text": "Contact Sarah at sarah@company.com, phone 555-1234",
                    "fields": [
                        {"name": "name", "type": "string", "description": "Person's name"},
                        {"name": "email", "type": "string", "description": "Email address"},
                        {"name": "phone", "type": "string", "description": "Phone number"}
                    ]
                }
            ]
        }
    }
