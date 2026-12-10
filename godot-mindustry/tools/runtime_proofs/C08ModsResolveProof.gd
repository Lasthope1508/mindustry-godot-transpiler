extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Mods.resolve(String, ModResolutionContext) (N2665):
	# mod/Mods.java:
	# private boolean resolve(String element, ModResolutionContext context){
	# context.visited.add(element);
	# for(final var dependency : context.dependencies.get(element)){
	# if(context.visited.contains(dependency.name) && !context.ordered.contains(dependency.name)){
	# context.invalid.put(dependency.name, ModState.circularDependencies);
	# return false;
	# }else if(context.dependencies.containsKey(dependency.name)){
	# if(((!context.ordered.contains(dependency.name) && !resolve(dependency.name, context)) || !Core.settings.getBool("mod-" + dependency.name + "-enabled", true)) && dependency.required){
	# context.invalid.put(element, ModState.incompleteDependencies);
	# return false;
	# }
	# }else if(dependency.required){
	# context.invalid.put(element, ModState.missingDependencies);
	# return false;
	# }
	# }
	# if(!context.ordered.contains(element)){
	# context.ordered.add(element);
	# }
	# return true;
	# }
	# Vectors cross-checked against an independent Python
	# implementation of the same Java algorithm (2026-12-10).

	# No dependencies: resolves true, element ordered.
	var simple: Dictionary = state.source_mods_resolve_state("X", {"dependencies": {"X": []}, "ordered": [], "visited": [], "invalid": {}}, {})
	var simple_context: Dictionary = simple.get("context", {})
	proof["resolve_simple_no_deps"] = bool(simple.get("result", false)) and simple_context.get("ordered", []) == ["X"] and simple_context.get("invalid", {}) == {}

	# Already ordered: resolves true, no duplicate in ordered.
	var already: Dictionary = state.source_mods_resolve_state("X", {"dependencies": {"X": []}, "ordered": ["X"], "visited": [], "invalid": {}}, {})
	var already_context: Dictionary = already.get("context", {})
	proof["resolve_already_ordered"] = bool(already.get("result", false)) and already_context.get("ordered", []) == ["X"]

	# Circular pair A <-> B from A: false; the circular mark is
	# overwritten by incompleteDependencies (Java put order).
	var circular: Dictionary = state.source_mods_resolve_state("A", {"dependencies": {"A": [{"name": "B", "required": true}], "B": [{"name": "A", "required": true}]}, "ordered": [], "visited": [], "invalid": {}}, {})
	var circular_context: Dictionary = circular.get("context", {})
	proof["resolve_circular_pair"] = not bool(circular.get("result", true)) and circular_context.get("ordered", []) == [] and circular_context.get("invalid", {}) == {"A": "incompleteDependencies"}

	# Hard dependency on a missing mod: false, missingDependencies.
	var missing_hard: Dictionary = state.source_mods_resolve_state("X", {"dependencies": {"X": [{"name": "M", "required": true}]}, "ordered": [], "visited": [], "invalid": {}}, {})
	var missing_hard_context: Dictionary = missing_hard.get("context", {})
	proof["resolve_missing_hard"] = not bool(missing_hard.get("result", true)) and missing_hard_context.get("invalid", {}) == {"X": "missingDependencies"}

	# Soft dependency on a missing mod is skipped: true, ordered.
	var missing_soft: Dictionary = state.source_mods_resolve_state("X", {"dependencies": {"X": [{"name": "M", "required": false}]}, "ordered": [], "visited": [], "invalid": {}}, {})
	var missing_soft_context: Dictionary = missing_soft.get("context", {})
	proof["resolve_missing_soft"] = bool(missing_soft.get("result", false)) and missing_soft_context.get("ordered", []) == ["X"] and missing_soft_context.get("invalid", {}) == {}

	# Hard dependency disabled in settings: false, the disabled
	# dependency itself still lands in ordered (recursion first).
	var disabled_hard: Dictionary = state.source_mods_resolve_state("X", {"dependencies": {"X": [{"name": "Y", "required": true}], "Y": []}, "ordered": [], "visited": [], "invalid": {}}, {"Y": false})
	var disabled_hard_context: Dictionary = disabled_hard.get("context", {})
	proof["resolve_disabled_hard"] = not bool(disabled_hard.get("result", true)) and disabled_hard_context.get("ordered", []) == ["Y"] and disabled_hard_context.get("invalid", {}) == {"X": "incompleteDependencies"}

	# Soft dependency disabled in settings: true, both ordered.
	var disabled_soft: Dictionary = state.source_mods_resolve_state("X", {"dependencies": {"X": [{"name": "Y", "required": false}], "Y": []}, "ordered": [], "visited": [], "invalid": {}}, {"Y": false})
	var disabled_soft_context: Dictionary = disabled_soft.get("context", {})
	proof["resolve_disabled_soft"] = bool(disabled_soft.get("result", false)) and disabled_soft_context.get("ordered", []) == ["Y", "X"]

	# Nested chain A -> B -> C resolves leaves first.
	var chain: Dictionary = state.source_mods_resolve_state("A", {"dependencies": {"A": [{"name": "B", "required": true}], "B": [{"name": "C", "required": true}], "C": []}, "ordered": [], "visited": [], "invalid": {}}, {})
	var chain_context: Dictionary = chain.get("context", {})
	proof["resolve_nested_chain"] = bool(chain.get("result", false)) and chain_context.get("ordered", []) == ["C", "B", "A"]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ModsResolveProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
