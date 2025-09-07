from fastapi import FastAPI, Request, Response
from typing import Callable, Awaitable
from starlette.middleware.base import BaseHTTPMiddleware
from fastapi.middleware.cors import CORSMiddleware
from request_count_middleware import requests_count_middleware_dispath
import uuid
import time
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)

log = logging.getLogger(__name__)

ALLOW_ORIGINS = [
    "http://localhost",
    "http://localhost:8000",
]

type CallNext = Callable[[Request], Awaitable[Response]]


async def add_process_time_to_requests(
    request: Request,
    call_next: Callable[[Request], Awaitable[Response]],
) -> Response:
    start_time = time.perf_counter()
    response = await call_next(request)
    process_time = time.perf_counter() - start_time
    response.headers["X-Process-Time"] = str(f"{process_time:.5f}")
    return response

class ProcessTimeHeaderMiddleware(BaseHTTPMiddleware):
    def __init__(self, *args, proccess_time_headr_name: str, **kwargs):
        super().__init__(*args, **kwargs)
        self.header_name = proccess_time_headr_name
        
    async def dispatch(
        self,
        request: Request,
        call_next: CallNext,
    ) -> Response:
        start_time = time.perf_counter()
        response = await call_next(request)
        process_time = time.perf_counter() - start_time
        response.headers[self.header_name] = str(f"{process_time:.5f}")
        return response
    
def register_middlewares(app: FastAPI):
    @app.middleware("http")
    async def log_new_request(
        request: Request,
        call_next: CallNext,
    ) -> Response:
        log.info("Request %s to %s", request.method, request.url)
        return await call_next(request)
    
    @app.middleware("http")
    async def add_reques_id(
        request: Request,
        call_next: CallNext,
    ) -> Response:
        request_id = str(uuid.uuid4())
        response = await call_next(request)
        response.headers["X-Request-ID"] = request_id
        return response
    
    app.middleware("http")(add_process_time_to_requests)
    
    app.add_middleware(
        CORSMiddleware,
        allow_origins=ALLOW_ORIGINS,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    app.add_middleware(
        ProcessTimeHeaderMiddleware,
        proccess_time_headr_name="X-Process-Time-New-Again",
    )
    app.add_middleware(
        BaseHTTPMiddleware,
        dispatch=requests_count_middleware_dispath,
    )