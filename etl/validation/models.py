from dataclasses import dataclass
from enum import Enum

class ValidationSeverity(str, Enum):
    ERROR = "ERROR"
    WARNING = "WARNING"

@dataclass(frozen=True, slots=True)
class ValidationIssue:
    rule: str
    severity: ValidationSeverity
    message: str
    failed_rows: int

@dataclass(frozen=True, slots=True)
class ValidationMetrics:
    total_rows: int
    valid_rows: int
    invalid_rows: int
    issues: tuple[ValidationIssue, ...]