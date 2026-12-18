extends RefCounted
class_name SourceDataPatcherState


# DataAssetCache / DataPatcher family (N2631, batch C8-31
# SLOT-A13 -- Tier A). Three accessors of mindustry.mod:
# DataAssetCache.has (DataAssetCache.java:38),
# DataPatcher.isPatched (DataPatcher.java:79) and
# DataPatcher.getAddedContent (DataPatcher.java:298).
# All inputs are precomputed frame values -- no live
# cache/patcher object is read. Function order follows
# the Java order within the family.
# (N2659, batch C8-36 SLOT-B8 -- Tier B, adds
# DataPatcher.copyArray (815) between checkField
# and FieldData.toString, in Java order.)


# DataAssetCache.has() (DataAssetCache.java:38-39):
#     public boolean has(String hash){
#         return get(hash) != null;
#     }
# Frame: get(String) is a map lookup (hashToFile.get,
# DataAssetCache.java:42-44); the frame hands the
# null-ness precomputed as `present`.
static func source_data_asset_cache_has_state(present: bool) -> Dictionary:
	return {"has": present}


# DataPatcher.createParser() (N2709, DataPatcher.java:62-76):
#     static ContentParser createParser(){
#         ContentParser cont = new ContentParser(){
#             @Override
#             void warnContext(@Nullable Content currentContent, @Nullable Fi currentFile, String string, Object... format){
#                 if(currentDataPatcher!= null){
#                     currentDataPatcher.warnContext(currentContent, currentFile, string, format);
#                 }
#             }
#         };
#         cont.allowClassResolution = false;
#         cont.allowAssetLoading = false;
#         cont.allowPatching = false;
#         return cont;
#     }
# Frame: factory descriptor (the ContentParser.parser
# N2649 precedent) -- GD does not instantiate the
# anonymous subclass; it returns the three allow-flags
# forced false plus the warnContext-forwarding token
# naming the static currentDataPatcher the override
# forwards to. createParser (62) sits before isPatched
# (79) in Java order.
static func source_data_patcher_create_parser_state() -> Dictionary:
	return {"parser": {"allow_class_resolution": false, "allow_asset_loading": false, "allow_patching": false, "warn_context_forwarding": "current_data_patcher"}}


# DataPatcher.isPatched() (DataPatcher.java:79-80):
#     public boolean isPatched(Object object){
#         return usedpatches.contains(object);
#     }
# Frame: usedpatches.contains(object) arrives
# precomputed as `patched`; GD only echoes it.
static func source_data_patcher_is_patched_state(patched: bool) -> Dictionary:
	return {"is_patched": patched}



# DataPatcher.apply(Seq, Seq) (N2789,
# DataPatcher.java:84-86): void delegate to the
# three-arg apply with reloadContentWorld=true; the
# heavy body is not slotted here. Between isPatched
# (79) and unapply (265) in Java order.
static func source_data_patcher_apply_state(patches: Array, content: Array) -> Dictionary:
	return {"ops": [["apply", patches, content, true]], "reload_content_world": true}

# DataPatcher.apply(Seq, Seq, boolean) (N2823,
# DataPatcher.java:89-262): descriptor frame --
# patches/content/mod contents arrive as
# descriptors, assign/parse/init/postInit/loadIcon
# are callee-results. GD runs exact Java order:
# unapply first when applied (a throw there
# propagates, applied stays true), empty-empty
# early return (afterCallbacks do NOT run),
# requiredPlanets removed whenever planet set and
# key present but only skips headless, patch catch
# resets name and logs, unsupported content warns
# and skips before needsArrayFix, parse throw
# removes a changed last-added and markErrors it
# else logs, finishParsing/fixContentArrays only
# inside the content block, icon warning only
# client-side, afterCallbacks last (throw stops
# the rest). After the two-arg delegate (84),
# before unapply (265), Java order.
static func source_data_patcher_apply_assets_state(applied: bool, unapply_throws: bool, patches: Array, content: Array, reload_content_world: bool, planet_name: Variant, headless: bool, mod_contents: Array, errored_contents: Array, after_callbacks: Array) -> Dictionary:
	var ops: Array = []
	var patches_after: Array = []
	for patch in patches:
		patches_after.append({"patch": patch.get("patch"), "warnings": [], "error": false, "name": patch.get("initial_name", ""), "json_set": false, "required_planets_removed": false})
	var content_after: Array = []
	for asset in content:
		content_after.append({"path": asset.get("path"), "errored": false, "warnings": [], "content": null, "content_set": false})
	var out: Dictionary = {"ops": ops, "applied_after": applied, "early_return": false, "needs_array_fix": false, "patches_after": patches_after, "content_after": content_after, "added_vars": [], "removed": [], "error": null, "fix_content_arrays_called": false, "finish_parsing_called": false, "currently_applying_patch": null, "currently_applying_content": null, "after_callbacks_run": []}
	if applied:
		ops.append(["unapply"])
		if unapply_throws:
			out["error"] = "unapply_throws"
			return out
		out["applied_after"] = false
	if patches.is_empty() and content.is_empty():
		out["early_return"] = true
		return out
	ops.append(["set_current_data_patcher"])
	out["applied_after"] = true
	ops.append(["content_copy"])
	ops.append(["attribute_clone"])
	ops.append(["reset_attribute_resetter"])
	for i in patches.size():
		var desc: Dictionary = patches[i]
		var after: Dictionary = patches_after[i]
		ops.append(["clear_patch_warnings", desc.get("patch")])
		ops.append(["set_patch_error", desc.get("patch"), false])
		ops.append(["from_json", desc.get("patch")])
		if desc.get("value_kind") != "object":
			var message: String = "Patch must be a JSON object." if desc.get("value_kind") == "not_object" else str(desc.get("throw_message"))
			after["error"] = true
			after["name"] = ""
			after["warnings"] = [message]
			ops.append(["log_err", "Failed to apply patch: " + str(desc.get("patch"))])
			continue
		if planet_name != null and desc.get("has_required_planets"):
			ops.append(["remove_required_planets", desc.get("patch")])
			after["required_planets_removed"] = true
			if headless:
				var planets: Array = desc.get("required_values", []) if desc.get("required_is_array") else [desc.get("required_value")]
				if not planets.has(planet_name):
					ops.append(["skip_patch_planet", desc.get("patch")])
					continue
		after["json_set"] = true
		ops.append(["set_patch_json", desc.get("patch")])
		out["currently_applying_patch"] = desc.get("patch")
		ops.append(["visit_stack_clear"])
		after["name"] = desc.get("name_value", "")
		ops.append(["remove_patch_name", desc.get("patch")])
		for child in desc.get("children", []):
			ops.append(["assign", child])
		out["currently_applying_patch"] = null
	if not content.is_empty():
		ops.append(["content_sort"])
		ops.append(["clear_dp_mod_errored"])
		for i in content.size():
			var desc: Dictionary = content[i]
			var after: Dictionary = content_after[i]
			out["currently_applying_content"] = desc.get("path")
			if not desc.get("loadable"):
				var message: String = "Content " + str(desc.get("path")) + " is of type '" + str(desc.get("type")) + "', which is not supported. Skipping."
				after["warnings"] = [message]
				ops.append(["warn", message])
				continue
			ops.append(["get_last_added"])
			ops.append(["new_file", desc.get("path")])
			if desc.get("type") == "item" or desc.get("type") == "liquid":
				out["needs_array_fix"] = true
			ops.append(["parser_parse", desc.get("name")])
			if desc.get("parse_throws"):
				after["warnings"] = [desc.get("final_message")]
				after["errored"] = true
				var last_added: Variant = desc.get("last_added_after")
				if desc.get("current_last_added") != last_added and last_added != null:
					ops.append(["remove_content", last_added])
					out["removed"].append(last_added)
					ops.append(["mark_error", last_added, desc.get("path")])
				else:
					ops.append(["log_err", "Error loading content: " + str(desc.get("path"))])
			else:
				after["content"] = desc.get("parse_content")
				after["content_set"] = true
				ops.append(["set_minfo_asset", desc.get("name")])
		out["currently_applying_content"] = null
		ops.append(["finish_parsing"])
		out["finish_parsing_called"] = true
		ops.append(["added_content_clear"])
		ops.append(["select_mod_contents"])
		for errored in errored_contents:
			if errored.get("error") != null and errored.get("asset_present"):
				ops.append(["add_errored_warning", errored.get("token"), errored.get("error")])
			ops.append(["remove_content", errored.get("token")])
			out["removed"].append(errored.get("token"))
		for cont in mod_contents:
			ops.append(["init", cont.get("token")])
			if cont.get("init_throws"):
				ops.append(["remove_content", cont.get("token")])
				out["removed"].append(cont.get("token"))
				if cont.get("asset_present"):
					ops.append(["set_asset_errored", cont.get("token")])
				ops.append(["mark_error", cont.get("token"), cont.get("source_file")])
		for cont in mod_contents:
			ops.append(["post_init", cont.get("token")])
			if cont.get("post_init_throws"):
				ops.append(["remove_content", cont.get("token")])
				out["removed"].append(cont.get("token"))
				if cont.get("asset_present"):
					ops.append(["set_asset_errored", cont.get("token")])
				ops.append(["mark_error", cont.get("token"), cont.get("source_file")])
		for cont in mod_contents:
			if not cont.get("has_errored") and cont.get("is_unlockable") and not cont.get("logic_var_present"):
				ops.append(["logic_var_put", "@" + str(cont.get("name"))])
				out["added_vars"].append(cont.get("logic_var_token"))
		if not headless:
			for cont in mod_contents:
				ops.append(["load_icon", cont.get("token")])
				ops.append(["load", cont.get("token")])
				if cont.get("load_throws"):
					if cont.get("asset_present"):
						ops.append(["set_asset_errored", cont.get("token")])
					ops.append(["mark_error", cont.get("token"), cont.get("source_file")])
				elif cont.get("asset_present") and cont.get("is_unlockable") and not cont.get("ui_icon_found") and cont.get("content_type") != "planet" and cont.get("content_type") != "weather":
					var cont_name: String = str(cont.get("name"))
					var message: String = "[" + cont_name.substr(str(cont.get("mod_name")).length() + 1) + "] Could not find an icon. Ensure that you have an image named '" + cont_name + "' loaded. Remember that imported images always have the 'dp-' prefix automatically applied."
					ops.append(["add_icon_warning", cont.get("token"), message])
		if reload_content_world:
			ops.append(["fix_content_arrays"])
			out["fix_content_arrays_called"] = true
	for callback in after_callbacks:
		ops.append(["after_callback", callback.get("token")])
		out["after_callbacks_run"].append(callback.get("token"))
		if callback.get("throws"):
			out["error"] = "after_callback_throws"
			return out
	return out

