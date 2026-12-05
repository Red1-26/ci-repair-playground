# ci-repair-playground

A tiny invoice calculator: the demo project of
[ci-repair-agent](https://github.com/Red1-26/ci-repair-agent).

`main` is healthy and its CI is green. Each `break/*` branch adds one commit that turns the CI red,
the way everyday changes do. These branches are never merged.

| Branch | Kind of failure |
| --- | --- |
| `break/test` | a failing test |
| `break/lint` | lint |
| `break/typing` | type checking |
| `break/dependency` | a dependency |
| `break/config` | configuration |

## Checks
```sh
python -m pip install -e ".[dev]"
ruff check . && ruff format --check . && mypy && pytest
```

## License
[MIT](LICENSE)
