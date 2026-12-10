"""Workbook import must not silently select between two columns for one field."""

import pytest
from openpyxl import Workbook

from wlc_role_acl_collector.role_networks import RoleNetworkDefinitionError, load_role_network_definitions


@pytest.mark.parametrize(
    ("header", "row", "field", "positions"),
    [
        (["Network", "Role", "CIDR"], ["192.0.2.0/24", "demo", "198.51.100.0/24"], "network", "A, C"),
        (["Role", "Network address", "network_address"], ["demo", "192.0.2.0/24", "198.51.100.0/24"], "network", "B, C"),
        (["Network", "Role", "역할"], ["192.0.2.0/24", "demo", "demo2"], "role", "B, C"),
    ],
)
def test_ambiguous_headers_require_an_explicit_choice(tmp_path, header, row, field, positions):
    workbook = Workbook()
    path = tmp_path / "role-network.xlsx"
    try:
        sheet = workbook.active
        sheet.title = "Role_Networks"
        sheet.append(header)
        sheet.append(row)
        workbook.save(path)
    finally:
        workbook.close()

    with pytest.raises(RoleNetworkDefinitionError, match=rf"ambiguous columns for {field}: {positions}"):
        load_role_network_definitions(path)