# DataPatcher.unapply() (N2768, DataPatcher.java:265-267):
#     public void unapply(){
#         unapply(true);
#     }
# Frame: delegate descriptor -- single unapply op
# with reloadContentWorld=true; the heavy
# unapply(boolean) body is not slotted here.
# Between isPatched (79) and getAddedContent (298).
static func source_data_patcher_unapply_state() -> Dictionary:
	return {"ops": [["unapply", true]]}

# DataPatcher.unapply(boolean) (N2809,
# DataPatcher.java:269-296): descriptor frame --
# resetters/afterCallbacks arrive as {token, throws,
# error} descriptors, addedVars as tokens. GD runs
# the exact Java order: early return when not
# applied (nothing cleared), callContentRemove,
# content restore, applied=false, resetters in
# REVERSE order each caught + logged, clears,
# logicVars removal, afterCallbacks (a throw there
# propagates: later clears and fixContentArrays
# never run), then fixContentArrays only when
# reloadContentWorld. After unapply() delegate
# (265), before getAddedContent (298), Java order.
static func source_data_patcher_unapply_reload_state(applied: bool, reload_content_world: bool, resetters: Array, added_vars: Array, after_callbacks: Array) -> Dictionary:
	if not applied:
		return {"ops": [], "applied": false, "resetters": resetters.duplicate(), "added_vars": added_vars.duplicate(), "after_callbacks": after_callbacks.duplicate(), "error": null}
	var ops: Array = [["call_content_remove"], ["set_content", "content_loader"], ["set_applied", false]]
	var reversed_resetters: Array = resetters.duplicate()
	reversed_resetters.reverse()
	for reset in reversed_resetters:
		ops.append(["reset", reset.get("token")])
		if reset.get("throws", false):
			ops.append(["log_err", "Failed to un-apply patch!", reset.get("error")])
	ops.append(["clear_resetters"])
	for lvar in added_vars:
		ops.append(["remove_logic_var", lvar])
	for i in after_callbacks.size():
		var callback: Dictionary = after_callbacks[i]
		ops.append(["after_callback", callback.get("token")])
		if callback.get("throws", false):
			return {"ops": ops, "applied": false, "resetters": [], "added_vars": [], "after_callbacks": after_callbacks.duplicate(), "error": {"error": callback.get("error")}}
	ops.append(["clear_after_callbacks"])
	ops.append(["clear_usedpatches"])
	ops.append(["clear_added_content"])
	if reload_content_world:
		ops.append(["fix_content_arrays"])
	return {"ops": ops, "applied": false, "resetters": [], "added_vars": [], "after_callbacks": [], "error": null}


# DataPatcher.getAddedContent() (DataPatcher.java:298-299):
#     public Seq<Content> getAddedContent(){
#         return addedContent;
#     }
# Frame: passthrough Array (the getBy/list
# precedent) -- the frame hands the live Seq as
# an Array and GD returns the same Array.
static func source_data_patcher_get_added_content_state(added_content: Array) -> Dictionary:
	return {"added_content": added_content}


