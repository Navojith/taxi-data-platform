from dataclasses import dataclass
from enum import Enum


class ValidationSeverity(str, Enum):
    ERROR = "ERROR"
    WARNING = "WARNING"

@dataclass(frozen=True)
class ValidationIssue:
    rule: str
    severity: ValidationSeverity
    message: str
    failed_rows: int



@dataclass(frozen=True)
class ValidationMetrics:
    total_rows: int
    invalid_rows: int
    valid_rows: int
    issues: tuple[ValidationIssue,...]