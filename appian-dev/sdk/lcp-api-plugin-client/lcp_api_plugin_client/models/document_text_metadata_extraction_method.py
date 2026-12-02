from enum import StrEnum


class DocumentTextMetadataExtractionMethod(StrEnum):
    NATIVE = "NATIVE"
    OCR = "OCR"
    PARSED = "PARSED"

    def __str__(self) -> str:
        return str(self.value)