# DataPatcher.callContentRemove() (N2789,
# DataPatcher.java:302-311): rows of the content
# map arrive as {token, is_modded, mod_is_dp_mod,
# removed} descriptors; GD visits row-major, sets
# removed on modded dpMod values and emits
# removeContent ops. Input is not mutated. After
# getAddedContent (298), Java order.
static func source_data_patcher_call_content_remove_state(content_map: Array) -> Dictionary:
	var next_map: Array = []
	var ops: Array = []
	var visited: Array = []
	for row in content_map:
		var next_row: Array = []
		for value in row:
			var copied: Dictionary = value.duplicate()
			visited.append(copied.get("token"))
			if copied.get("is_modded", false) and copied.get("mod_is_dp_mod", false):
				copied["removed"] = true
				ops.append(["remove_content", copied.get("token")])
			next_row.append(copied)
		next_map.append(next_row)
	return {"content_map": next_map, "ops": ops, "visited": visited}

# DataPatcher.fixContentArrays() (N2789,
# DataPatcher.java:313-338): static; sizes and the
# headless/ui/editor flags arrive precomputed.
# Synthetic blocks get capacity ops; the editor
# branch walks width*height tiles and the liquids
# capacity receives items, exactly as Java.
# needsArrayFix clears only at the end.
static func source_data_patcher_fix_content_arrays_state(needs_array_fix: bool, items: int, liquids: int, blocks: Array, headless: bool, ui_present: bool, editor_present: bool, editor_shown: bool, world_width: int, world_height: int, tiles: Array) -> Dictionary:
	if not needs_array_fix:
		return {"ops": [], "needs_array_fix": false, "editor_evaluated": false, "throws": null}
	var ops: Array = []
	for block in blocks:
		if block.get("synthetic", false):
			ops.append(["check_content_array_capacity", block.get("token"), items, liquids])
	if not headless and ui_present and editor_present and editor_shown:
		var wh: int = world_width * world_height
		for i in wh:
			if i >= tiles.size():
				return {"ops": ops, "needs_array_fix": true, "editor_evaluated": true, "throws": "IndexOutOfBoundsException"}
			var build = tiles[i].get("build")
			if build != null and build.get("has_items", false):
				ops.append(["check_array_capacity", build.get("token"), "items", items])
			if build != null and build.get("has_liquids", false):
				ops.append(["check_array_capacity", build.get("token"), "liquids", items])
	return {"ops": ops, "needs_array_fix": false, "editor_evaluated": true, "throws": null}

# DataPatcher.visit(Object) (N2709, DataPatcher.java:340-345):
#     void visit(Object object){
#         visitStack.add(object);
#         if(object instanceof Content c && usedpatches.add(c)){
#             after(c::afterPatch);
#         }
#     }
# Frame: state {visit_stack, usedpatches, resetters,
# after_callbacks} of identity tokens; the object
# arrives as {token, is_content} (instanceof Content
# precomputed). visitStack.add is unconditional; the
# usedpatches identity-set add gates the afterPatch
# registration, which goes through the sibling after
# model below as an {after_patch: token} descriptor --
# the method reference is never invoked. Input state
# is not mutated. visit (340) sits after
# getAddedContent (298) and before resolve (684).
static func source_data_patcher_visit_state(state: Dictionary, object: Dictionary) -> Dictionary:
	var next: Dictionary = _data_patcher_copy_state(state)
	next["visit_stack"].append(object.get("token"))
	var registered: bool = false
	if object.get("is_content", false) and not next["usedpatches"].has(object.get("token")):
		next["usedpatches"].append(object.get("token"))
		next = source_data_patcher_after_state(next, {"after_patch": object.get("token")}).get("state")
		registered = true
	return {"state": next, "registered_after_patch": registered}



# DataPatcher.created(Object) (N2789,
# DataPatcher.java:347-377): the object arrives as
# {token, kind, name} with kind weapon/content/
# draw_part/draw_block/other; the visit stack as
# descriptors. GD emits init/postInit ops, then --
# unless headless -- finds the last stack entry
# that is not the object and is Content or Weapon,
# and emits the load branch op. After visit (340),
# before resolve (684), Java order.
static func source_data_patcher_created_state(object: Dictionary, headless: bool, visit_stack: Array) -> Dictionary:
	var ops: Array = []
	var kind: String = object.get("kind", "other")
	if kind == "weapon":
		ops.append(["init", object.get("token")])
	elif kind == "content":
		ops.append(["init", object.get("token")])
		ops.append(["post_init", object.get("token")])
	if headless:
		return {"ops": ops, "parent": null, "parent_search_evaluated": false}
	var parent = null
	for i in range(visit_stack.size() - 1, -1, -1):
		var entry: Dictionary = visit_stack[i]
		if entry.get("token") != object.get("token") and (entry.get("kind") == "content" or entry.get("kind") == "weapon"):
			parent = entry
			break
	if kind == "draw_part" and parent != null and parent.get("is_mappable_content", false):
		ops.append(["load", object.get("token"), parent.get("name")])
	elif kind == "draw_part" and parent != null and parent.get("kind") == "weapon":
		ops.append(["load", object.get("token"), parent.get("name")])
	elif kind == "draw_block" and parent != null and parent.get("is_block", false):
		ops.append(["load", object.get("token"), parent.get("token")])
	elif kind == "weapon":
		ops.append(["load", object.get("token")])
	elif kind == "content":
		ops.append(["load", object.get("token")])
	return {"ops": ops, "parent": null if parent == null else parent.get("token"), "parent_search_evaluated": true}

