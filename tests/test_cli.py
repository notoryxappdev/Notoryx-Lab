from notoryx_lab.cli import main


def test_validate_command_accepts_sourced_catalog(capsys):
    assert main(["validate", "data/compatibility.json"]) == 0
    output = capsys.readouterr().out
    assert "3 record(s)" in output
    assert "0 error(s)" in output


def test_list_command_filters_by_protocol(capsys):
    assert main(["list", "data/compatibility.json", "--protocol", "meshcore"]) == 0
    output = capsys.readouterr().out
    assert "RAK4631 WisBlock Ethernet configuration" in output
    assert "Heltec WiFi LoRa 32 V3" in output
    assert "2 record(s)." in output
