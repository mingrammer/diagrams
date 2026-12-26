from scripts import generate


def test_flat_alias_map_is_applied_to_generated_apidoc(monkeypatch):
    monkeypatch.setattr(generate.cfg, "ALIASES", {"outscale": {"Foo": "FooAlias"}})
    typ_paths = {"compute": (["foo.png"], "resources/outscale/compute")}
    content = generate.gen_apidoc("outscale", typ_paths)
    assert "**FooAlias** (alias)" in content


def test_flat_alias_map_is_applied_to_generated_module(monkeypatch):
    monkeypatch.setattr(generate.cfg, "ALIASES", {"outscale": {"Foo": "FooAlias"}})
    content = generate.gen_classes("outscale", "compute", ["foo.png"])
    assert "FooAlias = Foo" in content
