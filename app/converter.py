import json
from openai import OpenAI
from app.config import get_settings


class JSONConverter:
    def __init__(self):
        settings = get_settings()
        self.client = OpenAI(api_key=settings.openai_api_key)
        self.model = settings.openai_model
    
    def convert(self, text: str, schema: dict) -> dict:
        """Convert free-text to JSON following the provided schema."""
        
        system_prompt = """You are a precise data extraction assistant. Your task is to extract information from user text and return it as valid JSON that strictly follows the provided schema.

Rules:
1. Only extract information that is explicitly present in the text
2. Use null for missing optional fields
3. Follow the exact field names and types from the schema
4. Return ONLY valid JSON, no explanations or markdown
5. If a required field is missing, still include it with null value"""

        user_prompt = f"""Extract data from the following text and return JSON matching this schema:

SCHEMA:
{json.dumps(schema, indent=2)}

TEXT:
{text}

Return only the JSON object, nothing else."""

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0,
            response_format={"type": "json_object"}
        )
        
        result = response.choices[0].message.content
        return json.loads(result)
    
    def fields_to_schema(self, fields: list[dict]) -> dict:
        """Convert a list of field definitions to JSON Schema."""
        
        properties = {}
        required = []
        
        for field in fields:
            prop = {"type": field["type"]}
            if field.get("description"):
                prop["description"] = field["description"]
            properties[field["name"]] = prop
            
            if field.get("required", True):
                required.append(field["name"])
        
        return {
            "type": "object",
            "properties": properties,
            "required": required
        }


converter = JSONConverter()
