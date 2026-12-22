import pytest
from factory_config.registry import RepositoryRegistry, RegistryError
def reg():
    r=RepositoryRegistry(); r.connect("orders",["read","write_branch","open_pr"]); return r
def test_can(): assert reg().can("orders","open_pr")
def test_cannot(): assert not reg().can("orders","comment")
def test_unknown(): assert not reg().can("nope","read")
def test_require_ok(): assert reg().require("orders","read")
def test_require_reject():
    with pytest.raises(RegistryError,match="may not"): reg().require("orders","comment")
def test_duplicate():
    r=reg()
    with pytest.raises(RegistryError,match="already"): r.connect("orders",["read"])
def test_forbidden():
    with pytest.raises(RegistryError,match="forbidden"): RepositoryRegistry().connect("x",["read","admin"])
def test_unknown_perm():
    with pytest.raises(RegistryError,match="unknown"): RepositoryRegistry().connect("x",["read","fly"])
def test_empty_perms():
    with pytest.raises(RegistryError): RepositoryRegistry().connect("x",[])
def test_write_needs_read():
    with pytest.raises(RegistryError,match="requires read"): RepositoryRegistry().connect("x",["write_branch"])
def test_prod_write():
    with pytest.raises(RegistryError,match="prod"): RepositoryRegistry().connect("x",["read","write_branch"],"prod")
def test_prod_read(): assert RepositoryRegistry().connect("x",["read","comment"],"prod")["environment"]=="prod"
def test_disconnect():
    r=reg(); assert r.disconnect("orders"); assert not r.can("orders","read")
def test_disconnect_unknown():
    with pytest.raises(RegistryError): RepositoryRegistry().disconnect("nope")
def test_list():
    r=reg(); r.connect("docs",["read"]); assert [x["name"] for x in r.list()]==["docs","orders"]
