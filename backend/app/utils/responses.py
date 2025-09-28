from fastapi.responses import JSONResponse

def success_response(message: str, data=None, code: int = 200):
    return JSONResponse(
        status_code=code,
        content={
            "status": "success",
            "code": code,
            "message": message,
            "data": data
        }
    )

def error_response(message: str, code: int = 400):
    return JSONResponse(
        status_code=code,
        content={
            "status": "error",
            "code": code,
            "message": message
        }
    )

def internal_error_response(message: str, code: int = 500):
    return JSONResponse(
        status_code=code,
        content={
            "status": "error",
            "code": code,
            "message": message
        }
    )

def not_found_response(entity: str):
    return error_response(f"{entity} no encontrado", code=404)  

def created_response(message: str, data=None):
    return success_response(message, data, code=201)    

def deleted_response(message: str): 
    return success_response(message, code=204)

def updated_response(message: str, data=None):
    return success_response(message, data, code=200)    

def bad_request_response(message: str):
    return error_response(message, code=400)