# DataPatcher.assign(Object,String,Object,FieldData,
# Object,String) (N2853, DataPatcher.java:379-631):
# descriptor frame (JsonValue/file). object arrives
# as kind/name, value as {kind, text, children,
# number}, metadata as {type_name, type_is_array,
# component_type, element_type, key_type} or null,
# nested resolve results as nested_steps. Callee
# legs (resolve/visit/assignValue/modifiedField/
# reset/convertKeyType/checkField/readBlockConsumers)
# are emitted as ops in Java evaluation order, never
# executed against live content. After created
# (347), before assignValue (633), Java order.
static func source_data_patcher_assign_state(object_kind: String, object_name: String, field: Variant, value: Dictionary, metadata: Variant, parent_object: Variant, parent_field: Variant, visit_stack_size: int, nested_steps: Array, length: int, other_length: int, converted_key: Variant, attribute_key: Variant, attribute_prev: float, actual_type_simple_name: String, actual_is_anonymous: bool, superclass_simple_name: String, fields: Dictionary, check_field_result: bool, headless: bool, implicit_nullable_contains: bool, consumes: Dictionary, resolve_controller_result: Variant, unit_type_result: Variant) -> Dictionary:
	var ops: Array = []
	var warnings: Array = []
	var result: Dictionary = {"ops": ops, "warnings": warnings, "returned_early": false, "branch": "", "final_field": field, "parent_object": parent_object, "parent_field": parent_field, "visit_truncate_to": null, "multi_add": null, "meta_used": null, "throws": false, "error_kind": null}
	if field == null or field == "":
		result["returned_early"] = true
		result["branch"] = "empty_field"
		return result
	result["visit_truncate_to"] = visit_stack_size
	var cur_kind: String = object_kind
	var cur_name: String = object_name
	var cur_metadata: Variant = metadata
	var cur_field: String = field
	if cur_field.contains("."):
		var path: Array = cur_field.split(".")
		while not path.is_empty() and path[path.size() - 1] == "":
			path.remove_at(path.size() - 1)
		if path.is_empty():
			result["throws"] = true
			result["error_kind"] = "array_index_out_of_bounds"
			result["branch"] = "nested_path"
			return result
		for i in range(path.size() - 1):
			result["parent_object"] = cur_name
			result["parent_field"] = path[i]
			ops.append(["resolve", cur_name, path[i], cur_metadata])
			var step: Dictionary = nested_steps[i] if i < nested_steps.size() else {}
			if step.get("resolve_null", false):
				var msg: String = "Failed to resolve " + cur_name + "." + path[i]
				ops.append(["warn", msg])
				warnings.append(msg)
				result["returned_early"] = true
				result["branch"] = "nested_unresolved"
				result["final_field"] = cur_field
				return result
			cur_kind = step.get("object_kind", "other")
			cur_name = step.get("object_name", cur_name)
			cur_metadata = step.get("metadata", null)
			if i < path.size() - 2:
				ops.append(["visit", cur_name])
		cur_field = path[path.size() - 1]
	result["final_field"] = cur_field
	ops.append(["visit", cur_name])
	var value_kind: String = value.get("kind", "raw")
	var is_json: bool = value_kind.begins_with("json")
	if cur_kind == "root":
		result["branch"] = "root"
		if value_kind == "json_object":
			for child in value.get("children", []):
				ops.append(["assign_recursive", "root", cur_field + "." + child, child])
		else:
			var msg: String = "Content '" + cur_field + "' cannot be assigned."
			ops.append(["warn", msg])
			warnings.append(msg)
	elif cur_kind == "seq" or cur_kind == "array":
		if cur_field == "+":
			result["branch"] = cur_kind + "_add"
			if cur_metadata == null:
				result["throws"] = true
				result["error_kind"] = "null_pointer"
				return result
			var meta_type: Variant = cur_metadata.get("component_type") if cur_metadata.get("type_is_array", false) else cur_metadata.get("element_type")
			var multi_add: bool = value_kind == "json_array"
			result["multi_add"] = multi_add
			var meta_used: Variant = cur_metadata if multi_add else {"type_name": meta_type, "type_is_array": false, "component_type": null, "element_type": null, "key_type": null}
			result["meta_used"] = meta_used
			if cur_kind == "seq":
				ops.append(["modified_field", result["parent_object"], result["parent_field"], "seq_copy"])
				ops.append(["assign_value", cur_name, cur_field, meta_used, "getter_null", ["seq_add_all" if multi_add else "seq_add"], value_kind, false])
			else:
				ops.append(["modified_field", result["parent_object"], result["parent_field"], "array_copy"])
				var lambda_ops: Array = []
				if multi_add:
					lambda_ops = [["new_array", cur_metadata.get("component_type"), length + other_length], ["arraycopy", "val", 0, "copy", length, other_length], ["arraycopy", cur_name, 0, "copy", 0, length]]
				else:
					lambda_ops = [["new_array", cur_metadata.get("component_type"), length + 1], ["array_set", "copy", length, "val"], ["arraycopy", cur_name, 0, "copy", 0, length]]
				lambda_ops.append(["assign_recursive", result["parent_object"], result["parent_field"], "copy"])
				ops.append(["assign_value", result["parent_object"], result["parent_field"], meta_used, "getter_null", ["array_append", lambda_ops], value_kind, false])
		else:
			result["branch"] = cur_kind + "_index"
			if cur_metadata != null:
				var meta_type: Variant = cur_metadata.get("component_type") if cur_metadata.get("type_is_array", false) else cur_metadata.get("element_type")
				if meta_type != null:
					cur_metadata = {"type_name": meta_type, "type_is_array": false, "component_type": null, "element_type": null, "key_type": null}
			result["meta_used"] = cur_metadata
			var parsed: Dictionary = _data_patcher_parse_int(cur_field)
			var index: int = parsed.get("value", -2147483648) if parsed.get("ok", false) else -2147483648
			if index == -2147483648:
				var msg: String = "Invalid number for array access: '" + cur_field + "'"
				ops.append(["warn", msg])
				warnings.append(msg)
				result["returned_early"] = true
				return result
			if index < 0 or index >= length:
				var msg: String = "Number outside of array bounds: '" + cur_field + "' (length is " + str(length) + ")"
				ops.append(["warn", msg])
				warnings.append(msg)
				result["returned_early"] = true
				return result
			if cur_kind == "seq":
				ops.append(["modified_field", result["parent_object"], result["parent_field"], "seq_copy"])
				ops.append(["assign_value", cur_name, cur_field, cur_metadata, ["seq_get", index], ["seq_set", index], value_kind, true])
			else:
				ops.append(["modified_field", result["parent_object"], result["parent_field"], "array_copy"])
				ops.append(["assign_value", cur_name, cur_field, cur_metadata, ["array_get", index], ["array_set", index], value_kind, true])
	elif cur_kind == "object_set" and cur_field == "+":
		result["branch"] = "object_set_add"
		if cur_metadata == null:
			result["throws"] = true
			result["error_kind"] = "null_pointer"
			return result
		ops.append(["modified_field", result["parent_object"], result["parent_field"], "set_copy"])
		var meta: Dictionary = {"type_name": cur_metadata.get("element_type"), "type_is_array": false, "component_type": null, "element_type": null, "key_type": null}
		var multi_add: bool = value_kind == "json_array"
		result["multi_add"] = multi_add
		var meta_used: Variant = meta if multi_add else cur_metadata
		result["meta_used"] = meta_used
		ops.append(["assign_value", cur_name, cur_field, meta_used, "getter_null", ["set_add_all" if multi_add else "set_add"], value_kind, false])
	elif cur_kind == "object_map" or cur_kind == "object_float_map":
		var float_map: bool = cur_kind == "object_float_map"
		result["branch"] = cur_kind
		if cur_metadata == null:
			var msg: String = ("ObjectFloatMap" if float_map else "ObjectMap") + " cannot be parsed without metadata: " + str(result["parent_object"]) + "." + str(result["parent_field"])
			ops.append(["warn", msg])
			warnings.append(msg)
			result["returned_early"] = true
			return result
		ops.append(["convert_key", cur_field, cur_metadata.get("element_type") if float_map else cur_metadata.get("key_type")])
		if converted_key == null:
			var msg: String = "Null key: '" + cur_field + "'"
			ops.append(["warn", msg])
			warnings.append(msg)
			result["returned_early"] = true
			return result
		ops.append(["reset", ["map_set_copy", cur_name]])
		if value_kind == "json_string" and value.get("text", "") == "-":
			if float_map:
				ops.append(["map_remove", converted_key, 0.0])
			else:
				ops.append(["map_remove", converted_key])
		else:
			var meta_used: Dictionary = {"type_name": "float" if float_map else cur_metadata.get("element_type"), "type_is_array": false, "component_type": null, "element_type": null, "key_type": null}
			result["meta_used"] = meta_used
			if float_map:
				ops.append(["assign_value", cur_name, cur_field, meta_used, ["map_get", converted_key, 0.0], ["map_put_float", converted_key], value_kind, false])
			else:
				ops.append(["assign_value", cur_name, cur_field, meta_used, ["map_get", converted_key], ["map_put", converted_key], value_kind, false])
	elif cur_kind == "attributes" and is_json:
		result["branch"] = "attributes"
		if attribute_key == null:
			var msg: String = "Unknown attribute: '" + cur_field + "'"
			ops.append(["warn", msg])
			warnings.append(msg)
			result["returned_early"] = true
			return result
		if value_kind != "json_number":
			var msg: String = "Attribute value must be a number: '" + str(value.get("text", "")) + "'"
			ops.append(["warn", msg])
			warnings.append(msg)
			result["returned_early"] = true
			return result
		ops.append(["reset", ["attributes_set", attribute_key, attribute_prev]])
		ops.append(["attributes_set", attribute_key, value.get("number", 0.0)])
	else:
		var actual_simple: String = superclass_simple_name if actual_is_anonymous else actual_type_simple_name
		ops.append(["get_fields", actual_simple])
		var fdata: Variant = fields.get(cur_field, null)
		if is_json and cur_kind == "unit_type" and cur_field == "controller":
			result["branch"] = "controller"
			ops.append(["resolve_controller", value.get("text", "")])
			ops.append(["assign_value", cur_name, "controller", fields.get("controller", null), ["reflect_get", "controller"], ["reflect_set", "controller"], ["controller_func", resolve_controller_result], true])
		elif is_json and cur_kind == "unit_type" and cur_field == "aiController":
			result["branch"] = "ai_controller"
			ops.append(["resolve_controller", value.get("text", "")])
			ops.append(["assign_value", cur_name, "aiController", fields.get("aiController", null), ["reflect_get", "aiController"], ["reflect_set", "aiController"], resolve_controller_result, true])
		elif fdata != null:
			result["branch"] = "field"
			ops.append(["check_field", fdata.get("field_repr")])
			if check_field_result:
				result["returned_early"] = true
				result["branch"] = "check_field"
				return result
			ops.append(["assign_value", cur_name, cur_field, fdata, ["reflect_get", cur_field], ["field_set_nullable_guard", fdata.get("field_repr"), fdata.get("nullable", false), headless, implicit_nullable_contains, "Field '" + str(fdata.get("field_repr")) + "' cannot be null."], value_kind, true])
		elif value_kind == "json_object" and cur_kind == "block" and cur_field == "consumes":
			result["branch"] = "consumes"
			var reset_ops: Array = [["reflect_set", "consumeBuilder", consumes.get("prev_builder")], ["reinitialize_consumers"], ["restore_consume_flags", consumes.get("had_items"), consumes.get("had_liquids"), consumes.get("had_power"), consumes.get("accepted_items")]]
			ops.append(["reset", reset_ops])
			ops.append(["set_has_power", false])
			ops.append(["read_block_consumers", cur_name])
			if consumes.get("read_error", null) != null:
				ops.append(["reset_cons_run", reset_ops])
				ops.append(["log_err", consumes.get("read_error")])
				var msg: String = "Failed to read consumers for '" + str(consumes.get("block_name")) + "': " + str(consumes.get("read_error"))
				ops.append(["warn", msg])
				warnings.append(msg)
			else:
				ops.append(["reinitialize_consumers"])
		elif is_json and cur_kind == "unit_type" and cur_field == "type":
			result["branch"] = "unit_type_type"
			ops.append(["unit_type", value.get("text", "")])
			ops.append(["assign_value", cur_name, "constructor", fields.get("constructor", null), ["reflect_get", "constructor"], ["reflect_set", "constructor"], unit_type_result, true])
		else:
			result["branch"] = "unknown_field"
			var msg: String = "Unknown field '" + cur_field + "' for class '" + actual_simple + "'"
			ops.append(["warn", msg])
			warnings.append(msg)
	return result


