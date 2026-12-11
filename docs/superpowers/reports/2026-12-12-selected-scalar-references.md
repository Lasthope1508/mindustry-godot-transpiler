# Selected Integer/Long/Boolean reference prerequisites

Local component on `90b0253a244a41b2606a925207139dcb0113780f`; remote main observed at `248c1c43d493fd24af197adab3333bbaf545688a`. Zero source-method credit; no full-gate or publication claim.

Pinned JDK sources back the three constructors, getters and equals bodies. Compiler lowering selects resolved int/long/boolean descriptors; unsupported conversions, truthiness and host tags refuse. Long values stay signed64 around 2^53. Fresh allocations initialize once, exact admission checks construction, payload copies are defensive, and actual LVar transport preserves identity.

Initial RED is retained: 8 test methods, 9 assertion failures, zero errors/skips. Final scalar suite: 8 tests PASS. Native Godot 4.6.2.official.71f334935 passes 30 flags, 26 vectors and 343 pairs; runtime MCP re-invoked `_ready` with all rows true. Only three existing LVar constructor-parameter warnings remain; no parse/script/runtime errors. Port 7777 was released.

Existing Double/Float/Object regressions remain green; validators/registers pass. Full gate still pending for the current multi-component batch. String, whole Number, Structs.eq, ConditionOp/SelectI and gameplay remain open.
