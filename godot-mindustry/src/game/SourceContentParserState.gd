extends RefCounted
class_name SourceContentParserState


# ContentParser family (N2649, batch C8-34
# SLOT-C3 -- Tier C). One factory of
# mindustry.mod.ContentParser (ContentParser.java):
# parser (923).
# All inputs are precomputed frame values -- no live
# game object is read.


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
