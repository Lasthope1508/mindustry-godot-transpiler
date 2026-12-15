extends RefCounted
class_name SourceMapState

# Map.getHightScore() (N2613, Map.java:66-67):
#     public int getHightScore(){
#         return Core.settings.getInt("hiscore" + file.nameWithoutExtension() + tags.get("steamid", ""), 0);
#     }
# The settings read is precomputed: the frame
# carries the built key ("hiscore" + the file
# name without extension + the steamid tag)
# and the resolved getInt value with its 0
# default applied. The upstream "Hight"
# spelling is kept verbatim. Before name()
# (128) in Java order.
static func source_map_get_hight_score_state(settings_key: String, value: int) -> Dictionary:
	return {"hight_score": value}

# Map.safeTexture() (N2775, Map.java:70-72):
# own texture by identity with no ops when
# present; null takes the assets.get callee
# result and pins the verbatim path
# "sprites/error.png". Between getHightScore (66)
# and setHighScore (82) in Java order.
static func source_map_safe_texture_state(texture: Variant, error_texture: Variant) -> Dictionary:
	if texture == null:
		return {"texture": error_texture, "ops": [["assets_get", "sprites/error.png"]]}
	return {"texture": texture, "ops": []}

# Map.setHighScore(int) (N2744, Map.java:82-84): settings-put
# descriptor; GD builds the hiscore key from the file name
# without extension plus the steamid tag (empty default).
# Between getHightScore (66) and applyRules (87) in Java order.
static func source_map_set_high_score_state(file_name_without_extension: String, tags: Dictionary, score: int) -> Dictionary:
	var key: String = "hiscore" + file_name_without_extension + str(tags.get("steamid", ""))
	return {"settings_key": key, "score": score, "ops": [["settings_put", key, score]]}

# Map.applyRules(Gamemode) (N2744, Map.java:87-94): fresh Rules,
# mode defaults applied first, then the rules(out) callee result
# descriptor is returned with identity; the callee body is not
# ported. Between setHighScore (82) and filters (121).
static func source_map_apply_rules_state(mode: String, rules_result: Dictionary) -> Dictionary:
	return {"mode": mode, "ops": [["mode_apply", mode], ["rules"]], "rules": rules_result}

# Map.rules() (N2784, Map.java:97-99): delegate
# descriptor; fresh Rules base, callee result by
# identity; the rules(Rules) body is not ported.
# Between applyRules (87) and filters (121).
static func source_map_rules_state(rules_result: Dictionary) -> Dictionary:
	return {"rules": rules_result, "ops": [["new_rules"], ["rules"]], "base_fresh": true}

# Map.rules(Rules) (N2803, Map.java:101-118): JsonIO
# callee-result descriptor (F2 body not ported, main
# thread confirmed 2026-12-16); the tags hack string
# replacement runs in GD verbatim, serpulo+scorching
# becomes erekir, null planet becomes serpulo, empty
# spawns take the waves callee result, and any read
# failure logs and returns a fresh Rules. Between
# rules() (97) and filters (121).
static func source_map_rules_with_rules_state(tags: Dictionary, base: Dictionary, parsed: Variant, read_throws: bool, error: String, waves_result: Array) -> Dictionary:
	var replaced: String = str(tags.get("rules", "{}")).replace("teams:{2:{infiniteAmmo:true}},", "")
	var ops: Array = [["jsonio_read", "Rules", base, replaced]]
	if read_throws:
		ops.append(["log_err", error])
		return {"rules": {"fresh": true, "planet": "serpulo", "spawns": []}, "replaced_string": replaced, "ops": ops, "caught": true}
	var result: Dictionary = parsed.duplicate()
	if result.get("planet") == "serpulo" and result.get("has_scorching"):
		result["planet"] = "erekir"
	if result.get("planet") == null:
		result["planet"] = "serpulo"
	if result.get("spawns_empty"):
		result["spawns"] = waves_result
	return {"rules": result, "replaced_string": replaced, "ops": ops, "caught": false}

