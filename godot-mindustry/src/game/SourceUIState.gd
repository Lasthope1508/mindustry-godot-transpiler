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


# UI.showTextInput 8-arg (N2912, UI.java:305-351):
# presentation descriptor. Mobile resolves the
# description before the title, both only for a
# leading at-sign, missing keys reading as the
# arc placeholder; the native input fields copy
# def, numbers, textLength and allowEmpty
# verbatim, callbacks only exploding when the
# platform invokes them. Non-mobile builds a
# dialog whose title and content labels resolve
# a leading at-sign or dollar through the
# bundle with the raw text as fallback, a null
# title throwing in the dialog constructor and
# a null def only at the cursor call after the
# dialog is shown and focused. Cancel and ok
# run their callback before hiding, enter
# re-reads the field and does nothing when
# empty without allowEmpty, and back posts the
# hide before running closed. Between
# loadAnd(String, Runnable) (292) and
# hasAnnouncement (616) in Java order.
static func source_ui_show_text_input_state(mobile: bool, title_text: Variant, text: Variant, text_length: int, def: Variant, numbers: bool, allow_empty: bool, confirmed: Variant, closed: Variant, bundle_texts: Dictionary, event: String, field_text: Variant, callback_throws: bool) -> Dictionary:
	var ops: Array = []
	var bundle_lookups: Array = []
	var result := {"ops": ops, "leg": "mobile" if mobile else "non_mobile", "thrown_error": null, "thrown_stage": null, "description": null, "title": null, "title_display": null, "cont_text_display": null, "text_input": null, "dialog": null, "filter": null, "field_initial_text": null, "ok_disabled": null, "confirmed_called": false, "confirmed_arg": null, "closed_called": false, "hidden": false, "hide_posted": false, "shown": false, "keyboard_focus": false, "cursor_position": null, "bundle_lookups": bundle_lookups}
	var current_text: String = "" if field_text == null else field_text
	if mobile:
		if text == null:
			result["thrown_error"] = "NullPointerException"
			result["thrown_stage"] = "description"
			return result
		var description: String = text
		if description.begins_with("@"):
			var desc_key := description.substr(1)
			bundle_lookups.append(desc_key)
			ops.append(["bundle_get", desc_key])
			description = bundle_texts.get(desc_key, "???" + desc_key + "???")
		result["description"] = description
		if title_text == null:
			result["thrown_error"] = "NullPointerException"
			result["thrown_stage"] = "title"
			return result
		var title: String = title_text
		if title.begins_with("@"):
			var title_key := title.substr(1)
			bundle_lookups.append(title_key)
			ops.append(["bundle_get", title_key])
			title = bundle_texts.get(title_key, "???" + title_key + "???")
		result["title"] = title
		result["title_display"] = title
		var text_input := {"title": title, "text": def, "numeric": numbers, "max_length": text_length, "accepted": confirmed, "canceled": closed, "allow_empty": allow_empty, "message": description, "multiline": false}
		result["text_input"] = text_input
		ops.append(["get_text_input", text_input])
		if event == "accepted":
			ops.append(["confirmed_get", confirmed, current_text])
			result["confirmed_called"] = true
			result["confirmed_arg"] = current_text
			if confirmed == null:
				result["thrown_error"] = "NullPointerException"
				result["thrown_stage"] = "accepted_callback"
			elif callback_throws:
				result["thrown_error"] = "callback_throw"
				result["thrown_stage"] = "accepted_callback"
		elif event == "canceled":
			ops.append(["closed_run", closed])
			result["closed_called"] = true
			if closed == null:
				result["thrown_error"] = "NullPointerException"
				result["thrown_stage"] = "canceled_callback"
			elif callback_throws:
				result["thrown_error"] = "callback_throw"
				result["thrown_stage"] = "canceled_callback"
		return result
	if title_text == null:
		result["thrown_error"] = "IllegalArgumentException"
		result["thrown_stage"] = "dialog_create"
		return result
	var label_display = func(s: Variant) -> String:
		if s == null:
			return ""
		var raw: String = s
		if raw.length() > 0 and (raw.begins_with("@") or raw.begins_with("$")):
			var key := raw.substr(1)
			bundle_lookups.append(key)
			return bundle_texts.get(key, raw)
		return raw
	var title_display: String = label_display.call(title_text)
	var cont_display: String = label_display.call(text)
	result["title"] = title_text
	result["title_display"] = title_display
	result["cont_text_display"] = cont_display
	var filter_kind := "digits_only" if numbers else "always_true"
	result["filter"] = filter_kind
	var initial_text: String = "" if def == null else def
	result["field_initial_text"] = initial_text
	ops.append(["dialog_create", title_text, title_display])
	ops.append(["cont_add_text", text, cont_display, 30, 6.0])
	ops.append(["field_create", initial_text, 330.0, 50.0])
	ops.append(["field_set_max_length", text_length])
	ops.append(["field_set_filter", filter_kind])
	ops.append(["buttons_defaults", 120, 54, 4])
	var cancel_display: String = label_display.call("@cancel")
	var ok_display: String = label_display.call("@ok")
	ops.append(["button", "@cancel", cancel_display])
	ops.append(["button", "@ok", ok_display])
	ops.append(["disabled_predicate"])
	var predicate_text: String = initial_text if event == "none" else current_text
	result["ok_disabled"] = (not allow_empty) and predicate_text == ""
	ops.append(["key_down_enter"])
	ops.append(["close_on_back", closed])
	ops.append(["show"])
	result["shown"] = true
	ops.append(["set_keyboard_focus"])
	result["keyboard_focus"] = true
	result["dialog"] = {"title": title_text, "title_display": title_display, "cont_margin": 30, "cont_text": text, "cont_text_display": cont_display, "pad_right": 6.0, "filter": filter_kind, "field_text": initial_text, "field_width": 330.0, "field_height": 50.0, "max_length": text_length, "buttons_size": [120, 54], "buttons_pad": 4, "cancel_text": "@cancel", "cancel_display": cancel_display, "ok_text": "@ok", "ok_display": ok_display, "shown": true}
	if def == null:
		result["thrown_error"] = "NullPointerException"
		result["thrown_stage"] = "cursor_position"
		return result
	var def_str: String = def
	var cursor := 0
	for i in def_str.length():
		cursor += 2 if def_str.unicode_at(i) > 0xFFFF else 1
	result["cursor_position"] = cursor
	ops.append(["set_cursor_position", cursor])
	if event == "cancel":
		ops.append(["closed_run", closed])
		result["closed_called"] = true
		if closed == null:
			result["thrown_error"] = "NullPointerException"
			result["thrown_stage"] = "cancel_callback"
		elif callback_throws:
			result["thrown_error"] = "callback_throw"
			result["thrown_stage"] = "cancel_callback"
		else:
			ops.append(["hide"])
			result["hidden"] = true
	elif event == "ok":
		if result["ok_disabled"] == false:
			ops.append(["confirmed_get", confirmed, current_text])
			result["confirmed_called"] = true
			result["confirmed_arg"] = current_text
			if confirmed == null:
				result["thrown_error"] = "NullPointerException"
				result["thrown_stage"] = "ok_callback"
			elif callback_throws:
				result["thrown_error"] = "callback_throw"
				result["thrown_stage"] = "ok_callback"
			else:
				ops.append(["hide"])
				result["hidden"] = true
	elif event == "enter":
		if allow_empty or current_text != "":
			ops.append(["confirmed_get", confirmed, current_text])
			result["confirmed_called"] = true
			result["confirmed_arg"] = current_text
			if confirmed == null:
				result["thrown_error"] = "NullPointerException"
				result["thrown_stage"] = "enter_callback"
			elif callback_throws:
				result["thrown_error"] = "callback_throw"
				result["thrown_stage"] = "enter_callback"
			else:
				ops.append(["hide"])
				result["hidden"] = true
	elif event == "back":
		ops.append(["post_hide"])
		result["hide_posted"] = true
		ops.append(["closed_run", closed])
		result["closed_called"] = true
		if closed == null:
			result["thrown_error"] = "NullPointerException"
			result["thrown_stage"] = "back_callback"
		elif callback_throws:
			result["thrown_error"] = "callback_throw"
			result["thrown_stage"] = "back_callback"
	return result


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
