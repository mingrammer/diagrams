# Working on Diagrams

This file gives coding agents the repository-specific context needed to make
small, reviewable changes. See [CONTRIBUTING.md](CONTRIBUTING.md) and
[DEVELOPMENT.md](DEVELOPMENT.md) for the complete contributor guides.

## Before changing code

- Search the relevant issue and existing pull requests, including closed ones.
- Keep one concern per pull request and avoid touching unrelated generated
  icons or node modules.
- Use `show=False` in examples and tests that render in a headless environment.
  Rendering also requires the Graphviz `dot` executable; the `graphviz` Python
  package alone is not enough.

## Generated files and resources

Provider node classes under `diagrams/<provider>/` are generated from images in
`resources/<provider>/<type>/`. Do not hand-edit those generated node modules.
To add or update a node:

1. Add or update the image in `resources/<provider>/<type>/`.
2. Update `config.py` when a prefix, display name, or alias needs to change.
3. Run `./autogen.sh` when its external tools are available.
4. Commit only the intended resource and generated changes.

The generator requires `round`, `black`, and an image converter such as
`inkscape` or ImageMagick. Core library code in files such as
`diagrams/__init__.py` is not provider-generated and can be edited directly.

## Find a node instead of guessing its name

Map the desired service to its resource file before writing an import:

```text
resources/aws/compute/ec2.png -> diagrams.aws.compute.EC2
```

Use the existing provider/type directories and `config.py` aliases as the
source of truth. Do not invent class names or import paths.

## Minimal example

```python
from diagrams import Cluster, Diagram
from diagrams.aws.compute import EC2
from diagrams.aws.database import RDS
from diagrams.aws.network import ELB

with Diagram("Web service", show=False):
    lb = ELB("load balancer")
    with Cluster("workers"):
        workers = [EC2(f"worker-{i}") for i in range(2)]
    database = RDS("events")

    lb >> workers >> database
```

`Diagram` and `Cluster` are context managers. `>>` connects nodes left to
right, `<<` connects right to left, and `-` creates an undirected connection.
Use `Edge(...)` when edge attributes are needed.

## Checks

Run the unit tests from the repository root after installing the project
dependencies:

```shell
python -m unittest tests/*.py -v
```

For documentation-only changes, at minimum run:

```shell
git diff --check
```

Do not claim that rendering or the full suite passed unless those commands
were actually run.
