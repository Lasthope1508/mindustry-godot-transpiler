extends Node

const save_io_state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- SaveIO.backupFileFor(Fi) (N2606):
	# SaveIO.backupFileFor(Fi) (SaveIO.java:114-116):
	#     public static Fi backupFileFor(Fi file){
	#         return file.sibling(file.name() + "-backup." + file.extension());
	#     }
	# Fi.sibling stays in the same parent directory
	# as the file. The proof drives the pure
	# function with ("saves", "campaign1", "msav")
	# and pins the backup path
	# "saves/campaign1-backup.msav" as a real
	# string in a one-key envelope.

	# The value is exactly the backup path.
	var result: Dictionary = save_io_state.source_save_io_backup_file_for_state("saves", "campaign1", "msav")
	proof["backup_file_for_appends_backup_suffix"] = result.get("backup_file") == "saves/campaign1-backup.msav"

	# The value keeps the parent path.
	proof["backup_file_for_keeps_parent_path"] = (result.get("backup_file") as String).begins_with("saves/")

	# The result is a real string.
	proof["backup_file_for_result_is_string"] = typeof(result.get("backup_file")) == TYPE_STRING

	# The result is a string, never an int.
	proof["backup_file_for_is_string_not_int"] = typeof(result.get("backup_file")) != TYPE_INT

	# The result carries exactly the one envelope key.
	proof["backup_file_for_returns_one_key_envelope"] = result.size() == 1 and result.has("backup_file")

	# The result carries the backup_file key.
	proof["backup_file_for_result_has_backup_file_key"] = result.has("backup_file")

	# The function reads no state, so repeated calls
	# agree exactly.
	var again: Dictionary = save_io_state.source_save_io_backup_file_for_state("saves", "campaign1", "msav")
	proof["backup_file_for_deterministic"] = again == result

	# A further call agrees as well -- the function
	# keeps no state between calls.
	var third: Dictionary = save_io_state.source_save_io_backup_file_for_state("saves", "campaign1", "msav")
	proof["backup_file_for_stateless_across_calls"] = third == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SaveIOBackupFileForProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
