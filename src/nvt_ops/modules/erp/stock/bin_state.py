from dataclasses import dataclass
from decimal import Decimal

from nvt_ops.modules.erp.core.numbers import ZERO


@dataclass(frozen=True)
class BinState:
    actual_qty: Decimal = ZERO
    valuation_rate: Decimal = ZERO
    stock_value: Decimal = ZERO
