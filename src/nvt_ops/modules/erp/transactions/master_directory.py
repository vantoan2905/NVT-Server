from typing import Protocol

from nvt_ops.modules.erp.masters.item import Item
from nvt_ops.modules.erp.masters.party import Party
from nvt_ops.modules.erp.masters.warehouse import Warehouse
from nvt_ops.modules.erp.setup.account import Account


class MasterDirectory(Protocol):
    """Read access to the masters of one organization."""

    def item(self, item_id: str) -> Item | None: ...

    def party(self, party_id: str) -> Party | None: ...

    def warehouse(self, warehouse_id: str) -> Warehouse | None: ...

    def account(self, account_id: str) -> Account | None: ...
