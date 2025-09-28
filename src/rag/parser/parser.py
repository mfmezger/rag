from fastapi import UploadFile
from markitdown import MarkItDown


class Parser:
    """Parser class to convert markdown text to HTML."""

    def __init__(self) -> None:
        self.md = MarkItDown()

    def parse(self, files: list[UploadFile]) -> str:
        return "success."
