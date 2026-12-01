# SaveFileReader.mapFallback(String) (N2561, SaveFileReader.java:83-85):
#     public static String mapFallback(String name){
#         return fallback.get(name, name);
#     }
# A single pure static lookup: the legacy name in,
# the renamed name out -- or the name itself when
# it is absent from the table (the default IS the
# name, `get(name, name)`). The fallback table is
# the static constant at SaveFileReader.java:11
# (`public static final ObjectMap<String, String>
# fallback = ObjectMap.of(...)`, the legacy
# unit-factory / mech-pad renames), passed in as
# a precomputed Dictionary input, not hard-coded.
# TRAP (default is the name): a name absent from
# the table keeps its own name, never null, and
# there is no second fallback -- the GD function
# keeps the plain `fallback.get(name, name)`
# verbatim. TRAP (wrong table): this table is NOT
# SaveVersion.modContentNameMap (SaveFileReader.
# java:70, the block renames getByName uses in
# N2554) -- the two tables overlap on a few block
# names ("water" -> "shallow-water") but are
# different constants. TRAP (static, no IO): the
# method is static and throws no IOException,
# unlike every other SaveFileReader/SaveVersion
# method, which is stream IO -- this is the only
# pure slot of the io cluster, and the cluster
# closes after it. TRAP (null name): Java
# `fallback.get(null, null)` returns null per
# ObjectMap semantics -- the proof does NOT drive
# a null through the GD function; the limit is
# recorded in the N2561 deferred_exprs. This
# slice is CLEAN -- no SaveFileReader method was
# ported before it, and its body is 0-hit in the
# ledger.
static func source_save_file_reader_map_fallback_state(name: String, fallback: Dictionary) -> Dictionary:
	return {"name": fallback.get(name, name)}
