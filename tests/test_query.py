from notoryx_lab.catalog import Compatibility, Verification
from notoryx_lab.query import find

def test_query_filters_without_upgrading_evidence():
    records = [
        Compatibility("a", None, "1", "meshcore", "radio", Verification.UNKNOWN),
        Compatibility("b", None, "1", "meshtastic", "gps", Verification.DOCUMENTED),
    ]
    result = find(records, protocol="meshcore")
    assert [item.device for item in result] == ["a"]
    assert result[0].verification is Verification.UNKNOWN
