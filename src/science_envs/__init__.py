"""Small, framework-neutral contracts for executable scientific tasks."""

from .contracts import TaskManifest, ValidationError, VerificationResult

__all__ = ["TaskManifest", "ValidationError", "VerificationResult"]
__version__ = "0.1.0"
