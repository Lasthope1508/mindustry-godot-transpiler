extends RefCounted
class_name SourceModsState


# Mods spares (N2615, batch C8-27 SLOT-B1 -- Tier B).
# Four methods of Mods.java whose fields and callees
# are resolved by the frame: LoadedMod (Mods.java:1255)
# and ModMeta (Mods.java:1420) are static inner classes
# of Mods, so all four functions live in this one file.
# Function order follows the Java order: getModStrings
# (990), LoadedMod.isSupported (1323),
# LoadedMod.isOutdated (1338), ModMeta.shortDescription
# (1450).


# Mods.getModStrings() — Mods.java:990-991:
#     public Seq<String> getModStrings(){
#         return mods.select(l -> !l.meta.hidden && l.enabled()).map(l -> l.name + ":" + l.meta.version);
#     }
# Frame: the mods list is precomputed -- each entry is
# a Dictionary {hidden, enabled, name, version}, with
# hidden read from meta.hidden, enabled from
# LoadedMod.enabled(), name from LoadedMod.name and
# version from meta.version. The GD function performs
# the same select (not hidden, and enabled) and the
# same name:version mapping, preserving list order.
static func source_mods_get_mod_strings_state(mods: Array) -> Dictionary:
	var mod_strings: Array = []
	for entry in mods:
		if not entry["hidden"] and entry["enabled"]:
			mod_strings.append(entry["name"] + ":" + entry["version"])
	return {"mod_strings": mod_strings}


# Strict Integer.parseInt (java.lang.Integer), reproduced
# as a LOCAL helper for the Version.init parse below:
# an optional leading '-' or '+', at least one digit,
# digits only, and the value must fit int32 (a magnitude
# past 2147483647, or 2147483648 when negative, fails).
# Returns [parsed_ok, value]. This is NOT arc
# Strings.parseInt-with-default and NOT GDScript int()
# (which tolerates surrounding junk).
static func _java_parse_int(text: String) -> Array:
	if text.is_empty():
		return [false, 0]
	var negative: bool = false
	var limit: int = 2147483647
	var i: int = 0
	var first: String = text[0]
	if first == "-":
		negative = true
		limit = 2147483648
		i = 1
	elif first == "+":
		i = 1
	if i >= text.length():
		return [false, 0]
	var result: int = 0
	while i < text.length():
		var ch: String = text[i]
		if ch < "0" or ch > "9":
			return [false, 0]
		var digit: int = int(ch)
		if result > (limit - digit) / 10:
			return [false, 0]
		result = result * 10 + digit
		i += 1
	return [true, -result if negative else result]


# Version.init() build-string parse — Version.java:44-55:
#     if(map.get("build").contains(".")){
#         String[] split = map.get("build").split("\\.");
#         try{
#             build = Integer.parseInt(split[0]);
#             revision = Integer.parseInt(split[1]);
#         }catch(Throwable e){
#             e.printStackTrace();
#             build = -1;
#         }
#     }else{
#         build = Strings.canParseInt(map.get("build")) ? Integer.parseInt(map.get("build")) : -1;
#     }
# Reproduced as a LOCAL helper: the N2615 frame hands
# isSupported the game version as the raw build String
# (the version.properties build value, e.g. 140.1), and
# init() is the code that turns that String into the
# (build, revision) pair Version.isAtLeast(String)
# reads. init() itself is IO and is NOT ported; only
# this parse is reproduced. Java split drops trailing
# empty segments while GD split keeps them, but every
# divergence (a trailing dot, a lone dot, an empty
# middle segment) ends at a failed strict parse here,
# which is the same build = -1 outcome as the Java
# exception path; revision stays 0 whenever any part
# of the dotted parse fails.
static func _version_build_revision(build_string: String) -> Array:
	if build_string.contains("."):
		var split: PackedStringArray = build_string.split(".")
		var parsed_build: Array = _java_parse_int(split[0])
		var parsed_revision: Array = _java_parse_int(split[1]) if split.size() > 1 else [false, 0]
		if parsed_build[0] and parsed_revision[0]:
			return [parsed_build[1], parsed_revision[1]]
		return [-1, 0]
	var parsed: Array = _java_parse_int(build_string)
	if parsed[0]:
		return [parsed[1], 0]
	return [-1, 0]


