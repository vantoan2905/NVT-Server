from dataclasses import dataclass

from nvt_ops.modules.ocr.markdown.markdown_result import MarkdownResult


@dataclass(frozen=True)
class ProcessedDocument:
    result: MarkdownResult
    fields: list[dict]
    images: dict[str, tuple[str, bytes]]
    warning: str | None = None
    preserve_images: bool = False
