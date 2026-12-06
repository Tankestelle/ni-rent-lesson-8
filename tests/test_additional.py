import pytest

from src.manager import Manager
from src.models import ApartmentSettlement, Parameters


def test_better_coverage():
    manager = Manager(Parameters())
    manager.load_additional_data()

    assert len(manager.generate_apartment_events_report("apart-polanka")) == 3
    with pytest.raises(ValueError):
        manager.generate_apartment_events_report("apartment-1")

    assert manager.get_settlement("apartment-1", 2025, 1) is None
    with pytest.raises(ValueError):
        manager.get_settlement("apart-polanka", 2025, 0)

    bad_settlement = ApartmentSettlement(
        key="x", apartment="apart-polanka", month=13, year=2025, total_due_pln=100.0
    )
    with pytest.raises(ValueError):
        manager.create_tenants_settlements(bad_settlement)

    with pytest.raises(ValueError):
        manager.get_debtors("apart-polanka", 2025, 0)

    with pytest.raises(ValueError):
        manager.has_any_bills("apartment-1", 2025, 1)

    manager.transfers[-1].settlement_year = 2026
    assert manager.check_transfers_tenant() is False
