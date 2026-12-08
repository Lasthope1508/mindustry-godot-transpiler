extends Node

const game_service_state := preload("res://src/game/SourceGameServiceState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- GameService.campaign() (N2628):
	#     private boolean campaign(){
	#         return Vars.state.isCampaign();
	#     }

	# TRAP: the frame carries precomputed values only -- no live object is read.

	# True passes through.
	proof["campaign_true_passthrough"] = game_service_state.source_game_service_campaign_state(true).get("campaign") == true

	# False passes through.
	proof["campaign_false_passthrough"] = game_service_state.source_game_service_campaign_state(false).get("campaign") == false

	# The result is a real bool.
	var result: Dictionary = game_service_state.source_game_service_campaign_state(true)
	proof["campaign_result_is_bool"] = typeof(result.get("campaign")) == TYPE_BOOL

	# The result is a bool, never an int.
	proof["campaign_is_bool_not_int"] = typeof(result.get("campaign")) != TYPE_INT

	# The result carries exactly the one envelope key.
	proof["campaign_returns_one_key_envelope"] = result.size() == 1 and result.has("campaign")

	# The result carries the campaign key.
	proof["campaign_result_has_campaign_key"] = result.has("campaign")

	# The function is deterministic.
	proof["campaign_deterministic"] = game_service_state.source_game_service_campaign_state(true) == result

	# The value is never null.
	proof["campaign_not_null"] = result.get("campaign") != null

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08GameServiceCampaignProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