# Map.filters() (N2744, Map.java:121-126): the build-version /
# genfilters condition verbatim; legacy maps get the empty list,
# otherwise the precomputed readFilters result descriptor.
# Between applyRules (87) and name (128) in Java order.
static func source_map_filters_state(tags: Dictionary, read_filters_result: Array) -> Dictionary:
	var build: int = int(tags.get("build", -1))
	var genfilters: String = str(tags.get("genfilters", ""))
	if build < 83 and build != -1 and genfilters.is_empty():
		return {"filters": [], "legacy_empty": true, "ops": []}
	return {"filters": read_filters_result, "legacy_empty": false, "ops": [["read_filters", genfilters]]}

# Map.name() (N2589, Map.java:128-130):
#     public String name(){
#         return tag("name");
#     }
# A pure delegate into tag("name")
# (Map.java:152-154), which falls back to the
# precomputed bundle value "Unknown"
# (bundle.properties:456) when the "name" tag
# is missing, empty or whitespace-only. The
# frame carries the tags Dictionary and the
# precomputed unknown_text -- never the live
# Map. This is the FIRST function in this file
# -- the Map tag-chain home (draft C8-22 §4);
# later Map slices append after hasTag() in
# Java order.
static func source_map_name_state(tags: Dictionary, unknown_text: String) -> Dictionary:
	return {"name": source_map_tag_state("name", tags, unknown_text)["tag"]}

# Map.author() (N2589, Map.java:132-134):
#     public String author(){
#         return tag("author");
#     }
# A pure delegate into tag("author"), same
# fallback as name().
static func source_map_author_state(tags: Dictionary, unknown_text: String) -> Dictionary:
	return {"author": source_map_tag_state("author", tags, unknown_text)["tag"]}

# Map.description() (N2589, Map.java:136-138):
#     public String description(){
#         return tag("description");
#     }
# A pure delegate into tag("description"),
# same fallback as name().
static func source_map_description_state(tags: Dictionary, unknown_text: String) -> Dictionary:
	return {"description": source_map_tag_state("description", tags, unknown_text)["tag"]}

# arc Strings.stripColors (N2626, C8-28 SLOT-B5):
# Strings.java:190-213 + parseColorMarkup
# (arc Strings.java:228-256), frame decided in
# C8-25 7.1. Scans one char at a time; on "["
# tries to parse a color tag after it: "#"
# + 1-8 hex digits + "]" is stripped; "[["
# is an escape (keeps ONE "[" and re-examines
# the second "[" as a new tag); "[]" (pop) is
# stripped; a known color name + "]" is stripped
# only when the name is in the arc-default
# Colors table (Colors.java:55-103 reset():
# 38 UPPER names plus the lowercase
# no-underscore copy of each); an unknown name
# keeps the whole "[name]" literally; a "["
# at the end of the string is kept.
# Colors.get is an exact map lookup, so the
# match is case-sensitive ("[Red]" is NOT a
# tag). LIMIT: color names registered by mods
# at runtime (outside the arc-default table)
# are out of frame (C8-25 7.1).
const _STRIP_COLOR_NAMES := {
	"CLEAR": true, "BLACK": true, "WHITE": true, "LIGHT_GRAY": true, "GRAY": true, "DARK_GRAY": true, "LIGHT_GREY": true, "GREY": true, "DARK_GREY": true, "BLUE": true, "NAVY": true, "ROYAL": true, "SLATE": true, "SKY": true, "CYAN": true, "TEAL": true, "GREEN": true, "ACID": true, "LIME": true, "FOREST": true, "OLIVE": true, "YELLOW": true, "GOLD": true, "GOLDENROD": true, "ORANGE": true, "BROWN": true, "TAN": true, "BRICK": true, "RED": true, "SCARLET": true, "CRIMSON": true, "CORAL": true, "SALMON": true, "PINK": true, "MAGENTA": true, "PURPLE": true, "VIOLET": true, "MAROON": true,
	"clear": true, "black": true, "white": true, "lightgray": true, "gray": true, "darkgray": true, "lightgrey": true, "grey": true, "darkgrey": true, "blue": true, "navy": true, "royal": true, "slate": true, "sky": true, "cyan": true, "teal": true, "green": true, "acid": true, "lime": true, "forest": true, "olive": true, "yellow": true, "gold": true, "goldenrod": true, "orange": true, "brown": true, "tan": true, "brick": true, "red": true, "scarlet": true, "crimson": true, "coral": true, "salmon": true, "pink": true, "magenta": true, "purple": true, "violet": true, "maroon": true,
}


