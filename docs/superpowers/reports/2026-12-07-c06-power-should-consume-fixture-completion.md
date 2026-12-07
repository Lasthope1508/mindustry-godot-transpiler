# C06 power should-consume proof completion fixture

The final N3014–N3016 batch gate at `0e9730c95681c1fda2c3b4f50d5c0f910176cbb9` stopped after 400 tests with zero failures and one error. `test_reference_graph_and_actual_c06_unit_factory_should_consume_power_stamp` exceeded its 180-second subprocess budget while running `C06PowerShouldConsumeProof`; captured stdout contained startup only and stderr was empty. This is preserved RED, not a baseline exemption or a completed gate.

After verifying the recorded gate owners and children had exited, a diagnostic copy outside the repository added timing prints only. Removing those prints reconstructs the original scene source exactly. All 29 proof values were true at 174.20 seconds and the process exited zero at 176.85 seconds. The display backend was headless, but `OS.get_cmdline_args()` omitted the engine's `--headless` flag, so the old explicit quit guard was false. The measured workload was also close to the original host-time limit; the guard alone is not claimed to explain the timeout, and host duration varies between runs.

The repair changes exactly three fixture lines: use `DisplayServer.get_name() == "headless"` for the scene's completion guard, and give each of the two Python callers a bounded 300-second subprocess budget. Every behavior assertion, expected value, setup operation and all 720 live simulation ticks remain unchanged. Both Python assertion ASTs and exact GD reconstruction are recorded; all other 4,871 frozen source files are unchanged. No gameplay, SSOT, ledger, migration credit or unrelated fixture is modified.

Both affected modules pass eight tests with zero failures/errors/skips. Their actual Godot calls exit zero at 124.96 and 169.36 seconds, each with one complete 29/29-true payload and empty stderr. Engine: `4.6.2.stable.official.71f334935`.

The repaired scene also passes all 29 values in a visible native non-headless Godot window. A real MCP client inspects the proof tree, confirms the named receiver and calls `is_inside_tree`; it does not redispatch the 720-tick proof. The fresh stdout payload and proof file agree. Runtime errors are empty, compiler warnings are retained separately, only the owned process is stopped, and port 7777 is then free.

Raw RED, unchanged-source timing instrumentation, preservation checks, targeted output and GUI/MCP transcript are archived under `evidence/2026-12-07-c06-power-should-consume-fixture-completion/`. The earlier pause-fixture report remains a historical measurement of its own tree; its then-unchanged power neighbor is the scene repaired here after this new RED.

The new complete integrated batch gate and publication remain pending. Main was refreshed and remains `c772d08ee7f2f409efde9138c6eb4bf237321f9e`. Commit this isolated fixture evidence locally, freeze the new candidate and run its mirror and full gate anew; neither the older 300-test RED nor this 400-test RED supplies a passing gate for the changed tree.
