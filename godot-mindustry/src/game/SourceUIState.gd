extends RefCounted
class_name SourceUIState


# UI.loadColors() (N2815, UI.java:98-104):
# entity descriptor -- the palette colors are
# precomputed inputs, put ops run in exact Java
# order and overwrite existing keys while other
# keys are kept; the highlight is a copy of the
# accent lerped toward white, so the accent
# input itself is never mutated. Frame
# confirmed by main thread at numbering
# 2026-12-16: entity/atlas descriptor.
static func source_ui_load_colors_state(colors: Dictionary, accent: Color, stat: Color, negative_stat: Color) -> Dictionary:
	var result: Dictionary = colors.duplicate()
	result["accent"] = accent
	result["unlaunched"] = Color.html("8982ed")
	result["highlight"] = accent.lerp(Color.WHITE, 0.3)
	result["stat"] = stat
	result["negstat"] = negative_stat
	return {"colors": result, "ops": [["colors_put", "accent"], ["colors_put", "unlaunched"], ["colors_put", "highlight"], ["colors_put", "stat"], ["colors_put", "negstat"]]}

# UI.getDependencies() (N2628, UI.java:152-153):
#     public Seq<AssetDescriptor> getDependencies(){
#         return Seq.with(new AssetDescriptor<>(Control.class), new AssetDescriptor<>("outline", Font.class), new AssetDescriptor<>("default", Font.class), new AssetDescriptor<>(Mods.class));
#     }
# A constant descriptor list: the UI's load
# dependencies. Descriptors travel as
# precomputed Strings -- "name" for a class
# descriptor, "name:Type" for a named typed
# descriptor -- verbatim from the Java body.
# Zero-param constant. Before getIcon (278)
# in Java order.
static func source_ui_get_dependencies_state() -> Dictionary:
	return {"dependencies": ["Control", "outline:Font", "default:Font", "Mods"]}

# UI.getIcon(String) (N2613, UI.java:278-279):
#     public TextureRegionDrawable getIcon(String name){
#         if(Icon.icons.containsKey(name)) return Icon.icons.get(name);
#         return Core.atlas.getDrawable("error");
#     }
# Drawables travel as names: the frame carries
# the Icon.icons membership test, the icon
# drawable name and the atlas error drawable
# name, all precomputed. First function in
# this file.
static func source_ui_get_icon_state(name: String, icon_present: bool, icon: String, atlas_drawable: String) -> Dictionary:
	return {"icon": icon if icon_present else atlas_drawable}

# UI.getIcon(String, String) (N2613, UI.java:283-284):
#     public TextureRegionDrawable getIcon(String name, String def){
#         if(Icon.icons.containsKey(name)) return Icon.icons.get(name);
#         return getIcon(def);
#     }
# This overload does NOT fall back to the
# atlas drawable directly -- it recurses into
# getIcon(def), whose result the frame carries
# precomputed. After getIcon(String) in Java
# order.
static func source_ui_get_icon_string_state(name: String, def: String, icon_present: bool, icon: String, fallback_icon: String) -> Dictionary:
	return {"icon": icon if icon_present else fallback_icon}

# UI.loadAnd(Runnable) (N2794, UI.java:288-290):
# delegate to the text overload with the
# verbatim default text; Runnable is a
# descriptor token. Before loadAnd(String,
# Runnable) (292) in Java order.
static func source_ui_load_and_delegate_state(call: Variant) -> Dictionary:
	return {"ops": [["load_and", "@loading", call]], "text": "@loading"}


# UI.loadAnd(String, Runnable) (N2794,
# UI.java:292-298): loadfrag show, then a
# 7f run-task running the call and hiding
# the fragment. Descriptor ops in Java
# order. Before hasAnnouncement (616).
static func source_ui_load_and_text_state(text: String, call: Variant) -> Dictionary:
	return {"ops": [["loadfrag_show", text], ["run_task", 7.0], ["call_run", call], ["loadfrag_hide"]], "delay": 7.0}


# UI.hasAnnouncement() (N2628, UI.java:616-617):
#     public boolean hasAnnouncement(){
#         return lastAnnouncement != null && lastAnnouncement.parent != null;
#     }
# Two precomputed bools: the last
# announcement exists, and it is attached
# to the scene graph (has a parent). The
# scene-graph state itself is not modelled.
# After getIcon(String, String) (283) in
# Java order.
static func source_ui_has_announcement_state(announcement_present: bool, has_parent: bool) -> Dictionary:
	return {"has_announcement": announcement_present and has_parent}

