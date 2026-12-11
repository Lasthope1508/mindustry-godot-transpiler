extends RefCounted
class_name SourceSaveIOState

# SaveIO family (N2606, batch C8-26 SLOT-A1 --
# the first slice of the io cluster, Tier A).
# The functions follow Java order:
# getSaveWriter() (31) -> getSaveWriter(int)
# (35) -> fileFor (110) -> backupFileFor (114)
# -> getVersion (182). Only the pure accessors
# are ported here: SaveIO.save/write/read and
# the live stream IO stay unported. All inputs
# are precomputed frame values -- no live
# SaveVersion, IntMap or Fi object is read.

# SaveIO.getSaveWriter() (SaveIO.java:31-33):
#     public static SaveVersion getSaveWriter(){
#         return versionArray.peek();
#     }
# versionArray (SaveIO.java:23) is a static
# Seq<SaveVersion> holding Save1..Save13, so
# peek() is the latest version. The frame
# carries it as its version number
# (SaveVersion.version, SaveVersion.java:31).
static func source_save_io_get_save_writer_state(save_version: int) -> Dictionary:
	return {"save_writer": save_version}

# SaveIO.getSaveWriter(int) (SaveIO.java:35-37):
#     public static @Nullable SaveVersion getSaveWriter(int version){
#         return versions.get(version);
#     }
# versions (SaveIO.java:22) is a static
# IntMap<SaveVersion> keyed by version number;
# ObjectMap.get returns null for an absent key,
# so the frame carries a precomputed presence
# bool plus the version number, and the result
# is the version when present, null when absent
# (never 0).
static func source_save_io_get_save_writer_int_state(version_present: bool, save_version: int) -> Dictionary:
	return {"save_writer": save_version if version_present else null}

# SaveIO.fileFor(int) (SaveIO.java:110-112):
#     public static Fi fileFor(int slot){
#         return saveDirectory.child(slot + "." + Vars.saveExtension);
#     }
# Fi.child joins with "/" (the Map path trio
# N2595 precedent) and Vars.saveExtension is
# "msav" (Vars.java:256). The frame carries the
# save directory path, the slot and the
# extension precomputed.
static func source_save_io_file_for_state(save_directory: String, slot: int, save_extension: String) -> Dictionary:
	return {"file": save_directory + "/" + str(slot) + "." + save_extension}

# SaveIO.backupFileFor(Fi) (SaveIO.java:114-116):
#     public static Fi backupFileFor(Fi file){
#         return file.sibling(file.name() + "-backup." + file.extension());
#     }
# Fi.sibling stays in the same parent directory
# as the file. The frame carries the parent
# path, the file name and the extension
# precomputed.
static func source_save_io_backup_file_for_state(parent_path: String, file_name: String, extension: String) -> Dictionary:
	return {"backup_file": parent_path + "/" + file_name + "-backup." + extension}

# SaveIO.getVersion() (SaveIO.java:182-184):
#     public static SaveVersion getVersion(){
#         return versionArray.peek();
#     }
# The body is identical to getSaveWriter()
# above but this is a DIFFERENT method (the
# C8-26 draft finding (3)): NOT a twin of
# getSaveWriter, registered separately, with
# its own GD function and its own return key.
# The frame carries the peeked version as its
# version number (SaveVersion.version,
# SaveVersion.java:31).
static func source_save_io_get_version_state(save_version: int) -> Dictionary:
	return {"version": save_version}

# SaveIO.readHeader(DataInput) (N2698,
# SaveIO.java:186-192):
#     public static void readHeader(DataInput input) throws IOException{
#         byte[] bytes = new byte[header.length];
#         input.readFully(bytes);
#         if(!Arrays.equals(bytes, header)){
#             throw new IOException("Incorrect header! Expecting: " + Arrays.toString(header) + "; Actual: " + Arrays.toString(bytes));
#         }
#     }
# Frame: bytes is the precomputed array
# readFully would fill (Java signed bytes as
# ints); header is {'M', 'S', 'A', 'V'}. GD
# returns the IOException message descriptor
# in exact Arrays.toString format instead of
# throwing. After getVersion (182) in Java
# order.
static func source_save_io_read_header_state(bytes: Array) -> Dictionary:
	var header: Array = [77, 83, 65, 86]
	if bytes == header:
		return {"ok": true, "error": ""}
	var actual := "["
	for i in range(bytes.size()):
		if i > 0:
			actual += ", "
		actual += str(int(bytes[i]))
	actual += "]"
	return {"ok": false, "error": "Incorrect header! Expecting: [77, 83, 65, 86]; Actual: " + actual}

# SaveFileReader.CustomChunk.shouldWrite() (N2628, SaveFileReader.java:214-215):
#     public interface CustomChunk{
#         default boolean shouldWrite(){
#             return true;
#         }
# Interface default: a chunk is written
# unless a CustomChunk overrides it. Zero-param
# constant (the N2583/N2602 trivial-default
# precedent) -- no input, the result is always
# true. After getVersion (182) in Java order.
static func source_save_file_reader_custom_chunk_should_write_state() -> Dictionary:
	return {"should_write": true}

# SaveFileReader.CustomChunk.writeNet() (N2628, SaveFileReader.java:219-220):
#     public interface CustomChunk{
#         default boolean writeNet(){
#             return true;
#         }
# Interface default, same shape as shouldWrite
# above: the chunk is written to connecting
# clients unless overridden. Zero-param
# constant. After shouldWrite (214) in Java
# order.
static func source_save_file_reader_custom_chunk_write_net_state() -> Dictionary:
	return {"write_net": true}

# SaveVersion.addCustomChunk(String, CustomChunk) (N2684, SaveVersion.java):
#     public static void addCustomChunk(String name, CustomChunk chunk){
#         customChunks.put(name, chunk);
# Frame: custom_chunks is the precomputed static OrderedMap as a Dictionary of chunk descriptors; name and chunk are the arguments. GD duplicates the map and puts, so the input map is never mutated; an existing name is overwritten in place (OrderedMap.put).
static func source_save_version_add_custom_chunk_state(custom_chunks: Dictionary, name: String, chunk: Variant) -> Dictionary:
	var updated: Dictionary = custom_chunks.duplicate()
	updated[name] = chunk
	return {"custom_chunks": updated}
