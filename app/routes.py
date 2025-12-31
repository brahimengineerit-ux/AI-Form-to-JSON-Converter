from fastapi import APIRouter, HTTPException
from app.models import ConversionRequest, ConversionResponse, QuickConvertRequest
from app.converter import converter

router = APIRouter(prefix="/api/v1", tags=["conversion"])


@router.post("/convert", response_model=ConversionResponse)
async def convert_text_to_json(request: ConversionRequest):
    """
    Convert free-text input to structured JSON following a JSON Schema.
    
    Provide your text and a JSON Schema definition, and the API will
    extract and structure the data accordingly.
    """
    try:
        result = converter.convert(request.text, request.schema_definition)
        return ConversionResponse(success=True, data=result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/quick-convert", response_model=ConversionResponse)
async def quick_convert(request: QuickConvertRequest):
    """
    Simplified conversion using a list of fields instead of full JSON Schema.
    
    Just specify the fields you want to extract with their names and types.
    """
    try:
        schema = converter.fields_to_schema([f.model_dump() for f in request.fields])
        result = converter.convert(request.text, schema)
        return ConversionResponse(success=True, data=result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/health")
async def health_check():
    """Check API health status."""
    return {"status": "healthy", "service": "AI Form to JSON Converter"}