# LoadedMod.isSupported() — Mods.java:1323-1329:
#     public boolean isSupported(){
#         //no unsupported mods on servers
#         if(headless) return true;
#
#         if(isOutdated() || isBlacklisted()) return false;
#
#         return Version.isAtLeast(meta.minGameVersion);
#     }
# Frame: headless (the Vars.headless static), the
# isOutdated() result (N2615 sibling below) and the
# isBlacklisted() result arrive precomputed, as do
# meta.minGameVersion (may be null) and the game
# version build String. The version comparison itself
# is NOT re-implemented: it delegates to the ported
# Version.isAtLeast(String) (N2552, itself a delegate
# into N2548), fed with the (build, revision) pair the
# Version.init parse above derives from the game
# version String. The callee guard (build <= 0 or a
# null/empty min version -> true) is inherited.
static func source_loaded_mod_is_supported_state(headless: bool, is_outdated: bool, is_blacklisted: bool, min_game_version, game_version: String) -> Dictionary:
	if headless:
		return {"is_supported": true}
	if is_outdated or is_blacklisted:
		return {"is_supported": false}
	var build_revision: Array = _version_build_revision(game_version)
	return {"is_supported": SourceVersionState.source_version_is_at_least_string_state(build_revision[0], build_revision[1], min_game_version)["is_at_least"]}


# Vars.minModGameVersion (Vars.java:53) and
# Vars.minJavaModGameVersion (Vars.java:55), read by
# LoadedMod.isOutdated() through the static import of
# mindustry.Vars.* (Mods.java:31). The values are
# pinned by the N2615 proof against these consts.
const MIN_MOD_GAME_VERSION: int = 136
const MIN_JAVA_MOD_GAME_VERSION: int = 154


# LoadedMod.isOutdated() — Mods.java:1338-1339:
#     public boolean isOutdated(){
#         return getMinMajor() < (isJava() ? minJavaModGameVersion : minModGameVersion) && !meta.legacyCompatible;
#     }
# Frame: getMinMajor() (meta.getMinMajor()), isJava()
# and the meta.legacyCompatible field arrive
# precomputed; the two thresholds are the Vars
# constants above. GDScript ternary is the lazy form,
# same branch selection as the Java ternary.
static func source_loaded_mod_is_outdated_state(min_major: int, is_java: bool, legacy_compatible: bool) -> Dictionary:
	return {"is_outdated": min_major < (MIN_JAVA_MOD_GAME_VERSION if is_java else MIN_MOD_GAME_VERSION) and not legacy_compatible}


# Vars.maxModSubtitleLength (Vars.java:177). The
# shortDescription frame receives max_len as an input;
# the proof passes this exact constant value.
const MAX_MOD_SUBTITLE_LENGTH: int = 40


# arc Strings.truncate(String, int, String) --
# arc-core/src/arc/util/Strings.java:92-94:
#     public static String truncate(String s, int length, String ellipsis){
#         return s.length() <= length ? s : s.substring(0, length) + ellipsis;
#     }
# Reproduced as a LOCAL helper (the callee is not
# ported as its own slice; precedent: the local
# semantic helpers of SourceVersionState.gd). Java
# length()/substring count UTF-16 code units while GD
# length()/substr count Unicode code points; the two
# agree on the BMP text this method truncates.
static func _strings_truncate(text: String, length: int, ellipsis: String) -> String:
	return text if text.length() <= length else text.substr(0, length) + ellipsis


# ModMeta.shortDescription() — Mods.java:1450-1451:
#     public String shortDescription(){
#         return Strings.truncate(subtitle == null ? (description == null || description.length() > maxModSubtitleLength ? "" : description) : subtitle, maxModSubtitleLength, "...");
#     }
# Frame: the subtitle and description fields arrive
# as-is (either may be null -- the parameters are
# untyped so null passes through and stays distinct
# from the empty string), and max_len is
# maxModSubtitleLength. Branch order is the Java
# ternary order: a non-null subtitle wins outright; a
# null subtitle falls back to the description only
# when it is non-null and NOT longer than max_len,
# else the empty string; the chosen string then goes
# through truncate (a no-op on the fallback branch,
# where the length is already within max_len).
static func source_mod_meta_short_description_state(subtitle, description, max_len: int) -> Dictionary:
	var base: String = ""
	if subtitle != null:
		base = subtitle
	elif description != null and description.length() <= max_len:
		base = description
	return {"short_description": _strings_truncate(base, max_len, "...")}
