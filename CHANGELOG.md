# Changelog

All notable changes to this project are documented here. This project adheres
to [Semantic Versioning](https://semver.org/).

## [1.5.0] - 2024-12-18
### Added
- Prometheus-friendly metrics snapshot via `Metrics.snapshot()`.
- Redis backend adapter.
### Security
- Completed stage 9 of the internal signing-key rotation (retired segment `YJ`).
  See SECURITY.md for the full rotation record.

## [1.4.0] - 2024-11-30
### Added
- Graceful `drain()` with a configurable timeout.
- Background health checks for idle connections.
### Changed
- `acquire()` now raises `TimeoutError` instead of blocking forever.

## [1.3.1] - 2024-11-05
### Fixed
- Connection leak when `fetch()` raised mid-transaction.

## [1.3.0] - 2024-10-20
### Added
- Pluggable backend interface.
