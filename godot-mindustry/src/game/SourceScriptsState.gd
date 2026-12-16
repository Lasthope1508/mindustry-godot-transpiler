extends RefCounted
class_name SourceScriptsState

# Scripts family (N2610, batch C8-26 SLOT-A5 --
# Tier A singles, the last slice of the batch)
# plus Scripts.newFloats/getClass (N2631, batch
# C8-31 SLOT-A13 -- Tier A). Only pure accessors
# are ported here: Scripts.hasErrored(),
# Scripts.newFloats(), Scripts.getClass(). All
# inputs are precomputed frame values -- no live
# Scripts object is read.

# Scripts.hasErrored() (Scripts.java:40-42):
#     public boolean hasErrored(){
#         return errored;
#     }
# The errored field (Scripts.java:21) is set true
# when the global.js script fails to run in the
# constructor (Scripts.java:36-38). The frame
# carries it precomputed and the GD function
# returns it in a one-key envelope.
static func source_scripts_has_errored_state(errored: bool) -> Dictionary:
	return {"has_errored": errored}

# Scripts.runConsole(String) (N2809,
# Scripts.java:44-65): eval callee-result frame.
# The evaluateString outcome arrives as a kind
# descriptor; GD unwraps NativeJavaObject first,
# then applies the exact Java branch chain: null,
# Undefined, each primitive/Object array kind via
# Arrays.toString formatting, NativeArray via its
# toArray(), else toString() with a null result
# mapped to the string "null". Float/double
# elements arrive Java-formatted (Float.toString
# differs from GD str). A Throwable from evaluate
# or toString returns getError(t, false) formatting
# via the sibling. After hasErrored (40), before
# getError (67), Java order.
static func source_scripts_run_console_state(text: String, eval_result: Dictionary, eval_throws: Variant) -> Dictionary:
	var ops: Array = [["evaluate_string", text, "console.js", 1]]
	if eval_throws != null:
		return {"ops": ops, "result": source_scripts_get_error_state(eval_throws.get("class_name"), eval_throws.get("message"), false).get("error")}
	var result: Dictionary = eval_result
	while result.get("kind") == "java_object":
		result = result.get("unwrapped")
	var kind: String = String(result.get("kind", "other"))
	if kind == "null":
		return {"ops": ops, "result": "null"}
	if kind == "undefined":
		return {"ops": ops, "result": "undefined"}
	if kind in ["object_array", "int_array", "float_array", "byte_array", "double_array", "long_array", "char_array", "boolean_array", "native_array"]:
		var parts: Array = []
		for element in result.get("elements", []):
			parts.append("null" if element == null else str(element))
		return {"ops": ops, "result": "[" + ", ".join(parts) + "]"}
	if result.get("to_string_throws") != null:
		var failure: Dictionary = result.get("to_string_throws")
		return {"ops": ops, "result": source_scripts_get_error_state(failure.get("class_name"), failure.get("message"), false).get("error")}
	var out: Variant = result.get("to_string")
	return {"ops": ops, "result": "null" if out == null else String(out)}


# Scripts.getError(Throwable, boolean) (N2651, Scripts.java:67-70):
#     private String getError(Throwable t, boolean log){
#         if(log) Log.err(t);
#         return t.getClass().getSimpleName() + (t.getMessage() == null ? "" : ": " + t.getMessage());
#     }
# Frame: the exception class simple name and message
# are precomputed (no live Throwable in GD); GD only
# formats them. The `Log.err` side effect is NOT
# modeled. Seventh of the thirteen N2651 bundled
# methods (Scripts.java:67), between hasErrored
# (Scripts.java:40) and newFloats (Scripts.java:80)
# in Java order.
static func source_scripts_get_error_state(class_name_value: String, message: Variant, log: bool) -> Dictionary:
	return {"error": class_name_value + ("" if message == null else ": " + str(message))}


# Scripts.log(String, String) (N2698,
# Scripts.java:72-74):
#     public void log(String source, String message){
#         log(LogLevel.info, source, message);
#     }
# Frame: pure descriptor; GD mirrors the
# overload chain into the log_level function
# with the fixed info level. Nothing is
# logged. Between getError (67) and newFloats
# (80) in Java order.
static func source_scripts_log_state(source: String, message: String) -> Dictionary:
	return source_scripts_log_level_state("info", source, message)

# Scripts.log(LogLevel, String, String) (N2698,
# Scripts.java:76-78):
#     public void log(LogLevel level, String source, String message){
#         Log.log(level, "[@]: @", source, message);
#     }
# Frame: level is the LogLevel name token; GD
# returns the Log.log argument descriptor
# verbatim. Nothing is logged.
static func source_scripts_log_level_state(level: String, source: String, message: String) -> Dictionary:
	return {"level": level, "format": "[@]: @", "source": source, "message": message}


# Scripts.newFloats() (Scripts.java:80-81):
#     public float[] newFloats(int capacity){
#         return new float[capacity];
#     }
# Frame: Java `new float[capacity]` is zero-filled;
# GD builds the Array with a runtime zero (1.0 - 1.0)
# so no literal 0.0 sign is baked in -- see the
# float-zero sign trap in the register.
static func source_scripts_new_floats_state(capacity: int) -> Dictionary:
	var floats: Array = []
	var zero: float = 1.0 - 1.0
	for i in range(capacity):
		floats.append(zero)
	return {"floats": floats}


