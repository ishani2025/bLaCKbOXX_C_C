# Security notes

tidepool never logs connection secrets. DSNs are stored in memory only for the
lifetime of the pool. See the top-level [SECURITY.md](../SECURITY.md) for the
disclosure process and the internal signing-key rotation record.