static func _is_hex_digit(ch: String) -> bool:
	return (ch >= "0" and ch <= "9") or (ch >= "a" and ch <= "f") or (ch >= "A" and ch <= "F")


static func _parse_color_markup(text: String, start: int) -> int:
	if start >= text.length():
		return -1
	var first: String = text.substr(start, 1)
	if first == "#":
		var j := start + 1
		while j < text.length():
			var ch: String = text.substr(j, 1)
			if ch == "]":
				if j < start + 2 or j > start + 9:
					break
				return j - start
			if not _is_hex_digit(ch):
				break
			j += 1
		return -1
	if first == "[":
		return -2
	if first == "]":
		return 0
	var j := start + 1
	while j < text.length():
		var ch: String = text.substr(j, 1)
		if ch != "]":
			j += 1
			continue
		if not _STRIP_COLOR_NAMES.has(text.substr(start, j - start)):
			return -1
		return j - start
	return -1


static func _strip_colors(text: String) -> String:
	var out := ""
	var i := 0
	while i < text.length():
		var c: String = text.substr(i, 1)
		if c == "[":
			var length := _parse_color_markup(text, i + 1)
			if length >= 0:
				i += length + 2
			else:
				out += c
				i += 1
		else:
			out += c
			i += 1
	return out

# Map.plainName() (N2626, Map.java:140-142):
#     public String plainName() {
#         return Strings.stripColors(name());
#     }
# A pure delegate into _strip_colors(name);
# the name value is precomputed by the frame
# (N2589).
static func source_map_plain_name_state(name: String) -> Dictionary:
	return {"plain_name": _strip_colors(name)}

# Map.plainAuthor() (N2626, Map.java:144-146):
#     public String plainAuthor(){
#         return Strings.stripColors(author());
#     }
# A pure delegate into _strip_colors(author);
# the author value is precomputed by the frame
# (N2589).
static func source_map_plain_author_state(author: String) -> Dictionary:
	return {"plain_author": _strip_colors(author)}

# Map.plainDescription() (N2626, Map.java:148-150):
#     public String plainDescription(){
#         return Strings.stripColors(description());
#     }
# A pure delegate into _strip_colors(description);
# the description value is precomputed by the
# frame (N2589).
static func source_map_plain_description_state(description: String) -> Dictionary:
	return {"plain_description": _strip_colors(description)}

# Map.tag(String) (N2589, Map.java:152-154):
#     public String tag(String name){
#         return hasTag(name) ? tags.get(name) : Core.bundle.get("unknown", "unknown");
#     }
# Delegates into hasTag(name); the fallback is
# the PRECOMPUTED unknown_text input -- the
# bundle VALUE "Unknown"
# (bundle.properties:456), never the lowercase
# bundle KEY "unknown" (that is the key passed
# to Core.bundle.get, not the value it
# returns). The GD ternary evaluates lazily, so
# tags[name] is only read when hasTag is true.
static func source_map_tag_state(name: String, tags: Dictionary, unknown_text: String) -> Dictionary:
	return {"tag": tags[name] if source_map_has_tag_state(name, tags)["has_tag"] else unknown_text}

# Map.hasTag(String) (N2589, Map.java:156-158):
#     public boolean hasTag(String name){
#         return tags.containsKey(name) && !tags.get(name).trim().isEmpty();
#     }
# True exactly when the key exists AND its
# value is not empty after trimming whitespace
# from both ends. Java short-circuits on &&, so
# .trim() only runs when the key exists; GD
# `and` short-circuits the same way, so
# strip_edges() never runs on a missing key.
# strip_edges() is the GD spelling of Java
# .trim() (main-thread decision).
static func source_map_has_tag_state(name: String, tags: Dictionary) -> Dictionary:
	return {"has_tag": tags.has(name) and str(tags[name]).strip_edges() != ""}