# Scripts.getClass() (Scripts.java:84-85):
#     public Class<?> getClass(Object object){
#         return object == null ? null : object.getClass();
#     }
# Frame: reflection -- the frame hands the effective
# class name precomputed (the GenerateFilter.simpleName
# precedent). `class_name` is a GDScript keyword, so
# the parameter is `class_name_value`.
static func source_scripts_get_class_state(object_present: bool, class_name_value: String) -> Dictionary:
	return {"class": class_name_value if object_present else null}


# Scripts.run(LoadedMod, Fi) (N2768,
# Scripts.java:88-92): currentMod = mod, delegate
# run(file.readString(), mod.name + "/" +
# file.name(), true), currentMod = null. No finally:
# a readString throw leaves currentMod set. Mod/file
# arrive as descriptors; identity preserved. After
# getClass (84), Java order.
static func source_scripts_run_mod_file_state(mod: Dictionary, file: Dictionary, read_throws: bool) -> Dictionary:
	var ops: Array = [["set_current_mod", mod]]
	if read_throws:
		return {"ops": ops, "current_mod_after": mod}
	ops.append(["run_script", file.get("read_string"), mod.get("name") + "/" + file.get("name"), true])
	ops.append(["set_current_mod", null])
	return {"ops": ops, "current_mod_after": null}


# Scripts.run(String, String, boolean) (N2768,
# Scripts.java:94-106): currentMod non-null injects
# modName/scriptName via an initscript.js evaluate
# first; the script evaluate wraps in a strict IIFE
# when wrap; a Throwable is caught, logged at err
# level with getError(t, true), and returns false.
# throw_stage names which evaluate throws.
static func source_scripts_run_script_state(script: String, file: String, wrap: bool, current_mod: Variant, throw_stage: String, error_class: String, error_message: Variant) -> Dictionary:
	var ops: Array = []
	if current_mod != null:
		ops.append(["evaluate_string", "modName = \"" + current_mod.get("name") + "\"\nscriptName = \"" + file + "\"", "initscript.js", 1])
		if throw_stage == "init":
			ops.append(["log", "err", file, error_class + ("" if error_message == null else ": " + str(error_message)), true])
			return {"ops": ops, "result": false}
	var evaluated: String = "(function(){'use strict';\n" + script + "\n})();" if wrap else script
	ops.append(["evaluate_string", evaluated, file, 0])
	if throw_stage == "script":
		ops.append(["log", "err", file, error_class + ("" if error_message == null else ": " + str(error_message)), true])
		return {"ops": ops, "result": false}
	return {"ops": ops, "result": true}


# Scripts.dispose() (Scripts.java:109-111, N2774):
# single Context.exit() delegate descriptor.
static func source_scripts_dispose_state() -> Dictionary:
	return {"ops": [["context_exit"]]}


# Scripts.ScriptModuleProvider.loadSource(String,
# Scriptable, Object) (N2823, Scripts.java:121-124):
# null currentMod returns null without delegating;
# otherwise delegates with the scripts root child.
# After dispose (109), inner-class order.
static func source_scripts_load_source_module_state(current_mod: Variant, module_id: String, validator: Variant, delegate_result: Variant) -> Dictionary:
	if current_mod == null:
		return {"result": null, "ops": [], "delegate_called": false}
	return {"result": delegate_result, "ops": [["load_source_delegate", current_mod.get("name"), module_id, current_mod.get("root_scripts"), validator]], "delegate_called": true}

# Scripts.ScriptModuleProvider.loadSource(LoadedMod,
# String, Fi, Object) (N2823, Scripts.java:126-144):
# descriptor frame -- locateMod and the recursive
# call are callee-results, GD computes the lazy
# directory regex groups itself. A required mod
# sets currentMod but the recursive call and the
# module URI keep the original sourceMod; a folder
# fallback recurses without touching currentMod;
# a missing folder or module returns null, and
# isDirectory is short-circuited when the module
# does not exist. Buffer size is Vars.bufferSize.
static func source_scripts_load_source_mod_state(source_mod_name: String, module_id: String, root_path: String, root_uri: String, validator: Variant, required_mod: Variant, dir_exists: bool, recursive_result: Variant, module_exists: bool, module_is_directory: bool) -> Dictionary:
	var ops: Array = []
	var regex := RegEx.new()
	regex.compile("^(.+?)/(.+)")
	var found := regex.search(module_id)
	var out: Dictionary = {"result": null, "ops": ops, "matched": found != null, "group1": null, "group2": null, "locate_checked": false, "is_directory_checked": false, "current_mod_changed": false, "current_mod_after": null}
	if found != null:
		out["group1"] = found.get_string(1)
		out["group2"] = found.get_string(2)
		out["locate_checked"] = true
		ops.append(["locate_mod", found.get_string(1)])
		if required_mod == null:
			var dir: String = root_path + "/" + found.get_string(1)
			ops.append(["dir_child", dir])
			if not dir_exists:
				return out
			ops.append(["load_source_recursive", source_mod_name, found.get_string(2), dir, validator])
			out["result"] = recursive_result
			return out
		out["current_mod_changed"] = true
		out["current_mod_after"] = required_mod.get("name")
		ops.append(["set_current_mod", required_mod.get("name")])
		ops.append(["load_source_recursive", source_mod_name, found.get_string(2), required_mod.get("root_scripts"), validator])
		out["result"] = recursive_result
		return out
	var module: String = root_path + "/" + module_id + ".js"
	ops.append(["module_child", module])
	if not module_exists:
		return out
	out["is_directory_checked"] = true
	if module_is_directory:
		return out
	var uri: String = source_mod_name + "/" + module_id + ".js"
	ops.append(["new_module_source", uri])
	out["result"] = {"reader_buffer_size": 8192, "uri": uri, "root_uri": root_uri, "validator": validator}
	return out
