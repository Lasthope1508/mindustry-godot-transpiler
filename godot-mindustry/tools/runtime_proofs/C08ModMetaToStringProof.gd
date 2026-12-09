extends Node

const mods_state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# Mods.ModMeta.toString() (N2644):
# Mods.ModMeta.toString() (Mods.java:1473-1491):
#     public String toString(){
#         return "ModMeta{" +
#         "name='" + name + '\'' +
#         ", minGameVersion='" + minGameVersion + '\'' +
#         ", displayName='" + displayName + '\'' +
#         ", author='" + author + '\'' +
#         ", description='" + description + '\'' +
#         ", subtitle='" + subtitle + '\'' +
#         ", version='" + version + '\'' +
#         ", main='" + main + '\'' +
#         ", repo='" + repo + '\'' +
#         ", dependencies=" + dependencies +
#         ", softDependencies=" + softDependencies +
#         ", hidden=" + hidden +
#         ", java=" + java +
#         ", texturescale=" + texturescale +
#         ", pregenerated=" + pregenerated +
#         '}';
#     }
# Frame: the nine String fields arrive as-is (any may be
# null -- untyped so null passes through; Java concat prints
# null as "null" and GD str(null) does the same);
# dependencies/softDependencies arrive precomputed as their
# Java Seq toString text; texturescale arrives preformatted
# as Java Float.toString text (GD str(1.0) is "1" but Java
# prints "1.0").

	proof['to_string_value'] = mods_state.source_mod_meta_to_string_state("test-mod", "146", "Test Mod", "Author", "A test mod.", "Test", "1.0.0", "Main", "user/repo", "[dep1, dep2]", "[]", false, true, "1.0", false).get("to_string") == "ModMeta{name='test-mod', minGameVersion='146', displayName='Test Mod', author='Author', description='A test mod.', subtitle='Test', version='1.0.0', main='Main', repo='user/repo', dependencies=[dep1, dep2], softDependencies=[], hidden=false, java=true, texturescale=1.0, pregenerated=false}"
	proof['to_string_is_string'] = typeof(mods_state.source_mod_meta_to_string_state("test-mod", "146", "Test Mod", "Author", "A test mod.", "Test", "1.0.0", "Main", "user/repo", "[dep1, dep2]", "[]", false, true, "1.0", false).get("to_string")) == TYPE_STRING
	proof['to_string_idempotent'] = mods_state.source_mod_meta_to_string_state("test-mod", "146", "Test Mod", "Author", "A test mod.", "Test", "1.0.0", "Main", "user/repo", "[dep1, dep2]", "[]", false, true, "1.0", false) == mods_state.source_mod_meta_to_string_state("test-mod", "146", "Test Mod", "Author", "A test mod.", "Test", "1.0.0", "Main", "user/repo", "[dep1, dep2]", "[]", false, true, "1.0", false)
	proof['to_string_returns_string'] = typeof(mods_state.source_mod_meta_to_string_state("test-mod", "146", "Test Mod", "Author", "A test mod.", "Test", "1.0.0", "Main", "user/repo", "[dep1, dep2]", "[]", false, true, "1.0", false).get("to_string")) == TYPE_STRING
	proof['to_string_result_has_key'] = mods_state.source_mod_meta_to_string_state("test-mod", "146", "Test Mod", "Author", "A test mod.", "Test", "1.0.0", "Main", "user/repo", "[dep1, dep2]", "[]", false, true, "1.0", false).has("to_string")
	proof['to_string_result_size_one'] = mods_state.source_mod_meta_to_string_state("test-mod", "146", "Test Mod", "Author", "A test mod.", "Test", "1.0.0", "Main", "user/repo", "[dep1, dep2]", "[]", false, true, "1.0", false).size() == 1
	proof['to_string_null_fields'] = mods_state.source_mod_meta_to_string_state(null, null, null, null, null, null, null, null, null, "[]", "[]", false, false, "1.0", false).get("to_string") == "ModMeta{name='null', minGameVersion='null', displayName='null', author='null', description='null', subtitle='null', version='null', main='null', repo='null', dependencies=[], softDependencies=[], hidden=false, java=false, texturescale=1.0, pregenerated=false}"
	proof['to_string_texturescale'] = mods_state.source_mod_meta_to_string_state("x", "0", "x", "x", "x", "x", "x", "x", "x", "[]", "[]", false, false, "0.5", false).get("to_string").contains(", texturescale=0.5,")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ModMetaToStringProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
