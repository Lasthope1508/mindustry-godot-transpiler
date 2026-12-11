extends RefCounted
class_name SourceContentParserState


# ContentParser family (N2649, batch C8-34
# SLOT-C3 -- Tier C). One factory of
# mindustry.mod.ContentParser (ContentParser.java):
# parser (923).
# All inputs are precomputed frame values -- no live
# game object is read.


# ContentParser.getString(JsonValue, String) (N2708,
# ContentParser.java:904-910):
#     private String getString(JsonValue value, String key){
#         if(value.has(key)){
#             return value.getString(key);
#         }else{
#             throw new IllegalArgumentException(...);
#         }
#     }
# Frame: arc JsonValue dict frame -- child key maps
# to its string value (null child stays null, error
# null); a missing key returns the exact Java
# IllegalArgumentException message as a throw
# descriptor. Not the F2 JsonIO-string frame.
static func source_content_parser_get_string_state(value: Dictionary, key: String) -> Dictionary:
	if value.has(key):
		return {"value": value.get(key), "error": null}
	return {"value": null, "error": "You are missing a \"" + key + "\". It must be added before the file can be parsed."}

# ContentParser.getType(JsonValue) (N2708,
# ContentParser.java:912-914):
#     private String getType(JsonValue value){
#         return getString(value, "type");
#     }
# Frame: pure delegate to the sibling get_string
# function with the literal key.
static func source_content_parser_get_type_state(value: Dictionary) -> Dictionary:
	return source_content_parser_get_string_state(value, "type")

# ContentParser.parser(ContentType, Func) (ContentParser.java:923-935):
#     private <T extends Content> TypeParser<T> parser(ContentType type, Func<String, T> constructor){
#         return (mod, name, value) -> {
#             T item;
#             if(allowPatching && locate(type, name) != null){
#                 item = (T)locate(type, name);
#                 readBundle(type, name, value);
#             }else{
#                 readBundle(type, name, value);
#                 item = constructor.get(mod + "-" + name);
#             }
#             currentContent = item;
#             read(() -> readFields(item, value));
#             return item;
#         };
#     }
# Frame (main-thread decision, factory frame): GD ports the
# factory act of CREATING a parser -- the returned dict
# binds the ContentType name and the constructor name.
# The lambda body (locate/readBundle/construct/readFields)
# is an anonymous method with no own jm; it belongs to
# the ContentParser C pool for later batches and is NOT
# ported here. The constructor arrives as its precomputed
# name (e.g. "Item"); GD never calls it.
static func source_content_parser_parser_state(type_name: String, constructor_name: String) -> Dictionary:
	return {"parser": {"content_type": type_name, "constructor": constructor_name}}

# ContentParser.markError(Content, LoadedMod, Fi,
# Throwable) (N2708, ContentParser.java:1062-1072):
#     public void markError(Content content, LoadedMod mod, Fi file, Throwable error){
#         Log.err("Error loading content: " + file, error);
#         content.minfo.mod = mod;
#         content.minfo.sourceFile = file;
#         content.minfo.error = makeError(error, file);
#         content.minfo.baseError = error;
#         if(mod != null){
#             mod.erroredContent.add(content);
#         }
#     }
# Frame: Log descriptor, never invoked; file is a
# {name, path} Fi descriptor (path is the Fi
# toString in the log message, name feeds
# makeError); error text from the sibling
# make_error function; errored_content appends the
# content token only when mod is non-null, else
# null. Inputs are never mutated.
static func source_content_parser_mark_error_state(content: Dictionary, mod: Variant, file: Dictionary, error: Dictionary) -> Dictionary:
	var minfo: Dictionary = {"mod": mod, "source_file": file, "error": source_content_parser_make_error_state(error, file.get("name", "")).get("error_text"), "base_error": error}
	var errored_content: Variant = null
	if mod != null:
		errored_content = mod.get("errored_content", []).duplicate()
		errored_content.append(content.get("token"))
	return {"marked": true, "dispatch": "err", "log_message": "Error loading content: " + file.get("path", ""), "minfo": minfo, "errored_content": errored_content}

