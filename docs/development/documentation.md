# Documentation workflow

GeoSeis uses Markdown with MkDocs and Material for MkDocs. Documentation lives beside the source code so changes can be reviewed together.

## Local development

```bash
python -m venv .venv-docs
source .venv-docs/bin/activate
python -m pip install -r requirements-docs.txt
mkdocs serve
```

Open <http://127.0.0.1:8000/geoseis/> if the server serves the project URL path; otherwise open the address printed by MkDocs. Before committing:

```bash
mkdocs build --strict
```

Generated site/ is disposable and should not be committed. The docs requirements are separate from the package's Poetry runtime dependencies.

## Add documentation for every feature

Create a relevant Markdown page in user-guide/, add or update its API page under reference/, and include a minimal example in examples/ where appropriate. Register new pages in mkdocs.yml navigation. Update changelog.md and run tests.

Use this lightweight feature-page pattern:

```markdown
# Feature name

What problem does it solve?

## Usage

A minimal runnable example.

## Inputs and outputs

Types, units, parameter defaults, results and exceptions.

## Assumptions and limitations

Scientific and implementation caveats.

## Related methods

Links to the API reference and examples.
```

## Publishing

The repository's documentation workflow verifies pull requests to main and dev. After a push to main, it builds in strict mode and deploys the generated site to GitHub Pages. A manual run on main is also supported.

One-time setup: repository Settings → Pages → Build and deployment → Source → GitHub Actions. Then merge the documentation changes to main and check the Documentation workflow in Actions.

Expected URL: [GeoSeis documentation](https://musawakiliml.github.io/geoseis/) (available only after successful deployment).

The website tracks main; it does not automatically create versioned documentation for older releases. When the package grows, we can add versioned builds. The workflow does not publish Python releases to PyPI.