# DataPatcher.assignValue(...) (N2809,
# DataPatcher.java:633-678): JsonValue descriptor
# frame. metadata arrives as {type, element_type,
# unlockable, is_array, component_type} or null;
# value as {kind: json/direct, is_object, has_type,
# text, children} or {kind: direct, value}. The
# initial getter.get() sits OUTSIDE the try, so a
# getter throw propagates as error, never warned.
# Inside: the readValue leg (prev null / non-object
# / typed / Attributes) warns and returns early for
# new UnlockableContent, registers the created()
# listener, and pops it even when readValue throws
# (caught, warned); the manual leg assigns each
# named child with metadata derived exactly as Java
# (ObjectMap passthrough, Seq element type, array
# component type, child field data, else null) and
# skips null names; the direct leg sets prevValue
# into modifiedField. modifiedField in the read leg
# receives a FRESH getter.get(). A null metadata
# dereferenced by the condition or the unlockable
# check lands in the outer warn. After created
# (347), before resolve (684), Java order.
static func source_data_patcher_assign_value_state(object_name: String, field: String, metadata: Variant, prev_value: Variant, getter_value: Variant, getter_throws: Variant, value: Dictionary, modify: bool, modified_field_throws: Variant, read_value: Variant, read_throws: Variant, child_fields: Dictionary, prev_class_name: String, prev_superclass_name: String, prev_is_anonymous: bool, stack_trace: String) -> Dictionary:
	var ops: Array = []
	var warnings: Array = []
	if getter_throws != null:
		return {"ops": ops, "warnings": warnings, "error": getter_throws, "returned_early": false}
	var value_text: String = String(value.get("text", "")) if value.get("kind") == "json" else ("null" if value.get("value") == null else str(value.get("value")))
	var caught: Callable = func() -> Dictionary:
		warnings.append(_data_patcher_format("Failed to assign @.@ = @: @", [object_name, field, value_text, stack_trace]))
		return {"ops": ops, "warnings": warnings, "error": null, "returned_early": false}
	if value.get("kind") == "json":
		var is_object: bool = value.get("is_object", false)
		var read_leg: bool = false
		if prev_value == null or not is_object:
			read_leg = true
		elif value.get("has_type", false):
			if metadata == null:
				return caught.call()
			read_leg = metadata.get("type") != "MappableContent"
		if not read_leg and metadata != null and metadata.get("type") == "Attributes":
			read_leg = true
		if read_leg:
			if is_object:
				if metadata == null:
					return caught.call()
				if metadata.get("unlockable", false):
					warnings.append(_data_patcher_format("New content must not be instantiated: @", [value_text]))
					return {"ops": ops, "warnings": warnings, "error": null, "returned_early": true}
			if modify:
				ops.append(["modified_field", object_name, field, getter_value])
				if modified_field_throws != null:
					return caught.call()
			ops.append(["listeners_add"])
			if read_throws != null:
				warnings.append(_data_patcher_format("Failed to read value @.@ = @: (type = @ elementType = @)\n@", [object_name, field, value_text, "null" if metadata == null or metadata.get("type") == null else metadata.get("type"), "null" if metadata == null or metadata.get("element_type") == null else metadata.get("element_type"), read_throws]))
			else:
				ops.append(["setter", read_value])
			ops.append(["listeners_pop"])
		else:
			ops.append(["get_fields", prev_superclass_name if prev_is_anonymous else prev_class_name])
			for child in value.get("children", []):
				if child.get("name") == null:
					continue
				var child_meta: Variant = null
				if metadata != null and (metadata.get("type") == "ObjectMap" or metadata.get("type") == "ObjectFloatMap"):
					child_meta = metadata.duplicate()
				elif metadata != null and metadata.get("type") == "Seq":
					child_meta = {"type": metadata.get("element_type"), "element_type": null, "key_type": null}
				elif metadata != null and metadata.get("is_array", false):
					child_meta = {"type": metadata.get("component_type"), "element_type": null, "key_type": null}
				elif child_fields.has(child.get("name")):
					child_meta = child_fields.get(child.get("name")).duplicate()
				ops.append(["assign", prev_value, child.get("name"), child_meta, object_name, field])
				if child.get("throws", false):
					return caught.call()
	else:
		if modify:
			ops.append(["modified_field", object_name, field, prev_value])
			if modified_field_throws != null:
				return caught.call()
		ops.append(["setter", value.get("value")])
	return {"ops": ops, "warnings": warnings, "error": null, "returned_early": false}


