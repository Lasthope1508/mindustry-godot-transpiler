extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TypeIO.readAbilities(Reads, Ability[]) (N2654):
	# TypeIO.java:315-330:
	# public static Ability[] readAbilities(Reads read, Ability[] abilities){
	# byte len = read.b();
	# if(len != abilities.length){
	# abilities = new Ability[len];
	# for(int i = 0; i < len; i++) abilities[i] = new EmptyDataAbility();
	# }
	# for(int i = 0; i < len; i++){
	# float data = read.f();
	# if(abilities.length > i){
	# abilities[i].data = data;
	# }
	# }
	# return abilities;
	# }
	# Frame: the GD function receives the
	# already-read byte length, the precomputed
	# ability array and the already-read data
	# floats. When the length differs from the
	# array size the result is a fresh array of
	# EmptyDataAbility entries; otherwise the
	# existing entries keep their kind and only
	# their data is overwritten.

	var realloc: Dictionary = state.source_type_io_read_abilities_array_state(2, [], [1.5, 2.5])
	proof["abilities_realloc_is_empty_data"] = realloc.get("abilities")[0].get("kind") == "EmptyDataAbility" and realloc.get("abilities")[0].get("data") == 1.5 and realloc.get("abilities")[1].get("data") == 2.5
	var kept: Dictionary = state.source_type_io_read_abilities_array_state(2, [{"kind": "ShieldAbility", "data": 0.0}, {"kind": "MoveAbility", "data": 9.0}], [3.0, 4.0])
	proof["abilities_same_length_keeps_kind"] = kept.get("abilities")[0].get("kind") == "ShieldAbility" and kept.get("abilities")[1].get("kind") == "MoveAbility"
	proof["abilities_data_is_set"] = kept.get("abilities")[0].get("data") == 3.0 and kept.get("abilities")[1].get("data") == 4.0
	proof["abilities_empty_is_empty"] = state.source_type_io_read_abilities_array_state(0, [], []).get("abilities") == []
	proof["abilities_returns_one_key_envelope"] = realloc.size() == 1 and realloc.has("abilities")
	proof["abilities_result_has_abilities_key"] = realloc.has("abilities")
	var again: Dictionary = state.source_type_io_read_abilities_array_state(2, [], [1.5, 2.5])
	proof["abilities_deterministic"] = again == realloc
	var third: Dictionary = state.source_type_io_read_abilities_array_state(2, [], [1.5, 2.5])
	proof["abilities_stateless_across_calls"] = third == realloc

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOReadAbilitiesArrayProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
