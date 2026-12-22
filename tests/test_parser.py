import pytest
from factory_config.parser import parse_config, parse_markdown_sections, ConfigError
from factory_config.demo import CONFIG, GUIDE
def test_name(): assert parse_config(CONFIG)["name"]=="northharvest-factory"
def test_version(): assert parse_config(CONFIG)["version"]=="1.0"
def test_nested(): assert parse_config(CONFIG)["gates"]["quality_threshold"]==0.8
def test_bool(): assert parse_config(CONFIG)["gates"]["require_human_review"] is True
def test_repos(): assert len(parse_config(CONFIG)["repositories"])==2
def test_inline(): assert parse_config(CONFIG)["repositories"][0]["permissions"][0]=="read"
def test_numbers(): assert parse_config("a: 3\nb: 0.5\n")=={"a":3,"b":0.5}
def test_comments(): assert parse_config("# hi\n\na: 1\n")=={"a":1}
def test_empty():
    with pytest.raises(ConfigError): parse_config("  \n")
def test_tab():
    with pytest.raises(ConfigError,match="tabs"): parse_config("a:\n\tb: 1\n")
def test_no_colon():
    with pytest.raises(ConfigError): parse_config("just words\n")
def test_dup_key():
    with pytest.raises(ConfigError,match="duplicate"): parse_config("a: 1\na: 2\n")
def test_md(): assert "reviewed" in parse_markdown_sections(GUIDE)["Purpose"]
def test_md_dup():
    with pytest.raises(ConfigError): parse_markdown_sections("## A\nx\n## A\ny\n")