# ContentParser.markError(Content, Throwable)
# (N2708, ContentParser.java:1074-1078):
#     public void markError(Content content, Throwable error){
#         if(content.minfo != null && !content.hasErrored()){
#             markError(content, content.minfo.mod, content.minfo.sourceFile, error);
#         }
#     }
# Frame: hasErrored() is minfo.error != null
# (Content.java:54-56); guard first, then delegate
# to the sibling 4-arg mark_error function.
# Otherwise a no-op descriptor with marked false.
static func source_content_parser_mark_error_content_state(content: Dictionary, error: Dictionary) -> Dictionary:
	var minfo: Variant = content.get("minfo")
	if minfo != null and minfo.get("error") == null:
		return source_content_parser_mark_error_state(content, minfo.get("mod"), minfo.get("source_file"), error)
	return {"marked": false, "dispatch": null, "log_message": null, "minfo": minfo, "errored_content": null}

# ContentParser.makeError(Throwable, Fi) (N2708,
# ContentParser.java:1080-1098):
#     private String makeError(Throwable t, Fi file){
#         StringBuilder builder = new StringBuilder();
#         builder.append("[lightgray]").append("File: ").append(file.name()).append("[]\n\n");
#         if(t.getMessage() != null && t instanceof JsonParseException){
#             builder.append("[accent][[JsonParse][] ").append(":\n").append(t.getMessage());
#         }else if(t instanceof NullPointerException){
#             builder.append(Strings.neatError(t));
#         }else{
#             Seq<Throwable> causes = Strings.getCauses(t);
#             for(Throwable e : causes){ ... }
#         }
#         return builder.toString();
#     }
# Frame: error descriptor carries message,
# is_json_parse, is_npe, the precomputed causes
# list of [simple_name, message] pairs
# (Strings.getCauses) and the precomputed
# neat_error (Strings.neatError); file_name is
# the precomputed Fi.name(). GD strips every
# Exception from simple names and every
# mindustry./arc. prefix from cause messages.
static func source_content_parser_make_error_state(error: Dictionary, file_name: String) -> Dictionary:
	var text: String = "[lightgray]File: " + file_name + "[]\n\n"
	if error.get("message") != null and error.get("is_json_parse", false):
		text += "[accent][[JsonParse][] :\n" + error.get("message")
	elif error.get("is_npe", false):
		text += error.get("neat_error", "")
	else:
		for cause in error.get("causes", []):
			var cause_message: Variant = cause[1]
			text += "[accent][[" + cause[0].replace("Exception", "") + "][] " + (cause_message.replace("mindustry.", "").replace("arc.", "") if cause_message != null else "") + "\n"
	return {"error_text": text}

# ContentParser.warn(String, Object...) (N2698,
# ContentParser.java:1462-1464):
#     void warn(String string, Object... format){
#         warnContext(currentContent, currentFile, string, format);
#     }
# Frame: current_content/current_file are the
# precomputed field tokens (null when unset);
# GD mirrors the delegation into the
# warn_context function. Nothing is logged.
# After parser (923) in Java order.
static func source_content_parser_warn_state(current_content: Variant, current_file: Variant, string: String, format: Array) -> Dictionary:
	return source_content_parser_warn_context_state(current_content, current_file, string, format)

# ContentParser.warnContext(Content, Fi,
# String, Object...) (N2698,
# ContentParser.java:1466-1468):
#     void warnContext(@Nullable Content currentContent, @Nullable Fi currentFile, String string, Object... format){
#         Log.warn(string, format);
#     }
# Frame: the Java body ignores the context
# parameters and only calls Log.warn; GD
# returns that argument descriptor verbatim,
# context tokens accepted but unused, exactly
# like Java. Nothing is logged.
static func source_content_parser_warn_context_state(current_content: Variant, current_file: Variant, string: String, format: Array) -> Dictionary:
	return {"dispatch": "warn", "string": string, "format": format}