# DataPatcher.resolve(Object, String, FieldData) (N2666, DataPatcher.java:684-743):
#     Object[] resolve(Object object, String field, @Nullable FieldData metadata) throws Exception{
#         if(object == null) return null;
#         if(object == root){
#             ContentType ctype = nameToType.get(field);
#             if(ctype == null){
#                 warn("Invalid content type: " + field);
#                 return null;
#             }
#             return new Object[]{Vars.content.getNamesBy(ctype), new FieldData(ObjectMap.class, MappableContent.class, String.class)};
#         }else if(object instanceof Seq<?> || object.getClass().isArray()){
#             int i = Strings.parseInt(field);
#             int length = object instanceof Seq s ? s.size : Array.getLength(object);
#             if(i == Integer.MIN_VALUE){
#                 warn("Invalid number for array access: '@'", field);
#                 return null;
#             }else if(i < 0 || i >= length){
#                 warn("Number outside of array bounds: '" + field + "' (length is " + length + ")");
#                 return null;
#             }
#             Object prev = object instanceof Seq s ? s.get(i) : Array.get(object, i);
#             reset(() -> {
#                 if(object instanceof Seq seq){
#                     seq.set(i, prev);
#                 }else{
#                     Array.set(object, i, prev);
#                 }
#             });
#             return new Object[]{prev, metadata != null ? new FieldData(object instanceof Seq<?> ? metadata.elementType : metadata.type.getComponentType(), null, null) : null};
#         }else if(object instanceof ObjectMap map){
#             Object key = convertKeyType(field, metadata.keyType);
#             if(key == null){
#                 warn("Null key: '@'", field);
#                 return null;
#             }
#             Object mapValue = map.get(key);
#             if(mapValue == null){
#                 warn("No key found: '@'", field);
#                 return null;
#             }
#             return new Object[]{mapValue, null};
#         }else{
#             Class<?> actualType = object.getClass();
#             if(actualType.isAnonymousClass()) actualType = actualType.getSuperclass();
#             var fields = parser.getJson().getFields(actualType);
#             var fdata = fields.get(field);
#             if(fdata != null){
#                 if(checkField(fdata.field)) return null;
#                 return new Object[]{fdata.field.get(object), new FieldData(fdata)};
#             }else{
#                 warn("Unknown field: '@' for '@'", field, actualType.getName());
#                 return null;
#             }
#         }
#     }
# Frame: the object kind arrives precomputed as `object_kind`
# ("null" / "root" / "seq" / "array" / "map" / "object") and
# every live lookup arrives precomputed with it: the content
# type + names for the root leg, the parsed index (arc
# Strings.parseInt returns Integer.MIN_VALUE when the field
# is not a number) + length + prev value for the Seq/array
# leg, the converted key (convertKeyType is F2, not ported
# here) + map value for the ObjectMap leg, and the field
# data {field_value, type_name, element_type_name,
# key_type_name} + the checkField result for the reflection
# leg. The metadata FieldData arrives folded into
# `seq_field_data` (null exactly when metadata is null) and
# into `converted_key`. GD only runs the branch decisions.
# The warn() lines are NOT dropped: each formats into the
# `warnings` list (Strings.format '@' substitution), and
# the "Field '@' cannot be edited." line is the checkField
# callee's warn as observed through resolve (N2651 models
# only the boolean). The reset() callback registered in the
# Seq/array leg is described as a `reset` descriptor
# {index, prev_value, is_seq} for the frame to apply.
# resolve (DataPatcher.java:684) sits after getAddedContent
# (DataPatcher.java:298) and before checkField (745) in
# Java order.
static func source_data_patcher_resolve_state(field: String, object_kind: String, content_type, content_names: Array, index: int, length: int, prev_value, is_seq: bool, seq_field_data, converted_key, map_value, field_data, field_cannot_edit: bool, actual_type_name: String) -> Dictionary:
	var warnings: Array = []
	if object_kind == "null":
		return {"result": null, "warnings": warnings, "reset": null}
	if object_kind == "root":
		if content_type == null:
			warnings.append("Invalid content type: " + field)
			return {"result": null, "warnings": warnings, "reset": null}
		return {"result": [content_names, {"type_name": "ObjectMap", "element_type_name": "MappableContent", "key_type_name": "String"}], "warnings": warnings, "reset": null}
	if object_kind == "seq" or object_kind == "array":
		if index == -2147483648:
			warnings.append("Invalid number for array access: '" + field + "'")
			return {"result": null, "warnings": warnings, "reset": null}
		if index < 0 or index >= length:
			warnings.append("Number outside of array bounds: '" + field + "' (length is " + str(length) + ")")
			return {"result": null, "warnings": warnings, "reset": null}
		return {"result": [prev_value, seq_field_data], "warnings": warnings, "reset": {"index": index, "prev_value": prev_value, "is_seq": is_seq}}
	if object_kind == "map":
		if converted_key == null:
			warnings.append("Null key: '" + field + "'")
			return {"result": null, "warnings": warnings, "reset": null}
		if map_value == null:
			warnings.append("No key found: '" + field + "'")
			return {"result": null, "warnings": warnings, "reset": null}
		return {"result": [map_value, null], "warnings": warnings, "reset": null}
	if field_data == null:
		warnings.append("Unknown field: '" + field + "' for '" + actual_type_name + "'")
		return {"result": null, "warnings": warnings, "reset": null}
	if field_cannot_edit:
		warnings.append("Field '" + field + "' cannot be edited.")
		return {"result": null, "warnings": warnings, "reset": null}
	return {"result": [field_data.get("field_value"), {"type_name": field_data.get("type_name"), "element_type_name": field_data.get("element_type_name"), "key_type_name": field_data.get("key_type_name")}], "warnings": warnings, "reset": null}

