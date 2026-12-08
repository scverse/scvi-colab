# Release notes

Starting from version 0.18.0, this format is based on [Keep a Changelog], and this project adheres
to [Semantic Versioning]. The full commit history is available in the [commit logs].

## 0.18.0 (unreleased)

### Added

- Add support for Python 3.15, [#83](https://github.com/scverse/scvi-colab/pull/83).

### Changed

- Run the test suite on Python 3.13, 3.14 and 3.15, and build releases with Python 3.14,
  [#83](https://github.com/scverse/scvi-colab/pull/83).
- Use the standard library `importlib.metadata` to read the package version,
  [#83](https://github.com/scverse/scvi-colab/pull/83).

### Removed

- Remove support for Python 3.12; the minimum supported version is now Python 3.13,
  [#83](https://github.com/scverse/scvi-colab/pull/83).
- Remove the `importlib-metadata` backport dependency, [#83](https://github.com/scverse/scvi-colab/pull/83).

[commit logs]: https://github.com/scverse/scvi-colab/commits
[keep a changelog]: https://keepachangelog.com/en/1.0.0/
[semantic versioning]: https://semver.org/spec/v2.0.0.html
