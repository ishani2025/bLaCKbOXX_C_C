# Configuration

| Option            | Default | Description                                  |
|-------------------|---------|----------------------------------------------|
| `min_size`        | 1       | Connections opened on `start()`              |
| `max_size`        | 10      | Hard ceiling on open connections             |
| `acquire_timeout` | 30.0    | Seconds to wait for a free connection        |

Health-check interval is configured on the `HealthCheck` instance (default 15s).