# DataPatcher.checkField(Field) (N2651, DataPatcher.java:745-751):
#     boolean checkField(Field field){
#         if(field.isAnnotationPresent(NoPatch.class) || field.getDeclaringClass().isAnnotationPresent(NoPatch.class)){
#             warn("Field '@' cannot be edited.", field);
#             return true;
#         }
#         return false;
#     }
# Frame: the two @NoPatch annotation-presence checks
# are precomputed bools (no live reflection in GD);
# GD only ORs them. The `warn` call is NOT modeled.
# Eighth of the thirteen N2651 bundled methods
# (DataPatcher.java:745), after getAddedContent
# (DataPatcher.java:298) in Java order.
static func source_data_patcher_check_field_state(field_has_no_patch: bool, declaring_class_has_no_patch: bool) -> Dictionary:
	return {"cannot_edit": field_has_no_patch or declaring_class_has_no_patch}


# DataPatcher.modifiedField(Object, String, Object)
# (N2789, DataPatcher.java:753-783): early return
# unless applied with a non-null target; a meta
# field registers a PatchRecord resetter gated by
# usedpatches; Seq/array targets parse the field
# as an index (bad index throws
# NumberFormatException); otherwise the
# missing-field warn fires. The resetter lambda
# is described, never invoked. After checkField
# (745), before reset (785), Java order.
static func source_data_patcher_modified_field_state(applied: bool, target: Variant, field: String, value: Variant, meta: Variant, usedpatches_has_record: bool, target_is_seq: bool, target_is_array: bool, target_text: String) -> Dictionary:
	if not applied or target == null:
		return {"ops": [], "warnings": [], "reset_registered": false, "throws": null}
	if meta != null:
		if usedpatches_has_record:
			return {"ops": [], "warnings": [], "reset_registered": false, "throws": null}
		var record: Dictionary = {"target": target, "field": meta.get("field_token"), "value": value}
		var resetter: Dictionary = {"kind": "field_set", "target": target, "field": meta.get("field_token"), "value": value, "wrap_throw": true}
		return {"ops": [["usedpatches_add", record], ["resetters_add", resetter]], "warnings": [], "reset_registered": true, "throws": null}
	if target_is_seq or target_is_array:
		var parsed: Dictionary = _data_patcher_parse_int(field)
		if not parsed.get("ok", false):
			return {"ops": [], "warnings": [], "reset_registered": false, "throws": "NumberFormatException"}
		var resetter2: Dictionary = {"kind": "seq_set" if target_is_seq else "array_set", "index": parsed.get("value"), "value": value}
		return {"ops": [["resetters_add", resetter2]], "warnings": [], "reset_registered": true, "throws": null}
	return {"ops": [], "warnings": ["Missing field " + field + " for object " + target_text], "reset_registered": false, "throws": null}

# Java Integer.parseInt for the modifiedField index
# leg: optional sign, digits only, int32 range.
static func _data_patcher_parse_int(text: String) -> Dictionary:
	if text.is_empty():
		return {"ok": false}
	var start: int = 0
	var negative: bool = false
	if text[0] == "-" or text[0] == "+":
		negative = text[0] == "-"
		start = 1
	if start >= text.length():
		return {"ok": false}
	var value: int = 0
	for i in range(start, text.length()):
		var c: String = text[i]
		if c < "0" or c > "9":
			return {"ok": false}
		value = value * 10 + (c.unicode_at(0) - 48)
		if value > 2147483648:
			return {"ok": false}
	if negative:
		value = -value
	elif value > 2147483647:
		return {"ok": false}
	return {"ok": true, "value": value}

# DataPatcher.reset(Runnable) (N2709, DataPatcher.java:785-787):
#     void reset(Runnable run){
#         resetters.add(run);
#     }
# Frame: pure registration -- the Runnable arrives as
# a token/descriptor and is appended to resetters,
# never invoked; duplicates are kept (Seq.add).
# reset (785) sits after checkField (745) and before
# warn (793) in Java order.
static func source_data_patcher_reset_state(state: Dictionary, callback: Variant) -> Dictionary:
	var next: Dictionary = _data_patcher_copy_state(state)
	next["resetters"].append(callback)
	return {"state": next}


# DataPatcher.convertKeyType(String, Class)
# (N2789, DataPatcher.java:789-791): delegate to
# the parser Json fromJson with swapped arg order
# (type, string); the converted key arrives
# precomputed. After reset (785), before warn
# (793), Java order.
static func source_data_patcher_convert_key_type_state(string: String, type_name: String, converted: Variant) -> Dictionary:
	return {"result": converted, "ops": [["from_json", type_name, string]]}

# DataPatcher.warn(String, Object...) (N2709, DataPatcher.java:793-795):
#     void warn(String error, Object... fmt){
#         warnContext(null, null, error, fmt);
#     }
# Frame: pure delegate into the sibling warnContext
# model with null currentContent/currentFile; the
# instance fields arrive folded into `state`.
static func source_data_patcher_warn_state(state: Dictionary, error: String, fmt: Array) -> Dictionary:
	return source_data_patcher_warn_context_state(state, null, null, error, fmt)

# DataPatcher.warnContext(Content, Fi, String, Object...)
# (N2709, DataPatcher.java:797-810):
#     void warnContext(@Nullable Content currentContent, @Nullable Fi currentFile, String error, Object... fmt){
#         String formatted = Strings.format(error, fmt);
#         if(currentlyApplyingPatch != null){
#             currentlyApplyingPatch.warnings.add(formatted);
#         }else if(currentlyApplyingContent != null && (currentlyApplyingContent.content == null || currentlyApplyingContent.content.minfo.asset == null)){
#             currentlyApplyingContent.warnings.add(formatted);
#         }else if(currentContent != null && currentContent.minfo.asset != null){
#             currentContent.minfo.asset.warnings.add(formatted);
#         }
#         Log.warn("[ContentPatcher] " + formatted);
#     }
# Frame: state {currently_applying_patch,
# currently_applying_content} of warning-list
# descriptors (null when the field is null);
# current_content is null or {minfo_asset}; fmt args
# arrive pre-stringified (arc Strings.stringify /
# String.valueOf, null as the text "null") and GD
# runs the Strings.format '@' substitution itself.
# current_file is accepted and unused, exactly as in
# Java. Log.warn is a descriptor (log_message),
# never invoked, and fires on every route. Input
# state is not mutated.
static func source_data_patcher_warn_context_state(state: Dictionary, current_content: Variant, current_file: Variant, error: String, fmt: Array) -> Dictionary:
	var formatted: String = _data_patcher_format(error, fmt)
	var next: Dictionary = {
		"currently_applying_patch": _data_patcher_copy_warnings(state.get("currently_applying_patch")),
		"currently_applying_content": _data_patcher_copy_content_asset(state.get("currently_applying_content")),
	}
	var routed_to: String = "none"
	var next_content: Variant = current_content
	var patch = next.get("currently_applying_patch")
	var applying = next.get("currently_applying_content")
	if patch != null:
		patch["warnings"].append(formatted)
		routed_to = "patch"
	elif applying != null and (applying.get("content") == null or applying.get("content").get("minfo_asset") == null):
		applying["warnings"].append(formatted)
		routed_to = "content_asset"
	elif current_content != null and current_content.get("minfo_asset") != null:
		next_content = current_content.duplicate()
		next_content["minfo_asset"] = _data_patcher_copy_warnings(current_content.get("minfo_asset"))
		next_content["minfo_asset"]["warnings"].append(formatted)
		routed_to = "current_content_asset"
	return {"formatted": formatted, "log_message": "[ContentPatcher] " + formatted, "routed_to": routed_to, "state": next, "current_content": next_content}