# Map.getSteamID() (N2590, Map.java:161-163):
#     public String getSteamID(){
#         return tags.get("steamid");
#     }
# A pure raw lookup: no hasTag guard, no
# fallback -- Java tags.get("steamid") returns
# null when the key is absent, and GD
# Dictionary.get("steamid") returns null the
# same way. The tags key is the lowercase one
# word "steamid" -- never snaked to "steam_id"
# on the tags-key side. This is the FIRST of
# the four steam-family functions in this file,
# after the N2589 tag-chain family, in Java
# order getSteamID -> steamTitle ->
# steamDescription -> steamTag.
static func source_map_get_steam_id_state(tags: Dictionary) -> Dictionary:
	return {"steam_id": tags.get("steamid")}

# Map.addSteamID(String) (Map.java:166-175, N2730):
# Frame: tags descriptors, editor-save and
# event flags; inputs not mutated. Between
# getSteamID (161) and removeSteamID (180).
static func source_map_add_steam_id_state(tags: Dictionary, editor_tags: Dictionary, id: String, editor_save_throws: bool) -> Dictionary:
	var result_tags: Dictionary = tags.duplicate()
	var result_editor: Dictionary = editor_tags.duplicate()
	result_tags["steamid"] = id
	result_editor["steamid"] = id
	return {"tags": result_tags, "editor_tags": result_editor, "editor_saved": not editor_save_throws, "log_error": editor_save_throws, "map_publish_event_fired": true}

# Map.removeSteamID() (Map.java:180-189, N2730):
# Frame: tags descriptors, editor-save flag;
# no publish event on remove. Before
# steamTitle (192).
static func source_map_remove_steam_id_state(tags: Dictionary, editor_tags: Dictionary, editor_save_throws: bool) -> Dictionary:
	var result_tags: Dictionary = tags.duplicate()
	var result_editor: Dictionary = editor_tags.duplicate()
	result_tags.erase("steamid")
	result_editor.erase("steamid")
	return {"tags": result_tags, "editor_tags": result_editor, "editor_saved": not editor_save_throws, "log_error": editor_save_throws, "map_publish_event_fired": false}

# Map.steamTitle() (N2590, Map.java:192-194):
#     public String steamTitle(){
#         return name();
#     }
# A pure delegate into name() (Map.java:128-130,
# N2589), which falls back to the precomputed
# bundle value "Unknown"
# (bundle.properties:456) when the "name" tag
# is missing, empty or whitespace-only.
static func source_map_steam_title_state(tags: Dictionary, unknown_text: String) -> Dictionary:
	return {"steam_title": source_map_name_state(tags, unknown_text)["name"]}

# Map.steamDescription() (N2590, Map.java:197-199):
#     public String steamDescription(){
#         return description();
#     }
# A pure delegate into description()
# (Map.java:136-138, N2589), same fallback as
# steamTitle().
static func source_map_steam_description_state(tags: Dictionary, unknown_text: String) -> Dictionary:
	return {"steam_description": source_map_description_state(tags, unknown_text)["description"]}

# Map.steamTag() (N2590, Map.java:202-204):
#     public String steamTag(){
#         return "map";
#     }
# A trivial-default constant: the Steam publish
# tag is always "map". The function takes no
# params (the N2486/N2422 zero-param
# precedent) -- do not invent an input for it.
static func source_map_steam_tag_state() -> Dictionary:
	return {"steam_tag": "map"}