# UI.formatIcons(String) (N2641, UI.java:736-760):
#     public static String formatIcons(String s){
#         if(!s.contains(":")) return s;
#         ...
#         return changed ? buffer.toString() : s;
#     }
# Tokenizer over ":" -- even tokens are literal text, odd tokens
# are icon candidates looked up in Iconc.codes, with a Fonts
# unicode-name fallback; an unmatched candidate is written back
# with its ":" and the next token is still tried as a candidate
# (checkIcon stays true). Both lookup tables travel precomputed
# (icon_codes: token -> char code, unicode_strs: token -> String).
# Java String.split(":") drops trailing empty strings; GDScript
# String.split keeps them, so trailing empties are trimmed before
# the loop. After hasAnnouncement (616) in Java order.
static func source_ui_format_icons_state(s: String, icon_codes: Dictionary, unicode_strs: Dictionary) -> Dictionary:
	if not s.contains(":"):
		return {"formatted": s}
	var buffer: String = ""
	var changed: bool = false
	var check_icon: bool = false
	var raw_tokens: PackedStringArray = s.split(":")
	var end: int = raw_tokens.size()
	while end > 0 and raw_tokens[end - 1] == "":
		end -= 1
	for i in range(end):
		var token: String = raw_tokens[i]
		if check_icon:
			if icon_codes.has(token):
				buffer += String.chr(int(icon_codes[token]))
				changed = true
				check_icon = false
			elif unicode_strs.has(token):
				buffer += String(unicode_strs[token])
				changed = true
				check_icon = false
			else:
				buffer += ":" + token
		else:
			buffer += token
			check_icon = true
	return {"formatted": buffer if changed else s}

# UI.formatTime(float) (N2641, UI.java:767-775):
#     public static String formatTime(float ticks){
#         int seconds = (int)(ticks / 60);
#         if(seconds < 60) return "0:" + (seconds < 10 ? "0" : "") + seconds;
#         ...
#         return hours + ":" + ... + ":" + ...;
#     }
# Pure arithmetic on ticks. Java (int) truncates toward zero,
# as does GD int(); Java int division/modulo and GDScript int
# division/modulo agree (truncate toward zero, % takes the
# dividend sign). Negative ticks are NOT clamped. After
# formatIcons (736) in Java order.
static func source_ui_format_time_state(ticks: float) -> Dictionary:
	var seconds: int = int(ticks / 60.0)
	if seconds < 60:
		return {"formatted": "0:" + ("0" if seconds < 10 else "") + str(seconds)}
	var minutes: int = seconds / 60
	var mod_sec: int = seconds % 60
	if minutes < 60:
		return {"formatted": str(minutes) + ":" + ("0" if mod_sec < 10 else "") + str(mod_sec)}
	var hours: int = minutes / 60
	var mod_minute: int = minutes % 60
	return {"formatted": str(hours) + ":" + ("0" if mod_minute < 10 else "") + str(mod_minute) + ":" + ("0" if mod_sec < 10 else "") + str(mod_sec)}

# UI.formatAmount(long) (N2641, UI.java:781-796):
#     public static String formatAmount(long number){
#         if(number == Long.MAX_VALUE) return "∞";
#         if(number == Long.MIN_VALUE) return "-∞";
#         ...
#     }
# Strings.fixed (arc) is precomputed per magnitude and travels
# as fixed_text; the bundle suffixes billions/millions/thousands
# (UI.java:181-183) travel as precomputed strings. GD int is
# 64-bit, so Long.MAX_VALUE / Long.MIN_VALUE are exact; the MIN
# literal is written as -9223372036854775807 - 1. Note the 10_000
# branch uses the SIGNED number / 1000 (UI.java:793), not mag.
# After formatTime (767) in Java order.
static func source_ui_format_amount_state(number: int, fixed_text: String, billions_text: String, millions_text: String, thousands_text: String) -> Dictionary:
	if number == 9223372036854775807:
		return {"formatted": "∞"}
	if number == -9223372036854775807 - 1:
		return {"formatted": "-∞"}
	var mag: int = absi(number)
	var sign: String = "-" if number < 0 else ""
	if mag >= 1000000000:
		return {"formatted": sign + fixed_text + "[gray]" + billions_text + "[]"}
	if mag >= 1000000:
		return {"formatted": sign + fixed_text + "[gray]" + millions_text + "[]"}
	if mag >= 10000:
		return {"formatted": str(number / 1000) + "[gray]" + thousands_text + "[]"}
	if mag >= 1000:
		return {"formatted": sign + fixed_text + "[gray]" + thousands_text + "[]"}
	return {"formatted": str(number)}

# UI.roundAmount(int) (N2641, UI.java:801-816):
#     public static int roundAmount(int number){
#         if(number >= 1_000_000_000){
#             return Mathf.round(number, 100_000_000);
#         } ...
#     }
# Arc Mathf.round(int, int) is (value / step) * step -- TRUNCATING
# integer division, not nearest rounding (Mathf.java:504-506).
# GD int division truncates toward zero the same way. All
# rounding branches take number >= 10, so inputs are never
# negative here. After formatAmount (781) in Java order.
static func source_ui_round_amount_state(number: int) -> Dictionary:
	if number >= 1000000000:
		return {"rounded": (number / 100000000) * 100000000}
	if number >= 1000000:
		return {"rounded": (number / 100000) * 100000}
	if number >= 10000:
		return {"rounded": (number / 1000) * 1000}
	if number >= 1000:
		return {"rounded": (number / 100) * 100}
	if number >= 100:
		return {"rounded": (number / 100) * 100}
	if number >= 10:
		return {"rounded": (number / 10) * 10}
	return {"rounded": number}
