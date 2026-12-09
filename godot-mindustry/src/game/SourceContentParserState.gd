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
