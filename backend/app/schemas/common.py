from __future__ import annotations

from typing import Any, Generic, TypeVar

from pydantic import BaseModel, Field

from app.core.context import get_request_id

T = TypeVar("T")


class ErrorDetail(BaseModel):
    """Structured error payload returned inside `ApiResponse.error`."""

    code: str
    message: str
    details: Any | None = None


class ApiResponse(BaseModel, Generic[T]):
    """Standardized API envelope for both success and error responses."""

    success: bool = True
    data: T | None = None
    error: ErrorDetail | None = None
    request_id: str | None = Field(default_factory=lambda: get_request_id() or None)

    @classmethod
    def ok(cls, data: T, request_id: str | None = None) -> ApiResponse[T]:
        return cls(
            success=True,
            data=data,
            error=None,
            request_id=request_id if request_id is not None else (get_request_id() or None),
        )

    @classmethod
    def fail(
        cls,
        code: str,
        message: str,
        details: Any | None = None,
        request_id: str | None = None,
    ) -> ApiResponse[None]:
        return ApiResponse[None](
            success=False,
            data=None,
            error=ErrorDetail(code=code, message=message, details=details),
            request_id=request_id if request_id is not None else (get_request_id() or None),
        )


class CursorPage(BaseModel, Generic[T]):
    """Keyset cursor-paginated response payload."""

    items: list[T]
    next_cursor: str | None = None
    has_more: bool = False
    limit: int
