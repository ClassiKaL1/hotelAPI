from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.services.exception import NotFoundError, ValidationError
from app.routers import auth_router, hotel_router, customer_router, reservation_router

app = FastAPI(title="Hotel Reservation API System")

app.include_router(auth_router.router)
app.include_router(hotel_router.router)
app.include_router(customer_router.router)
app.include_router(reservation_router.router)


@app.exception_handler(NotFoundError)
def handle_not_found(request: Request, exc: NotFoundError):
    return JSONResponse(status_code=404, content={"detail": str(exc)})


@app.exception_handler(ValidationError)
def handle_validation_error(request: Request, exc: ValidationError):
    return JSONResponse(status_code=400, content={"detail": str(exc)})


@app.get("/")
def health_check():
    return {"status": "ok"}