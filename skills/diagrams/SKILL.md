---
name: diagrams
description: Create, review, or modify Diagrams-as-Code examples and provider nodes in the diagrams repository. Use when working with Diagram/Cluster contexts, node imports, edges, resources, or generated provider modules.
---

# Diagrams

Use this skill for work in the `mingrammer/diagrams` repository. Read
[AGENTS.md](../../AGENTS.md) and [CONTRIBUTING.md](../../CONTRIBUTING.md)
first; this file is a quick workflow, not a replacement for them.

## Create a diagram

1. Find each service in `resources/<provider>/<type>/` before importing it.
2. Derive the import from the existing module and class naming, and check
   `config.py` for aliases.
3. Wrap the diagram in `Diagram(..., show=False)` for headless use.
4. Group related nodes in a `Cluster` when useful.
5. Connect nodes with `>>`, `<<`, or `-`; pass `Edge(...)` for custom edge
   attributes.
6. Render only when Graphviz and its `dot` executable are available.

```python
from diagrams import Cluster, Diagram, Edge
from diagrams.aws.compute import EC2
from diagrams.aws.database import RDS
from diagrams.aws.network import ELB

with Diagram("Request flow", show=False, direction="LR"):
    entry = ELB("entry")
    with Cluster("application"):
        services = [EC2("api-1"), EC2("api-2")]
    database = RDS("database")

    entry >> Edge(label="HTTPS") >> services >> database
```

## Modify provider nodes

- Treat `diagrams/<provider>/` modules as generated output.
- Change images under `resources/` and aliases or naming rules in `config.py`.
- Run `./autogen.sh` only when `round`, `black`, and the configured image
  converter are available.
- Avoid unrelated icon churn and do not hand-edit generated classes.

## Validate

```shell
python -m unittest tests/*.py -v
git diff --check
```

If dependencies or external rendering tools are missing, report that gap
explicitly. For an example-only change, at least parse the Python and verify
that every referenced resource path and import exists.
