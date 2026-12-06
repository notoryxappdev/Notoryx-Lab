from notoryx_lab.cli import main


def test_validate_command_accepts_unverified_placeholder(capsys):
    assert main(["validate", "data/compatibility.json"]) == 0
    assert "0 error(s)" in capsys.readouterr().out


def test_list_command_filters_by_protocol(capsys):
    assert main(["list", "data/compatibility.json", "--protocol", "meshcore"]) == 0
    assert "No matching records." in capsys.readouterr().out