# DataPatcher.after(Runnable) (N2709, DataPatcher.java:811-813):
#     void after(Runnable run){
#         afterCallbacks.add(run);
#     }
# Frame: pure registration like reset -- the Runnable
# token/descriptor is appended to after_callbacks,
# never invoked. after (811) sits after warnContext
# (797) and before copyArray (815) in Java order.
static func source_data_patcher_after_state(state: Dictionary, callback: Variant) -> Dictionary:
	var next: Dictionary = _data_patcher_copy_state(state)
	next["after_callbacks"].append(callback)
	return {"state": next}

# Frame helpers for the N2709 registration/warn
# bundle: copy the four registration lists so inputs
# are never mutated, copy warning-list descriptors,
# and run arc Strings.format '@' substitution
# (Strings.java:304-320: sequential, extra '@' stays
# literal, extra args ignored, no args = text as-is).
static func _data_patcher_copy_state(state: Dictionary) -> Dictionary:
	return {
		"visit_stack": state.get("visit_stack", []).duplicate(),
		"usedpatches": state.get("usedpatches", []).duplicate(),
		"resetters": state.get("resetters", []).duplicate(),
		"after_callbacks": state.get("after_callbacks", []).duplicate(),
	}

static func _data_patcher_copy_warnings(holder: Variant) -> Variant:
	if holder == null:
		return null
	var copied: Dictionary = holder.duplicate()
	copied["warnings"] = holder.get("warnings", []).duplicate()
	return copied

static func _data_patcher_copy_content_asset(holder: Variant) -> Variant:
	if holder == null:
		return null
	var copied: Dictionary = _data_patcher_copy_warnings(holder)
	if holder.get("content") != null:
		copied["content"] = holder.get("content").duplicate()
	return copied

static func _data_patcher_format(text: String, fmt: Array) -> String:
	if fmt.is_empty():
		return text
	var out: String = ""
	var argi: int = 0
	for i in text.length():
		var c: String = text[i]
		if c == "@" and argi < fmt.size():
			out += str(fmt[argi])
			argi += 1
		else:
			out += c
	return out


# DataPatcher.copyArray(Object) (DataPatcher.java:815-825):
#     static Object copyArray(Object object){
#         if(object instanceof int[] i) return i.clone();
#         else if(object instanceof long[] i) return i.clone();
#         else if(object instanceof short[] i) return i.clone();
#         else if(object instanceof byte[] i) return i.clone();
#         else if(object instanceof boolean[] i) return i.clone();
#         else if(object instanceof char[] i) return i.clone();
#         else if(object instanceof float[] i) return i.clone();
#         else if(object instanceof double[] i) return i.clone();
#         else return ((Object[])object).clone();
#     }
# Frame: the array kind arrives precomputed (one of "int", "long", "short", "byte", "boolean", "char", "float", "double", "object") and the values as an Array; every Java branch clones, so GD duplicates the array. Java clone() is shallow and so is GD duplicate() -- a fresh top-level array sharing element references.
static func source_data_patcher_copy_array_state(kind: String, values: Array) -> Dictionary:
	return {"array": values.duplicate()}

# DataPatcher.FieldData.toString() (N2644, DataPatcher.java:841-846):
#     public String toString(){
#         return "FieldData{" +
#         "type=" + type +
#         ", elementType=" + elementType +
#         ", keyType=" + keyType +
#         '}';
#     }
# Frame: the three Class fields arrive precomputed as their
# simple names (or null); Java concat prints a null Class as
# "null" but GD str(null) is "<null>" (verified headless
# 2026-12-09), so each field gets an explicit null ternary.
# FieldData lives in DataPatcher.java under mod/,
# not io/ -- the draft B11 note.
static func source_field_data_to_string_state(type_name, element_type_name, key_type_name) -> Dictionary:
	return {"to_string": "FieldData{type=" + ("null" if type_name == null else str(type_name)) + ", elementType=" + ("null" if element_type_name == null else str(element_type_name)) + ", keyType=" + ("null" if key_type_name == null else str(key_type_name)) + "}"}


# DataPatcher.PatchRecord.equals(Object) (N2768,
# DataPatcher.java:862-868): identity first, then
# null-or-class guard, then target.equals &&
# field.equals short-circuit; value never compared.
# Records arrive as {class_name_value, target, field,
# value} descriptors; a null target/field at its
# equals call throws NullPointerException in Java.
# After FieldData.toString (841), Java order.
static func source_data_patcher_patch_record_equals_state(self_record: Dictionary, other: Variant) -> Dictionary:
	var evaluated: Array = ["identity"]
	if is_same(self_record, other):
		return {"equals": true, "guard_evaluated": evaluated, "value_compared": false, "throws": null}
	evaluated.append("null_or_class")
	if other == null or other.get("class_name_value") != self_record.get("class_name_value"):
		return {"equals": false, "guard_evaluated": evaluated, "value_compared": false, "throws": null}
	evaluated.append("target_equals")
	if self_record.get("target") == null:
		return {"equals": null, "guard_evaluated": evaluated, "value_compared": false, "throws": "NullPointerException"}
	if self_record.get("target") != other.get("target"):
		return {"equals": false, "guard_evaluated": evaluated, "value_compared": false, "throws": null}
	evaluated.append("field_equals")
	if self_record.get("field") == null:
		return {"equals": null, "guard_evaluated": evaluated, "value_compared": false, "throws": "NullPointerException"}
	return {"equals": self_record.get("field") == other.get("field"), "guard_evaluated": evaluated, "value_compared": false, "throws": null}


# DataPatcher.PatchRecord.hashCode() (N2768,
# DataPatcher.java:871-875): 31 * target.hashCode()
# + field.hashCode() with Java int32 wrap; the two
# hash values arrive precomputed.
static func source_data_patcher_patch_record_hash_code_state(target_hash: int, field_hash: int) -> Dictionary:
	return {"hash_code": wrapi(31 * target_hash + field_hash, -2147483648, 2147483648)}
