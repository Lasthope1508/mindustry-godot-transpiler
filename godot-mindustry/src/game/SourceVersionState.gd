extends RefCounted
class_name SourceVersionState


# arc Strings.parseInt(String, int) (arc-core/src/arc/util/Strings.java:506-560),
# radix 10, start 0, end s.length() -- reproduced exactly as a LOCAL helper
# (the callee is NOT ported as its own slice, and the parse IS the core logic
# of Version.isAtLeast(int, int, String), so it is not a precomputed input;
# precedent: the local semantic helpers _java_float_string N2492 and
# _float32_bits N2496):
# - empty string -> default (len <= 0);
# - a leading '-' means negative (limit -2147483648), a leading '+' is allowed,
#   any other first char below '0' (space, '.', ...) -> default;
# - a lone sign with nothing after it -> default;
# - any non-digit char anywhere -> default (Character.digit(ch, 10) < 0);
# - int32 overflow -> default. The arc code accumulates the result as a
#   NON-POSITIVE number (result *= 10, then result -= digit) and rejects
#   when the magnitude would pass the limit; the check below is the same
#   bound on the positive magnitude, so no int64 overflow is possible no
#   matter how long the string is.
static func _strings_parse_int(value: String, default_value: int) -> int:
	if value.is_empty():
		return default_value
	var negative: bool = false
	var limit_magnitude: int = 2147483647
	var i: int = 0
	var first: String = value[0]
	if first < "0":
		if first == "-":
			negative = true
			limit_magnitude = 2147483648
		elif first != "+":
			return default_value
		if value.length() == 1:
			return default_value
		i = 1
	var result: int = 0
	while i < value.length():
		var ch: String = value[i]
		if ch < "0" or ch > "9":
			return default_value
		var digit: int = int(ch)
		if result > (limit_magnitude - digit) / 10:
			return default_value
		result = result * 10 + digit
		i += 1
	return -result if negative else result


# Version.init() (Version.java:30-56, N2839): Frame:
# entity/settings descriptor confirmed by main thread
# at numbering N2839. properties is the loaded
# ObjectMap descriptor; current holds the static field
# values before the call. Missing keys model Java
# map.get nulls, including the partial-assignment
# NullPointerExceptions. Build lines identical to
# other classes are descriptor results, not re-claimed.
static func _version_init_parse_int(value: String) -> Dictionary:
	if value.is_empty():
		return {"ok": false, "value": 0}
	var start: int = 0
	var negative: bool = false
	if value[0] == "-" or value[0] == "+":
		negative = value[0] == "-"
		start = 1
		if value.length() == 1:
			return {"ok": false, "value": 0}
	var magnitude: int = 0
	for i in range(start, value.length()):
		var c: String = value[i]
		if c < "0" or c > "9":
			return {"ok": false, "value": 0}
		magnitude = magnitude * 10 + int(c)
		if magnitude > 2147483648:
			return {"ok": false, "value": 0}
	if not negative and magnitude > 2147483647:
		return {"ok": false, "value": 0}
	return {"ok": true, "value": -magnitude if negative else magnitude}


static func source_version_init_state(context: Dictionary) -> Dictionary:
	var current: Dictionary = context.get("current", {})
	var result: Dictionary = {"type": current.get("type"), "number": current.get("number", 0), "modifier": current.get("modifier"), "commit_hash": current.get("commit_hash"), "build_date": current.get("build_date"), "is_steam": current.get("is_steam", false), "build": current.get("build", 0), "revision": current.get("revision", 0), "throws": false, "file_source": "", "ios_checked": false, "ops": []}
	if not context.get("enabled", true):
		return result
	var ios_checked: bool = false
	if context.get("is_android", false):
		result["file_source"] = "core_internal"
	else:
		ios_checked = true
		result["file_source"] = "core_internal" if context.get("is_ios", false) else "fi_internal"
	result["ios_checked"] = ios_checked
	result["ops"] = ["load_properties"]
	var props: Dictionary = context.get("properties", {})
	result["type"] = props.get("type")
	var parsed_number: Dictionary = _version_init_parse_int(props.get("number", "4"))
	if not parsed_number.get("ok"):
		result["throws"] = true
		return result
	result["number"] = parsed_number.get("value")
	result["modifier"] = props.get("modifier")
	result["commit_hash"] = props.get("commitHash", "unknown")
	result["build_date"] = props.get("buildDate", "unknown")
	if result["modifier"] == null:
		result["throws"] = true
		return result
	result["is_steam"] = String(result["modifier"]).contains("steam")
	if not props.has("build") or props.get("build") == null:
		result["throws"] = true
		return result
	var build_text: String = props.get("build")
	if build_text.contains("."):
		var split: Array = build_text.split(".")
		while split.size() > 0 and split[split.size() - 1] == "":
			split.pop_back()
		var ok: bool = split.size() >= 2
		var parsed_build: Dictionary = _version_init_parse_int(split[0]) if split.size() > 0 else {"ok": false}
		if ok and parsed_build.get("ok"):
			result["build"] = parsed_build.get("value")
			var parsed_revision: Dictionary = _version_init_parse_int(split[1])
			if parsed_revision.get("ok"):
				result["revision"] = parsed_revision.get("value")
			else:
				ok = false
		else:
			ok = false
		if not ok:
			result["ops"].append("print_stack_trace")
			result["build"] = -1
	else:
		result["build"] = _strings_parse_int(build_text, -2147483648) if _strings_parse_int(build_text, -2147483648) != -2147483648 else -1
	return result


