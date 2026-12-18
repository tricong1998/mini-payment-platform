from contextvars import ContextVar, Token

request_id_ctx: ContextVar[str] = ContextVar("request_id", default="")


def get_request_id() -> str:
    """Return the current request ID from async context, or empty string if unset."""
    return request_id_ctx.get()


def set_request_id(request_id: str) -> Token[str]:
    """Bind a request ID into the current async context and return its reset token."""
    return request_id_ctx.set(request_id)


def reset_request_id(token: Token[str]) -> None:
    """Restore the previous request ID context using the token from `set_request_id`."""
    request_id_ctx.reset(token)
