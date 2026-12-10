extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Mods.resolveDependencies(Seq) (N2665):
	# mod/Mods.java:
	# public OrderedMap<String, ModState> resolveDependencies(Seq<ModMeta> metas){
	# var context = new ModResolutionContext();
	# ... hard deps (required=true) + soft deps (required=false)
	# per meta, keyed by meta.internalName ...
	# for(var key : context.dependencies.keys()){
	# if(context.ordered.contains(key)){ continue; }
	# resolve(key, context);
	# context.visited.clear();
	# }
	# ... ordered -> ModState.enabled, then putAll(invalid) ...
	# return result;
	# Vectors cross-checked against an independent Python
	# implementation of the same Java algorithm (2026-12-10).

	# Linear chain A -> B -> C resolves leaves first.
	var linear: Dictionary = state.source_mods_resolve_dependencies_state(
		[{"internal_name": "A", "dependencies": ["B"], "soft_dependencies": []},
		{"internal_name": "B", "dependencies": ["C"], "soft_dependencies": []},
		{"internal_name": "C", "dependencies": [], "soft_dependencies": []}],
		["A", "B", "C"], {})
	var linear_result: Dictionary = linear.get("result", {})
	proof["resolve_deps_linear_chain"] = linear_result == {"C": "enabled", "B": "enabled", "A": "enabled"} and linear_result.keys() == ["C", "B", "A"]

	# Independent mods follow the frame-supplied key order, not metas order.
	var key_order: Dictionary = state.source_mods_resolve_dependencies_state(
		[{"internal_name": "A", "dependencies": [], "soft_dependencies": []},
		{"internal_name": "B", "dependencies": [], "soft_dependencies": []}],
		["B", "A"], {})
	var key_order_result: Dictionary = key_order.get("result", {})
	proof["resolve_deps_key_order"] = key_order_result == {"B": "enabled", "A": "enabled"} and key_order_result.keys() == ["B", "A"]

	# A hard dependency on a missing mod marks the mod missingDependencies.
	var missing_hard: Dictionary = state.source_mods_resolve_dependencies_state(
		[{"internal_name": "A", "dependencies": ["M"], "soft_dependencies": []}],
		["A"], {})
	proof["resolve_deps_missing_hard"] = missing_hard.get("result", {}) == {"A": "missingDependencies"}

	# A soft dependency on a missing mod is skipped; the mod is enabled.
	var missing_soft: Dictionary = state.source_mods_resolve_dependencies_state(
		[{"internal_name": "A", "dependencies": [], "soft_dependencies": ["M"]}],
		["A"], {})
	proof["resolve_deps_missing_soft"] = missing_soft.get("result", {}) == {"A": "enabled"}

	# Circular hard dependencies mark both mods incompleteDependencies.
	var circular: Dictionary = state.source_mods_resolve_dependencies_state(
		[{"internal_name": "A", "dependencies": ["B"], "soft_dependencies": []},
		{"internal_name": "B", "dependencies": ["A"], "soft_dependencies": []}],
		["A", "B"], {})
	proof["resolve_deps_circular"] = circular.get("result", {}) == {"A": "incompleteDependencies", "B": "incompleteDependencies"}

	# A hard dependency disabled in settings marks the dependent incomplete;
	# the disabled mod itself still resolves to enabled (Java orders it
	# through the recursion before the settings check fires).
	var disabled_hard: Dictionary = state.source_mods_resolve_dependencies_state(
		[{"internal_name": "A", "dependencies": ["B"], "soft_dependencies": []},
		{"internal_name": "B", "dependencies": [], "soft_dependencies": []}],
		["A", "B"], {"B": false})
	proof["resolve_deps_disabled_hard"] = disabled_hard.get("result", {}) == {"B": "enabled", "A": "incompleteDependencies"}

	# A soft dependency disabled in settings does not block the dependent.
	var disabled_soft: Dictionary = state.source_mods_resolve_dependencies_state(
		[{"internal_name": "A", "dependencies": [], "soft_dependencies": ["B"]},
		{"internal_name": "B", "dependencies": [], "soft_dependencies": []}],
		["A", "B"], {"B": false})
	proof["resolve_deps_disabled_soft"] = disabled_soft.get("result", {}) == {"B": "enabled", "A": "enabled"}

	# Invalid entries land after ordered entries (the putAll order).
	var invalid_after: Dictionary = state.source_mods_resolve_dependencies_state(
		[{"internal_name": "A", "dependencies": ["M"], "soft_dependencies": []},
		{"internal_name": "B", "dependencies": [], "soft_dependencies": []}],
		["A", "B"], {})
	var invalid_after_result: Dictionary = invalid_after.get("result", {})
	proof["resolve_deps_invalid_after_ordered"] = invalid_after_result == {"B": "enabled", "A": "missingDependencies"} and invalid_after_result.keys() == ["B", "A"]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ModsResolveDependenciesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
