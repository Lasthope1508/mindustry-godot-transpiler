extends Node

const state := preload("res://src/game/SourceGameState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- EventType.UnitDamageEvent.set(Unit, Bullet) (N2699): core/src/mindustry/game/EventType.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var ev: Dictionary = {"marker": 7}
	var r: Dictionary = state.source_event_type_unit_damage_event_set_state("unit-1", "bullet-1", ev)
	proof["fields_stored"] = ev.get("unit") == "unit-1" and ev.get("bullet") == "bullet-1"
	proof["event_identity"] = is_same(r.get("event"), ev)
	proof["returns_this"] = r.get("unit") == "unit-1" and r.get("bullet") == "bullet-1"
	proof["other_field_kept"] = ev.get("marker") == 7
	var rn: Dictionary = state.source_event_type_unit_damage_event_set_state(null, null, ev)
	proof["nulls_stored"] = ev.get("unit") == null and ev.get("bullet") == null and is_same(rn.get("event"), ev)
	proof["key_count"] = r.size() == 3
	state.source_event_type_unit_damage_event_set_state("unit-2", "bullet-2", ev)
	proof["overwrite"] = ev.get("unit") == "unit-2" and ev.get("bullet") == "bullet-2"
	proof["event_size_kept"] = ev.size() == 3

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08EventTypeUnitDamageEventSetProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
