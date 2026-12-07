# C06 power should-consume fixture evidence

Base: `0e9730c95681c1fda2c3b4f50d5c0f910176cbb9` plus the archived exact three-line fixture patch.

- Original full gate: 400 tests, zero failures, one 180-second timeout; RED retained.
- Print-only original scene: payload 29/29 true at 174.20 seconds; exit zero at 176.85 seconds.
- Repaired affected modules: 8 tests, zero failures/errors/skips; native calls 124.96 and 169.36 seconds, both 29/29 true with empty stderr.
- Visible native GUI and real MCP: 29/29 true, runtime errors empty, owned process stopped. Compiler warnings preserved separately in raw stderr.
- Both Python assertion ASTs and complete original GD except quit guard preserved; all 720 ticks retained.
- New complete integrated gate and publication remain pending; no historical/partial gate is claimed as current PASS.

Archive SHA256: `0c3c68bb06f5f8b7b051eaac86184bcd8cd2957dd83bf1633f241cabb9dbc7e1`.