# Map.previewFile() (N2595, Map.java:74-76):
#     public Fi previewFile(){
#         return Vars.mapPreviewDirectory.child((workshop ? file.parent().name() : file.nameWithoutExtension()) + "_v2.png");
#     }
# Vars.mapPreviewDirectory is the precomputed
# global preview directory (Vars.java:232,
# assigned at Vars.java:339 from
# dataDirectory.child("previews/")) -- the frame
# carries its path String, never the live Vars.
# Fi.child() joins with the platform separator
# (arc Fi.java:732, new File(file, name)); on
# Linux that is "/". The Java File constructor
# strips a trailing separator, so the frame
# directory never ends with "/". The ternary
# picks file.parent().name() for workshop maps
# and file.nameWithoutExtension() otherwise --
# both are precomputed String inputs. This is
# the FIRST of the three path-trio functions in
# this file, after the N2590 steam family, in
# Java order previewFile -> cacheFile -> toString.
static func source_map_preview_file_state(map_preview_directory: String, workshop: bool, file_parent_name: String, file_name_without_extension: String) -> Dictionary:
	return {"preview_file": map_preview_directory + "/" + (file_parent_name if workshop else file_name_without_extension) + "_v2.png"}

# Map.createSteamFolder(String) (N2757, Map.java:207-211):
# Frame: paths built in GD; one copy_to descriptor
# op, file by identity. Returns the PARENT
# directory, not the map file -- both paths are
# in the result so the difference is pinned.
# Before createSteamPreview (Java 214).
static func source_map_create_steam_folder_state(tmp_directory: String, id: String, file: Variant) -> Dictionary:
	var parent: String = tmp_directory + "/map_" + id
	var map_file: String = parent + "/map.msav"
	return {"parent": parent, "map_file": map_file, "ops": [{"op": "copy_to", "source": file, "destination": map_file}]}

# Map.createSteamPreview(String) (N2757, Map.java:214-217):
# Frame: GD computes the ternary condition from
# three precomputed bools and delegates the
# previewFile sibling with the effective flag;
# parent_name_used pins which leg fired. Before
# extraTags (Java 220).
static func source_map_create_steam_preview_state(map_preview_directory: String, workshop: bool, file_parent_exists: bool, file_parent_ext_png: bool, file_parent_name: String, file_name_without_extension: String) -> Dictionary:
	var parent_name_used: bool = workshop and file_parent_exists and file_parent_ext_png
	var preview: String = source_map_preview_file_state(map_preview_directory, parent_name_used, file_parent_name, file_name_without_extension)["preview_file"]
	return {"preview": preview, "parent_name_used": parent_name_used}

# Map.extraTags() (N2651, Map.java:220-223):
#     public Seq<String> extraTags(){
#         Gamemode mode = Gamemode.attack.valid(this) ? Gamemode.attack : Gamemode.survival;
#         return Seq.with(mode.name());
#     }
# Frame: the `Gamemode.attack.valid(this)` result is
# precomputed (the Gamemode validator lambda is NOT
# ported); GD only picks ["attack"] or ["survival"].
# DRAFT CORRECTION: the C8-30 draft described this
# method as `return tags == null ? new ObjectMap<>() :
# tags;` -- that body does not exist in the pinned
# upstream; the real body above is what is ported.
# Fourth of the thirteen N2651 bundled methods
# (Map.java:220), after createSteamPreview
# (Map.java:214) in Java order.
static func source_map_extra_tags_state(attack_valid: bool) -> Dictionary:
	return {"tags": ["attack"] if attack_valid else ["survival"]}

# Map.prePublish() (N2757, Map.java:226-232):
# Frame: author put into copies of tags and
# editor_tags (inputs never mutated); ops in Java
# order tags_put, editor_tags_put, editor_save;
# result always true. After extraTags (Java 220),
# before compareTo (235).
static func source_map_pre_publish_state(tags: Dictionary, editor_tags: Dictionary, player_name: String) -> Dictionary:
	var result_tags: Dictionary = tags.duplicate()
	var result_editor: Dictionary = editor_tags.duplicate()
	result_tags["author"] = player_name
	result_editor["author"] = player_name
	return {"tags": result_tags, "editor_tags": result_editor, "ops": [{"op": "tags_put", "key": "author", "value": player_name}, {"op": "editor_tags_put", "key": "author", "value": player_name}, {"op": "editor_save"}], "result": true}

