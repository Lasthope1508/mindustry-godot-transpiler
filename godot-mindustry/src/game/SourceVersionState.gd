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
