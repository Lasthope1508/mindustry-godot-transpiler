extends RefCounted
class_name SourceFileTreeState

# FileTree family (N2628 delegates; N2719 addFile,
# get/2 and clear). The frame carries files as
# descriptor path Strings and the files map as a
# Dictionary -- the live Fi object is never
# carried into the frame. Function order follows
# the Java order within the family.

# FileTree.addFile(String, Fi) (N2719,
# FileTree.java:20-21): registers the file under
# the path with every backslash normalized to a
# slash (Java String.replace(char, char) replaces
# every occurrence, GD String.replace does the
# same). GD duplicates the files Dictionary and
# returns the copy; the input is not mutated.
# First in Java order, before get (25).
static func source_file_tree_add_file_state(files: Dictionary, path: String, file: String) -> Dictionary:
	var out: Dictionary = files.duplicate()
	out[path.replace("\\", "/")] = file
	return {"files": out}

# FileTree.get(String) (FileTree.java:25-26):
#     public Fi get(String path){
#         return get(path, false);
#     }
# Delegates into get(String, boolean) with
# the search flag false (ported in N2719
# below). The frame carries the
# resolved file as a path String, or null
# when nothing was found -- Variant
# because it may be null.
static func source_file_tree_get_state(resolved_path) -> Dictionary:
	return {"file": resolved_path}

# FileTree.get(String, boolean) (N2719,
# FileTree.java:30-39): exact stored key wins,
# then the slash-prefixed key, then -- only when
# Core.files is null AND safe is false -- the
# headless Fi.get(path), else the internal file.
# The frame carries the files Dictionary, the
# safe flag and whether Core.files is null; the
# result names the branch that resolved it
# (stored, headless or internal) beside the
# descriptor path. Between get (25) and clear
# (43) in Java order.
static func source_file_tree_get_safe_state(files: Dictionary, path: String, safe: bool, core_files_null: bool) -> Dictionary:
	if files.has(path):
		return {"file": files[path], "kind": "stored"}
	elif files.has("/" + path):
		return {"file": files["/" + path], "kind": "stored"}
	elif core_files_null and not safe:
		return {"file": path, "kind": "headless"}
	else:
		return {"file": path, "kind": "internal"}

# FileTree.clear() (N2719, FileTree.java:43-44):
# empties ONLY the files map -- the loadedSounds
# and loadedMusic caches are not touched, which
# the frame pins by carrying all three
# Dictionaries through. GD returns a fresh empty
# files Dictionary and the two caches unchanged;
# inputs are not mutated. Between get/2 (30) and
# resolve (48) in Java order.
static func source_file_tree_clear_state(files: Dictionary, loaded_sounds: Dictionary, loaded_music: Dictionary) -> Dictionary:
	return {"files": {}, "loaded_sounds": loaded_sounds, "loaded_music": loaded_music}

# FileTree.resolve(String) (FileTree.java:48-49):
#     public Fi resolve(String fileName){
#         return get(fileName);
#     }
# Delegates into get/1 above: resolve is
# get with the file name. Same frame --
# the resolved file as a path String, or
# null when nothing was found. After
# get (25) in Java order.
static func source_file_tree_resolve_state(resolved_path) -> Dictionary:
	return {"file": resolved_path}

# FileTree.loadSound(String) (N2764,
# FileTree.java:56-71): headless returns
# Sounds.none descriptor, cache untouched; cache hit returns
# same token, supplier never runs; miss builds
# sounds/+name, .ogg wins over .mp3, neither
# warns and caches fresh token, otherwise
# asset_load + errored descriptor ops.
static func source_file_tree_load_sound_state(headless: bool, loaded_cache: Dictionary, name: String, ogg_exists: bool, mp3_exists: bool) -> Dictionary:
	if headless:
		return {"loaded_cache": loaded_cache, "sound": {"kind": "Sound", "name": name, "path": null}, "ops": [], "cached": false}
	if loaded_cache.has(name):
		return {"loaded_cache": loaded_cache, "sound": loaded_cache[name], "ops": [], "cached": true}
	var full_name: String = "sounds/" + name
	var path: Variant = null
	if ogg_exists:
		path = full_name + ".ogg"
	elif mp3_exists:
		path = full_name + ".mp3"
	var token: Dictionary = {"kind": "Sound", "name": name, "path": path}
	var cache: Dictionary = loaded_cache.duplicate()
	cache[name] = token
	if path == null:
		return {"loaded_cache": cache, "sound": token, "ops": [["log_warn", "Audio file not found: " + full_name + " (.mp3 or .ogg)"]], "cached": false}
	return {"loaded_cache": cache, "sound": token, "ops": [["asset_load", path, "Sound", "SoundParameter"], ["desc_errored", "print_stack_trace"]], "cached": false}

# FileTree.loadMusic(String) (N2764,
# FileTree.java:77-92): headless returns
# fresh Music descriptor, cache untouched; cache hit returns
# same token, supplier never runs; miss builds
# music/+name, .ogg wins over .mp3, neither
# warns and caches fresh token, otherwise
# asset_load + errored descriptor ops.
static func source_file_tree_load_music_state(headless: bool, loaded_cache: Dictionary, name: String, ogg_exists: bool, mp3_exists: bool) -> Dictionary:
	if headless:
		return {"loaded_cache": loaded_cache, "music": {"kind": "Music", "name": name, "path": null}, "ops": [], "cached": false}
	if loaded_cache.has(name):
		return {"loaded_cache": loaded_cache, "music": loaded_cache[name], "ops": [], "cached": true}
	var full_name: String = "music/" + name
	var path: Variant = null
	if ogg_exists:
		path = full_name + ".ogg"
	elif mp3_exists:
		path = full_name + ".mp3"
	var token: Dictionary = {"kind": "Music", "name": name, "path": path}
	var cache: Dictionary = loaded_cache.duplicate()
	cache[name] = token
	if path == null:
		return {"loaded_cache": cache, "music": token, "ops": [["log_warn", "Audio file not found: " + full_name + " (.mp3 or .ogg)"]], "cached": false}
	return {"loaded_cache": cache, "music": token, "ops": [["asset_load", path, "Music", "MusicParameter"], ["desc_errored", "print_stack_trace"]], "cached": false}


# FileTree.getAudioPath(String) (N2777): Frame: private;
# both tree.get descriptors first, ogg wins over mp3,
# neither warns verbatim and returns null; paths built in
# GD.
static func source_file_tree_get_audio_path_state(name: String, ogg_exists: bool, mp3_exists: bool) -> Dictionary:
	var ops: Array = [["tree_get", name + ".ogg"], ["tree_get", name + ".mp3"]]
	if ogg_exists:
		return {"ops": ops, "path": name + ".ogg", "warning": null}
	if mp3_exists:
		return {"ops": ops, "path": name + ".mp3", "warning": null}
	var warning := "Audio file not found: " + name + " (.mp3 or .ogg)"
	ops.append(["log_warn", warning])
	return {"ops": ops, "path": null, "warning": warning}
