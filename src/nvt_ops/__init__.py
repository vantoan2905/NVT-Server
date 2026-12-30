"""NVT Ops backend and console entry point."""


def main() -> None:
    """Start the API with the listener configured for this environment."""
    import uvicorn

    from nvt_ops.core.config import settings

    host, port = settings.listener()
    uvicorn.run("nvt_ops.main:app", host=host, port=port)
