"""Contract for recording authorization decisions."""

from collections.abc import Callable

from nvt_ops.modules.identity.policy import Principal

AuditDecision = Callable[[Principal, str, str, str | None, bool, str], None]
