# Contributing

GeoSeis develops through small, research-driven changes. Do not duplicate functionality already provided by reliable dependencies without a clear reason.

## Feature lifecycle

1. Identify a genuine analysis requirement and a representative input.
2. Explore and validate the method in a notebook or small experiment.
3. Define a focused public API, including units and failure modes.
4. Implement it with unit tests and, where feasible, real-file integration tests.
5. Add or update the user guide, API reference, runnable example and changelog in the same change.
6. Open a pull request into dev; build docs and run tests before merging.

## Definition of done

- [ ] Implementation matches the validated method.
- [ ] Tests cover expected results and meaningful edge cases.
- [ ] Scientific units, assumptions and limitations are documented.
- [ ] Existing APIs are preserved or migration guidance is provided.
- [ ] Documentation builds without warnings.
- [ ] Release notes describe the user-visible change.

See [testing](testing.md) and [documentation workflow](documentation.md).
