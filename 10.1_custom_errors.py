class ResourceNotFoundError(Exception):
    def __init__(self, resource_name: str, resource_id: int):
        self.resource_name = resource_name
        self.resource_id = resource_id
        self.message = f"{resource_name} with id {resource_id} not found"
        super().__init__(self.message)

class ValidationError(Exception):
    def __init__(self, field: str, value: any, reason: str):
        self.field = field
        self.value = value
        self.reason = reason
        self.message = f"Validation failed for field '{field}': {reason}. Got: {value}"
        super().__init__(self.message)

@app.exception_handler(ResourceNotFoundError)
async def handle_not_found(request: Request, exc: ResourceNotFoundError):
    return JSONResponse(
        status_code=404,
        content={
            "error": "Not Found",
            "resource": exc.resource_name,
            "id": exc.resource_id,
            "message": exc.message
        }
    )

@app.exception_handler(ValidationError)
async def handle_validation(request: Request, exc: ValidationError):
    return JSONResponse(
        status_code=400,
        content={
            "error": "Validation Error",
            "field": exc.field,
            "reason": exc.reason,
            "message": exc.message
        }
    )

@app.get("/item/{item_id}")
async def get_item(item_id: int):
    if item_id < 1:
        raise ResourceNotFoundError("Item", item_id)
    if item_id > 1000:
        raise ValidationError("item_id", item_id, "ID cannot exceed 1000")
    return {"item_id": item_id}