# Version.isAtLeast(String) — Version.java:59-61:
#     /** @return whether the current game version is greater than the specified version string, e.g. "120.1"*/
#     public static boolean isAtLeast(String str){
#         return isAtLeast(build, revision, str);
#     }
# A pure delegate into source_version_is_at_least_state (N2548): build
# and revision are the Version static fields, passed here as parameters
# (current_build/current_revision), the same shape as buildString (N2549)
# and combined (N2550), whose static fields are parameters too. NO logic
# is copied -- the guard (build <= 0 || str == null || str.isEmpty() ->
# true), the first-dot rule, the branch asymmetry and the arc parse
# semantics all live in the callee. Placed BEFORE the 3-arg function in
# Java order (Version.java 59 precedes 64).
static func source_version_is_at_least_string_state(current_build: int, current_revision: int, version_string) -> Dictionary:
	return source_version_is_at_least_state(current_build, current_revision, version_string)


# Version.isAtLeast(int, int, String) — Version.java:64-74:
#     public static boolean isAtLeast(int build, int revision, String str){
#         if(build <= 0 || str == null || str.isEmpty()) return true;
#
#         int dot = str.indexOf('.');
#         if(dot != -1){
#             int major = Strings.parseInt(str.substring(0, dot), 0), minor = Strings.parseInt(str.substring(dot + 1), 0);
#             return build > major || (build == major && revision >= minor);
#         }else{
#             return build >= Strings.parseInt(str, 0);
#         }
#     }
# A pure function: build/revision are parameters of the method itself (not
# static fields of another class), so no extra frame input is needed.
# TRAP (guard order): build <= 0 returns true EVEN when str is null or
# empty -- the guard is evaluated first, all three conditions together,
# before any parse (GDScript `or` short-circuits, same as Java ||).
# TRAP (first dot): indexOf('.') is the FIRST dot -- "120.1.2" parses minor
# from "1.2" (fails -> default 0), "120." parses minor from "" (-> 0),
# ".5" parses major from "" (-> 0).
# TRAP (branch asymmetry): the dotted branch returns build > major ||
# (build == major && revision >= minor) while the no-dot branch returns
# build >= parse(str) -- the `=` sits on build in the no-dot branch and
# on revision (only when build == major) in the dotted branch.
# TRAP (arc parse, NOT GDScript int()): " 120" (leading space) -> default
# 0, "+120" -> 120, a 12-digit overflow -> default 0.
static func source_version_is_at_least_state(build: int, revision: int, version_string) -> Dictionary:
	if build <= 0 or version_string == null or (version_string is String and version_string.is_empty()):
		return {"is_at_least": true}
	var dot: int = version_string.find(".")
	if dot != -1:
		var major: int = _strings_parse_int(version_string.substr(0, dot), 0)
		var minor: int = _strings_parse_int(version_string.substr(dot + 1), 0)
		return {"is_at_least": build > major or (build == major and revision >= minor)}
	return {"is_at_least": build >= _strings_parse_int(version_string, 0)}


# Version.buildString() — Version.java:76-78:
#     public static String buildString(){
#         return build < 0 ? "custom" : build + (revision == 0 ? "" : "." + revision);
#     }
# A pure function: build/revision are the Version static fields, passed here
# as parameters (the same shape as isAtLeast N2548, whose build and revision
# are method parameters). Java int-to-string concat, no padding
# (GDScript str(int) is the same plain decimal).
# TRAP (any negative): the condition is build < 0 -- EVERY negative build
# returns "custom", unlike combined() (Version.java:81, N2550) which checks
# build == -1 exactly; build -2 takes the long branch there but "custom"
# here. TRAP (build 0): build = 0 returns "0", NOT "custom" -- only
# negatives are custom. TRAP (revision 0): revision == 0 means NO suffix,
# so (120, 0) -> "120". TRAP (negative revision): revision != 0 still takes
# the suffix branch, so (120, -1) -> "120.-1" -- the ternary tests revision
# == 0 only.
static func source_version_build_string_state(build: int, revision: int) -> Dictionary:
	if build < 0:
		return {"build_string": "custom"}
	return {"build_string": str(build) + ("" if revision == 0 else "." + str(revision))}


# Version.combined() — Version.java:81-86:
#     /** get menu version without colors */
#     public static String combined(){
#         if(build == -1){
#             return "custom build";
#         }
#         return (type.equals("official") ? modifier : type) + " build " + build + (revision == 0 ? "" : "." + revision) + (commitHash.equals("unknown") ? "" : " (" + commitHash + ")");
#     }
# A pure function: type/modifier/build/revision/commitHash are the Version
# static fields, passed here as parameters (the same shape as isAtLeast
# N2548 and buildString N2549). Java int-to-string concat, no padding
# (GDScript str(int) is the same plain decimal).
# TRAP (== -1 exactly): the custom branch is build == -1 ONLY -- build -2
# takes the LONG branch, unlike buildString (Version.java:77, N2549) which
# checks build < 0. TRAP (label): the label is modifier when type ==
# "official", otherwise type itself. TRAP (revision 0): revision == 0
# means NO suffix. TRAP (negative revision): revision != 0 still takes the
# suffix branch, so (120, -1) -> "120.-1" in the long branch. TRAP (commit
# hash): commitHash is appended only when it is not "unknown", as
# " (" + commitHash + ")".
static func source_version_combined_state(type: String, modifier: String, build: int, revision: int, commit_hash: String) -> Dictionary:
	if build == -1:
		return {"combined": "custom build"}
	var label: String = modifier if type == "official" else type
	return {"combined": label + " build " + str(build) + ("" if revision == 0 else "." + str(revision)) + ("" if commit_hash == "unknown" else " (" + commit_hash + ")")}