# Map.compareTo(Map) (N2656, Map.java:235-243):
#     public int compareTo(Map map){
#         int work = -Boolean.compare(workshop, map.workshop);
#         if(work != 0) return work;
#         int type = -Boolean.compare(custom, map.custom);
#         if(type != 0) return type;
#         int modes = Boolean.compare(Gamemode.pvp.valid(this), Gamemode.pvp.valid(map));
#         if(modes != 0) return modes;
#
#         return Strings.stripColors(name()).compareTo(Strings.stripColors(map.name()));
#     }
# The three-stage Boolean.compare chain (workshop
# negated, custom negated, pvp valid) then the
# precomputed stripColors name compare. Java
# String.compareTo is magnitude, GD String.compare_to
# is sign-only, so the frame takes the precomputed
# compare int and GD never calls compare_to on the
# raw strings. Depends on ShuffleMode.valid (A2,
# N2651) + stripColors (N2626), both precomputed
# here. Fifth of the six N2656 bundled methods
# (Java 235), after extraTags (Java 220) in Java
# order. TRAP (negated stages): a workshop/custom
# map sorts BEFORE a non-workshop/non-custom one.
static func _bool_compare(a: bool, b: bool) -> int:
	return (1 if a else 0) - (1 if b else 0)

static func source_map_compare_to_state(workshop: bool, other_workshop: bool, custom: bool, other_custom: bool, pvp_valid: bool, other_pvp_valid: bool, stripped_name_compare: int) -> Dictionary:
	var work: int = -_bool_compare(workshop, other_workshop)
	if work != 0:
		return {"compare": work}
	var custom_cmp: int = -_bool_compare(custom, other_custom)
	if custom_cmp != 0:
		return {"compare": custom_cmp}
	var modes: int = _bool_compare(pvp_valid, other_pvp_valid)
	if modes != 0:
		return {"compare": modes}
	return {"compare": stripped_name_compare}

# Map.cacheFile() (N2595, Map.java:78-80):
#     public Fi cacheFile(){
#         return Vars.mapPreviewDirectory.child(workshop ? file.parent().name() + "-workshop-cache.dat" : file.nameWithoutExtension() + "-cache_v2.dat");
#     }
# Same frame as previewFile(): the precomputed
# preview-directory path, the workshop flag,
# and the two precomputed name inputs. The
# workshop branch appends "-workshop-cache.dat"
# to the parent name, the non-workshop branch
# appends "-cache_v2.dat" to the name without
# extension -- the SUFFIXES differ per branch,
# so the GD ternary keeps the whole branch
# expression on each side (lazy evaluation, so
# only the taken branch is built).
static func source_map_cache_file_state(map_preview_directory: String, workshop: bool, file_parent_name: String, file_name_without_extension: String) -> Dictionary:
	return {"cache_file": map_preview_directory + "/" + (file_parent_name + "-workshop-cache.dat" if workshop else file_name_without_extension + "-cache_v2.dat")}

# Map.toString() (N2595, Map.java:247-253):
#     public String toString(){
#         return "Map{" +
#         "file='" + file + '\'' +
#         ", custom=" + custom +
#         ", tags=" + tags +
#         '}';
#     }
# `file` is a Fi -- the frame carries its path
# String. `custom` is a bool, rendered
# "true"/"false" lowercase by Java
# String.valueOf(boolean); GD str(true) is
# "true" and str(false) is "false", and
# .to_lower() pins the lowercase spelling.
# `tags` is a StringMap -- the frame carries
# the PRECOMPUTED tags_string in arc
# ObjectMap.toString() format ({k=v, k=v},
# hash-table internal order, verified at
# arc-core ObjectMap.java:638-640); GD does NOT
# reproduce hash order, so the tags are never
# joined from a Dictionary here. This is NOT
# MappableContent.toString() (ctype, `return
# name;` -- N1784): a different class, a
# different return. This is the THIRD (last) of
# the three path-trio functions in this file.
static func source_map_to_string_state(file_path: String, custom: bool, tags_string: String) -> Dictionary:
	return {"to_string": "Map{file='" + file_path + "', custom=" + str(custom).to_lower() + ", tags=" + tags_string + "}"}
