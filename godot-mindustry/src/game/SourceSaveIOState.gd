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

# SaveIO save/stream/valid family (N2734, batch
# C8-51 slice 4/5, research C8-36 SLOT-B1, Tier B).
# Java order after getSaveWriter(int) (35):
# save (39) -> save/options (43) -> getStream
# (54) -> getBackupStream (58) -> isSaveValid
# (62) -> isSaveFileValid (66), before fileFor
# (110). Frame: file descriptor {exists,
# backup_path} plus write-result/throws and
# getMeta-throws flags precomputed; no live Fi,
# stream or SaveVersion object is read, and the
# write/getMeta callee bodies are not quoted.

# SaveIO.save(Fi) (SaveIO.java:39-41):
#     public static void save(Fi file){
#         save(file, new SaveOptions());
#     }
# Delegate to the sibling below with a fresh
# default SaveOptions (embedAssets false,
# extraTags null; SaveOptions.java:7-8).
static func source_save_io_save_state(file_path: String, backup_path: String, exists: bool, write_throws: bool, write_error: String) -> Dictionary:
	var result: Dictionary = source_save_io_save_options_state(file_path, backup_path, exists, {"embed_assets": false, "extra_tags": null}, write_throws, write_error)
	result["options_default"] = true
	return result

# SaveIO.save(Fi, SaveOptions) (SaveIO.java:43-52):
#     public static void save(Fi file, SaveOptions options){
#         boolean exists = file.exists();
#         if(exists) file.moveTo(backupFileFor(file));
#         try{
#             write(file, options);
#         }catch(Throwable e){
#             if(exists) backupFileFor(file).moveTo(file);
#             throw new RuntimeException(e);
#         }
#     }
# Backup-move, write, restore-on-throw in exact
# Java order; ops pins that order. A write throw
# propagates wrapped in RuntimeException, and the
# restore only happens when the file existed.
static func source_save_io_save_options_state(file_path: String, backup_path: String, exists: bool, options: Dictionary, write_throws: bool, write_error: String) -> Dictionary:
	var ops: Array = []
	if exists:
		ops.append("move_to_backup")
	ops.append("write")
	var restored := exists and write_throws
	if restored:
		ops.append("restore_backup")
	return {"file": file_path, "backup_file": backup_path, "moved_to_backup": exists, "ops": ops, "restored": restored, "throws": write_throws, "error": "RuntimeException: " + write_error if write_throws else "", "options": options}

# SaveIO.getStream(Fi) (SaveIO.java:54-56):
#     public static DataInputStream getStream(Fi file){
#         return new DataInputStream(new InflaterInputStream(file.read(bufferSize)));
#     }
# Stream descriptor kind; bufferSize is
# Vars.bufferSize (Vars.java:73), 8192.
static func source_save_io_get_stream_state(file_path: String) -> Dictionary:
	return {"file": file_path, "stream_kind": "DataInputStream", "inflater": true, "buffer_size": 8192}

# SaveIO.getBackupStream(Fi) (SaveIO.java:58-60):
#     public static DataInputStream getBackupStream(Fi file){
#         return new DataInputStream(new InflaterInputStream(backupFileFor(file).read(bufferSize)));
#     }
# Same descriptor kind over the backup sibling.
static func source_save_io_get_backup_stream_state(file_path: String, backup_path: String) -> Dictionary:
	return {"file": file_path, "backup_file": backup_path, "stream_kind": "DataInputStream", "inflater": true, "buffer_size": 8192}

# SaveIO.isSaveValid(Fi) (SaveIO.java:62-64):
#     public static boolean isSaveValid(Fi file){
#         return isSaveFileValid(file) || isSaveFileValid(backupFileFor(file));
#     }
# Short-circuit OR over the sibling below: the
# backup is only consulted when the file itself
# is invalid, so backup_valid stays null then.
static func source_save_io_is_save_valid_state(file_path: String, backup_path: String, file_meta_throws: bool, backup_meta_throws: bool) -> Dictionary:
	var file_valid: bool = source_save_io_is_save_file_valid_state(file_path, file_meta_throws)["valid"]
	if file_valid:
		return {"file": file_path, "backup_file": backup_path, "valid": true, "checked_backup": false, "file_valid": true, "backup_valid": null}
	var backup_valid: bool = source_save_io_is_save_file_valid_state(backup_path, backup_meta_throws)["valid"]
	return {"file": file_path, "backup_file": backup_path, "valid": backup_valid, "checked_backup": true, "file_valid": false, "backup_valid": backup_valid}

# SaveIO.isSaveFileValid(Fi) (SaveIO.java:66-73):
#     private static boolean isSaveFileValid(Fi file){
#         try(DataInputStream stream = new DataInputStream(new InflaterInputStream(file.read(bufferSize)))){
#             getMeta(stream);
#             return true;
#         }catch(Throwable e){
#             return false;
#         }
#     }
# Private helper; any throwable from getMeta (or
# opening the stream) means invalid. The frame
# carries that as one precomputed throws flag.
static func source_save_io_is_save_file_valid_state(file_path: String, meta_throws: bool) -> Dictionary:
	return {"file": file_path, "valid": not meta_throws, "inflater": true, "buffer_size": 8192}

# SaveIO meta/write/load family (N2735, batch
# C8-51 slice 5/5, research C8-36 SLOT-B2,
# Tier B). Java order: isSaveValid(stream)
# (75) -> getMeta(Fi) (84) -> getMeta(stream)
# (93) before fileFor (110); write/options
# (118) -> write (122) -> load(String) (139)
# after backupFileFor (114), before getVersion
# (182). Frame: meta descriptor + throws flag
# per branch precomputed; no live Fi, stream or
# SaveVersion object is read, and the
# readHeader/ver.getMeta/write/load callee
# bodies are not quoted.

# SaveIO.isSaveValid(DataInputStream)
# (SaveIO.java:75-82):
#     public static boolean isSaveValid(DataInputStream stream){
#         try{
#             getMeta(stream);
#             return true;
#         }catch(Throwable e){
#             return false;
#         }
# Same shape as the Fi variant above but over
# an already-open stream: any throwable from
# getMeta means invalid.
static func source_save_io_is_save_valid_stream_state(meta_throws: bool) -> Dictionary:
	return {"valid": not meta_throws, "caught_throwable": meta_throws, "meta_checked": true}

# SaveIO.getMeta(Fi) (SaveIO.java:84-91):
#     public static SaveMeta getMeta(Fi file){
#         try{
#             return getMeta(getStream(file));
#         }catch(Throwable e){
#             Log.err(e);
#             return getMeta(getBackupStream(file));
#         }
#     }
# File branch first; on throw the error is
# logged and the backup branch runs, whose own
# throw propagates to the caller.
static func source_save_io_get_meta_state(file_path: String, backup_path: String, file_meta: Variant, file_throws: bool, file_error: String, backup_meta: Variant, backup_throws: bool, backup_error: String) -> Dictionary:
	if not file_throws:
		return {"file": file_path, "backup_file": backup_path, "meta": file_meta, "source": "file", "logged_error": "", "throws": false, "error": ""}
	if backup_throws:
		return {"file": file_path, "backup_file": backup_path, "meta": null, "source": "backup", "logged_error": file_error, "throws": true, "error": backup_error}
	return {"file": file_path, "backup_file": backup_path, "meta": backup_meta, "source": "backup", "logged_error": file_error, "throws": false, "error": ""}

# SaveIO.getMeta(DataInputStream)
# (SaveIO.java:93-108):
#     public static SaveMeta getMeta(DataInputStream stream){
#             readHeader(stream);
#             int version = stream.readInt();
#             SaveVersion ver = versions.get(version);
#             if(ver == null) throw new IOException(...);
#             SaveMeta meta = ver.getMeta(stream);
#             stream.close();
#             return meta;
#         }catch(IOException e){
#             throw new RuntimeException(e);
# Header/version precomputed (readHeader is
# already ported); the unknown-version message
# is built here exactly as Java. The stream is
# closed only after ver.getMeta succeeds, and
# every IOException is wrapped in
# RuntimeException.
static func source_save_io_get_meta_stream_state(header_error: String, version: int, version_known: bool, meta: Variant, meta_throws: bool, meta_error: String) -> Dictionary:
	if header_error != "":
		return {"meta": null, "version": version, "throws": true, "error": "RuntimeException: " + header_error, "stream_closed": false}
	if not version_known:
		return {"meta": null, "version": version, "throws": true, "error": "RuntimeException: Unknown save version: " + str(version) + ". Are you trying to load a save from a newer version?", "stream_closed": false}
	if meta_throws:
		return {"meta": null, "version": version, "throws": true, "error": "RuntimeException: " + meta_error, "stream_closed": false}
	return {"meta": meta, "version": version, "throws": false, "error": "", "stream_closed": true}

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

# SaveIO.write(Fi, SaveOptions)
# (SaveIO.java:118-120):
#     public static void write(Fi file, SaveOptions options){
#         write(new FastDeflaterOutputStream(file.write(false, bufferSize)), options);
#     }
# Delegate descriptor to write(OutputStream,
# SaveOptions): append false, bufferSize is
# Vars.bufferSize (Vars.java:73), 8192. The
# callee body is not quoted.
static func source_save_io_write_options_state(file_path: String, options: Dictionary, write_throws: bool, write_error: String) -> Dictionary:
	return {"file": file_path, "options": options, "stream_kind": "FastDeflaterOutputStream", "append": false, "buffer_size": 8192, "delegate": "write_stream_options", "throws": write_throws, "error": write_error if write_throws else ""}

# SaveIO.write(Fi) (SaveIO.java:122-124):
#     public static void write(Fi file){
#         write(file, new SaveOptions());
#     }
# Delegate to the sibling above with a fresh
# default SaveOptions (embedAssets false,
# extraTags null; SaveOptions.java:7-8).
static func source_save_io_write_state(file_path: String, write_throws: bool, write_error: String) -> Dictionary:
	var result: Dictionary = source_save_io_write_options_state(file_path, {"embed_assets": false, "extra_tags": null}, write_throws, write_error)
	result["options_default"] = true
	return result

# SaveIO.write(OutputStream, SaveOptions)
# (SaveIO.java:126-137, N2781): fire save-write
# event first, get_version, write header bytes,
# write_int version, ver_write options; any throw
# wrapped in RuntimeException with cause kept;
# try-with-resources closes the stream also on
# throw. Stream-descriptor frame confirmed
# 2026-12-15.
static func source_save_io_write_stream_state(options: Dictionary, version: int, throws_at: String, error: String) -> Dictionary:
	var steps: Array = [["fire", ["fire_save_write_event"]], ["get_version", ["get_version", version]], ["write_header", ["write_header", [77, 83, 65, 86]]], ["write_int", ["write_int", version]], ["ver_write", ["ver_write", options]]]
	var ops: Array = []
	for entry in steps:
		ops.append(entry[1])
		if throws_at == entry[0]:
			ops.append(["close_stream"])
			return {"ops": ops, "version": version, "error": error, "cause": error, "wrapped": "RuntimeException", "thrown": true, "completed": false, "stream_closed": true}
	ops.append(["close_stream"])
	return {"ops": ops, "version": version, "error": "", "cause": "", "wrapped": "", "thrown": false, "completed": true, "stream_closed": true}

# SaveIO.load(String) (SaveIO.java:139-141):
#     public static void load(String saveName) throws SaveException{
#         load(saveDirectory.child(saveName + ".msav"));
#     }
# Child-path descriptor; the extension is
# hardcoded in Java, not Vars.saveExtension.
# The load(Fi) callee body is not quoted.
static func source_save_io_load_name_state(save_directory: String, save_name: String, load_throws: bool, load_error: String) -> Dictionary:
	return {"file": save_directory + "/" + save_name + ".msav", "save_name": save_name, "delegate": "load_file", "throws": load_throws, "error": load_error if load_throws else ""}

# SaveIO.load(Fi) (SaveIO.java:143-145):
#     public static void load(Fi file) throws SaveException{
#         load(file, world.context);
#     }
# Delegate to load(Fi, WorldContext) with the
# live world context as a descriptor; the
# callee body (backup fallback) is not quoted.
# After load(String) (139) in Java order.
static func source_save_io_load_file_state(file_path: String, load_throws: bool, load_error: String) -> Dictionary:
	return {"file": file_path, "context": "world_context", "delegate": "load_file_context", "ops": [["load", file_path, "world_context"]], "throws": load_throws, "error": load_error if load_throws else ""}

# SaveIO.load(Fi, WorldContext)
# (SaveIO.java:147-160, N2781): load inflater
# descriptor with bufferSize 8192; on
# SaveException log then backup sibling: backup
# exists loads backup (its throw propagates
# unwrapped), else rethrow with e.getCause() as
# the error. Stream-descriptor frame confirmed
# 2026-12-15.
static func source_save_io_load_file_context_state(parent_path: String, file_name: String, extension: String, context: Variant, load_throws: bool, error: String, cause: String, backup_exists: bool, backup_load_throws: bool, backup_error: String) -> Dictionary:
	var file_path: String = parent_path + "/" + file_name + "." + extension
	var backup_file: String = parent_path + "/" + file_name + "-backup." + extension
	var ops: Array = [["load", file_path, 8192, context]]
	if not load_throws:
		return {"ops": ops, "file": file_path, "backup_file": backup_file, "used_backup": false, "error": "", "cause": "", "thrown": false, "completed": true}
	ops.append(["log_err", error])
	if backup_exists:
		ops.append(["load_backup", backup_file, 8192, context])
		if backup_load_throws:
			return {"ops": ops, "file": file_path, "backup_file": backup_file, "used_backup": true, "error": backup_error, "cause": "", "thrown": true, "completed": false}
		return {"ops": ops, "file": file_path, "backup_file": backup_file, "used_backup": true, "error": "", "cause": "", "thrown": false, "completed": true}
	return {"ops": ops, "file": file_path, "backup_file": backup_file, "used_backup": false, "error": cause, "cause": cause, "thrown": true, "completed": false}

# SaveIO.load(InputStream, WorldContext)
# (SaveIO.java:163-180, N2781): logic reset,
# read header, read_int version; unknown version
# throws the verbatim message; ver_read then
# fire save-load event; catch wraps in
# SaveException with cause kept; finally clears
# generating + temporary mapper also on throw;
# try-with-resources closes stream then counter
# last. Stream-descriptor frame confirmed
# 2026-12-15.
static func source_save_io_load_stream_context_state(version: int, version_known: bool, context: Variant, context_is_map: bool, throws_at: String, error: String) -> Dictionary:
	var steps: Array = [["logic_reset", ["logic_reset"]], ["read_header", ["read_header"]], ["read_int", ["read_int", version]]]
	var ops: Array = []
	for entry in steps:
		ops.append(entry[1])
		if throws_at == entry[0]:
			ops.append(["set_generating", false])
			ops.append(["set_temporary_mapper", null])
			ops.append(["close_stream"])
			ops.append(["close_counter"])
			return {"ops": ops, "version": version, "error": error, "cause": error, "wrapped": "SaveException", "thrown": true, "completed": false, "generating": false, "mapper_cleared": true}
	if not version_known:
		var message: String = "Unknown save version: " + str(version) + ". Are you trying to load a save from a newer version?"
		ops.append(["set_generating", false])
		ops.append(["set_temporary_mapper", null])
		ops.append(["close_stream"])
		ops.append(["close_counter"])
		return {"ops": ops, "version": version, "error": message, "cause": message, "wrapped": "SaveException", "thrown": true, "completed": false, "generating": false, "mapper_cleared": true}
	ops.append(["ver_read", version, context])
	if throws_at == "ver_read":
		ops.append(["set_generating", false])
		ops.append(["set_temporary_mapper", null])
		ops.append(["close_stream"])
		ops.append(["close_counter"])
		return {"ops": ops, "version": version, "error": error, "cause": error, "wrapped": "SaveException", "thrown": true, "completed": false, "generating": false, "mapper_cleared": true}
	ops.append(["fire_save_load_event", context_is_map])
	ops.append(["set_generating", false])
	ops.append(["set_temporary_mapper", null])
	ops.append(["close_stream"])
	ops.append(["close_counter"])
	if throws_at == "fire":
		return {"ops": ops, "version": version, "error": error, "cause": error, "wrapped": "SaveException", "thrown": true, "completed": false, "generating": false, "mapper_cleared": true}
	return {"ops": ops, "version": version, "error": "", "cause": "", "wrapped": "", "thrown": false, "completed": true, "generating": false, "mapper_cleared": true}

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

# SaveFileReader.readRegion(String, DataInput,
# CounterInputStream, IORunner) (SaveFileReader
# .java:88-100, N2780): reset_count first,
# read_chunk/cons descriptor, cons throw wrapped
# with cause kept, mismatch actual computed.
static func source_save_file_reader_read_region_state(region_name: String, length: int, counter_count: int, cons_throws: bool, error: String) -> Dictionary:
	var ops: Array = [["reset_count"], ["read_chunk", region_name]]
	var actual: int = counter_count - 4
	if cons_throws:
		return {"ops": ops, "length": length, "actual": actual, "error": "Error reading region \"" + region_name + "\".", "cause": error, "thrown": true}
	if length != actual:
		return {"ops": ops, "length": length, "actual": actual, "error": "Error reading region \"" + region_name + "\": read length mismatch. Expected: " + str(length) + "; Actual: " + str(actual), "cause": "", "thrown": true}
	return {"ops": ops, "length": length, "actual": actual, "error": "", "cause": "", "thrown": false}

# SaveFileReader.writeRegion(String, DataOutput,
# IORunner) (SaveFileReader.java:102-108,
# N2780): write_chunk/cons descriptor, cons
# throw wrapped with cause kept.
static func source_save_file_reader_write_region_state(region_name: String, cons_throws: bool, error: String) -> Dictionary:
	var ops: Array = [["write_chunk", region_name]]
	if cons_throws:
		return {"ops": ops, "error": "Error writing region \"" + region_name + "\".", "cause": error, "thrown": true}
	return {"ops": ops, "error": "", "cause": "", "thrown": false}

# SaveFileReader.writeChunk(DataOutput,
# IORunner) (SaveFileReader.java:111-132,
# N2780): nested selects second buffer/writes,
# reset, runner, write_int + write_bytes,
# finally restores chunk_nested also on throw.
static func source_save_file_reader_write_chunk_state(was_nested: bool, runner_throws: bool, error: String, length: int) -> Dictionary:
	var buffer: String = "byte_output2" if was_nested else "byte_output"
	var writes: String = "writes2" if was_nested else "writes1"
	var ops: Array = [["set_chunk_nested", true], ["reset", buffer], ["runner_accept", writes]]
	if runner_throws:
		ops.append(["set_chunk_nested", was_nested])
		return {"ops": ops, "buffer": buffer, "writes": writes, "length": length, "chunk_nested": was_nested, "error": error, "thrown": true}
	ops.append(["write_int", wrapi(length, -2147483648, 2147483648)])
	ops.append(["write_bytes", buffer, 0, length])
	ops.append(["set_chunk_nested", was_nested])
	return {"ops": ops, "buffer": buffer, "writes": writes, "length": length, "chunk_nested": was_nested, "error": "", "thrown": false}

# SaveFileReader.readChunk(DataInput,
# IORunnerLength) (SaveFileReader.java:135-140,
# N2780): read_int length then runner(length),
# return length.
static func source_save_file_reader_read_chunk_state(length: int, runner_throws: bool, error: String) -> Dictionary:
	var wrapped: int = wrapi(length, -2147483648, 2147483648)
	var ops: Array = [["read_int", wrapped], ["runner_accept", wrapped]]
	return {"ops": ops, "length": wrapped, "error": error if runner_throws else "", "thrown": runner_throws}

# SaveFileReader.readChunkReads(DataInput,
# IORunnerLength) (SaveFileReader.java:143-148,
# N2870): delegate readChunk, lambda sets
# chunkReads.input then runner(length).
static func source_save_file_reader_read_chunk_reads_state(length: int, runner_throws: bool, error: String) -> Dictionary:
	var wrapped: int = wrapi(length, -2147483648, 2147483648)
	var ops: Array = [["read_int", wrapped], ["set_chunk_reads_input"], ["runner_accept", wrapped]]
	return {"ops": ops, "length": wrapped, "error": error if runner_throws else "", "thrown": runner_throws}

# SaveFileReader.skipChunk(DataInput)
# (SaveFileReader.java:151-157, N2780):
# read_chunk empty runner, skip_bytes(length),
# mismatch throws verbatim message.
static func source_save_file_reader_skip_chunk_state(length: int, skipped: int) -> Dictionary:
	var ops: Array = [["read_chunk", length], ["skip_bytes", length]]
	if length != skipped:
		return {"ops": ops, "length": length, "skipped": skipped, "error": "Could not skip bytes. Expected length: " + str(length) + "; Actual length: " + str(skipped), "thrown": true}
	return {"ops": ops, "length": length, "skipped": skipped, "error": "", "thrown": false}

# SaveFileReader.readLegacyShortChunk(DataInput,
# IORunnerLength) (SaveFileReader.java:160-165,
# N2870): read_unsigned_short length, set
# chunkReads.input, runner(length), return length.
static func source_save_file_reader_read_legacy_short_chunk_state(length: int, runner_throws: bool, error: String) -> Dictionary:
	var wrapped: int = wrapi(length, 0, 65536)
	var ops: Array = [["read_unsigned_short", wrapped], ["set_chunk_reads_input"], ["runner_accept", wrapped]]
	return {"ops": ops, "length": wrapped, "error": error if runner_throws else "", "thrown": runner_throws}

# SaveFileReader.skipLegacyShortChunk(DataInput)
# (SaveFileReader.java:168-174, N2870):
# read_legacy_short_chunk empty runner,
# skip_bytes(length), mismatch throws verbatim.
static func source_save_file_reader_skip_legacy_short_chunk_state(length: int, skipped: int) -> Dictionary:
	var ops: Array = [["read_legacy_short_chunk", length], ["skip_bytes", length]]
	if length != skipped:
		return {"ops": ops, "length": length, "skipped": skipped, "error": "Could not skip bytes. Expected length: " + str(length) + "; Actual length: " + str(skipped), "thrown": true}
	return {"ops": ops, "length": length, "skipped": skipped, "error": "", "thrown": false}

# SaveFileReader.writeStringMap(DataOutput,
# ObjectMap) (SaveFileReader.java:176-182,
# N2780): write_short size (short wrap) then
# write_utf key/value visited-order.
static func source_save_file_reader_write_string_map_state(entries: Array) -> Dictionary:
	var ops: Array = [["write_short", wrapi(entries.size(), -32768, 32768)]]
	for entry in entries:
		ops.append(["write_utf", str(entry.get("key", ""))])
		ops.append(["write_utf", str(entry.get("value", ""))])
	return {"ops": ops, "count": entries.size()}

# SaveFileReader.readStringMap(DataInput)
# (SaveFileReader.java:184-191, N2797): read_short
# size, then size read_utf key/value pairs put into
# the map (duplicate key overwrites). Negative size
# runs zero iterations; a stream that ends early
# throws EOF. Stream-descriptor frame confirmed
# 2026-12-16.
static func source_save_file_reader_read_string_map_state(size: int, entries: Array) -> Dictionary:
	var ops: Array = [["read_short", size]]
	var result: Dictionary = {}
	var i: int = 0
	while i < size:
		if i >= entries.size():
			return {"ops": ops, "result": result, "count": i, "error": "EOFException", "thrown": true}
		var entry: Dictionary = entries[i]
		ops.append(["read_utf", str(entry.get("key", ""))])
		ops.append(["read_utf", str(entry.get("value", ""))])
		result[str(entry.get("key", ""))] = str(entry.get("value", ""))
		i += 1
	return {"ops": ops, "result": result, "count": i, "error": "", "thrown": false}

# SaveFileReader.CustomChunk.read(DataInput, int)
# (SaveFileReader.java:209-211, N2797): interface
# default delegates to read(stream); the length
# argument is ignored entirely. A read throw
# propagates. Stream-descriptor frame confirmed
# 2026-12-16.
static func source_save_file_reader_custom_chunk_read_state(length: int, read_throws: bool, error: String) -> Dictionary:
	return {"ops": [["read_stream"]], "length": length, "error": error if read_throws else "", "thrown": read_throws, "completed": not read_throws}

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

# SaveVersion.getMeta(DataInput) (SaveVersion.java:47-60):
#     public SaveMeta getMeta(DataInput stream) throws IOException{
#         stream.readInt(); //length of data, doesn't matter here
#         StringMap map = readStringMap(stream);
#         return new SaveMeta(
#             map.getInt("version"),
#             map.getLong("saved"),
#             map.getLong("playtime"),
#             map.getInt("build"),
#             map.get("mapname"),
#             map.getInt("wave"),
#             JsonIO.read(Rules.class, map.get("rules", "{}")),
#             map
#         );
#     }
# Frame: tags is the readStringMap descriptor
# result; the length int is read and skipped.
# getInt/getLong parse with default 0 on absent
# or invalid values (StringMap/Strings). rules
# is the JsonIO.read(Rules.class, ...) callee
# result (F2 body not quoted); matched_map and
# mods are the SaveMeta constructor callee
# results (maps.all().find by mapname and
# JsonIO.read(String[].class, tags mods)).
# After addCustomChunk (39) in Java order.
static func source_save_version_get_meta_state(_length_value: int, tags: Dictionary, rules: Variant, matched_map: Variant, mods: Array) -> Dictionary:
	var rules_text: String = str(tags.get("rules", "{}"))
	var mods_text: String = str(tags.get("mods", "[]"))
	var meta := {
		"version": int(str(tags["version"])) if tags.has("version") and str(tags["version"]).is_valid_int() else 0,
		"timestamp": int(str(tags["saved"])) if tags.has("saved") and str(tags["saved"]).is_valid_int() else 0,
		"time_played": int(str(tags["playtime"])) if tags.has("playtime") and str(tags["playtime"]).is_valid_int() else 0,
		"build": int(str(tags["build"])) if tags.has("build") and str(tags["build"]).is_valid_int() else 0,
		"mapname": tags.get("mapname"),
		"map": matched_map,
		"wave": int(str(tags["wave"])) if tags.has("wave") and str(tags["wave"]).is_valid_int() else 0,
		"rules": rules,
		"tags": tags,
		"mods": mods,
	}
	return {"ops": [["read_int_length"], ["read_string_map"], ["json_read_rules", rules_text], ["construct_save_meta"]], "meta": meta, "rules_text": rules_text, "mods_text": mods_text}


# SaveVersion.read(DataInputStream,
# CounterInputStream, WorldContext)
# (SaveVersion.java:63-76, N2778): region ops
# descriptor in Java order -- meta(context),
# patches only version >= 12, then try
# content/map(context)/entities/markers only
# version >= 8/custom; finally clears the
# temporary mapper only for the try block, so a
# meta/patches throw does not clear it. Callee
# read family descriptor-result only (stream-
# descriptor frame confirmed 2026-12-15).
static func source_save_version_read_state(version: int, context: Variant, throws_at: String, error: String) -> Dictionary:
	var pre: Array = [["meta", ["read_region", "meta", context]]]
	if version >= 12:
		pre.append(["patches", ["read_region", "patches"]])
	var inner: Array = [["content", ["read_region", "content"]], ["map", ["read_region", "map", context]], ["entities", ["read_region", "entities"]]]
	if version >= 8:
		inner.append(["markers", ["read_region", "markers"]])
	inner.append(["custom", ["read_region", "custom"]])
	var ops: Array = []
	for entry in pre:
		ops.append(entry[1])
		if throws_at == entry[0]:
			return {"ops": ops, "mapper_cleared": false, "error": error, "completed": false}
	for entry in inner:
		ops.append(entry[1])
		if throws_at == entry[0]:
			ops.append(["set_temporary_mapper", null])
			return {"ops": ops, "mapper_cleared": true, "error": error, "completed": false}
	ops.append(["set_temporary_mapper", null])
	return {"ops": ops, "mapper_cleared": true, "error": "", "completed": true}

# SaveVersion.write(DataOutputStream,
# SaveOptions) (SaveVersion.java:78-86, N2778):
# region ops descriptor in Java order
# meta(extraTags)/patches(embedAssets)/content/
# map/entities/markers/custom(false); no
# try/finally, a throw stops later regions.
static func source_save_version_write_state(extra_tags: Variant, embed_assets: bool, throws_at: String, error: String) -> Dictionary:
	var regions: Array = [["meta", ["write_region", "meta", extra_tags]], ["patches", ["write_region", "patches", embed_assets]], ["content", ["write_region", "content"]], ["map", ["write_region", "map"]], ["entities", ["write_region", "entities"]], ["markers", ["write_region", "markers"]], ["custom", ["write_region", "custom", false]]]
	var ops: Array = []
	for entry in regions:
		ops.append(entry[1])
		if throws_at == entry[0]:
			return {"ops": ops, "error": error, "completed": false}
	return {"ops": ops, "error": "", "completed": true}

# SaveVersion.writeCustomChunks(DataOutput,
# boolean) (SaveVersion.java:88-97, N2778):
# selection filter in GD -- should_write &&
# (!net || write_net) over ordered chunk
# descriptors; write_int count, then write_utf
# + write_chunk per selected chunk in order.
static func source_save_version_write_custom_chunks_state(chunks: Array, net: bool) -> Dictionary:
	var selected: Array = []
	for chunk in chunks:
		if bool(chunk.get("should_write", false)) and (not net or bool(chunk.get("write_net", false))):
			selected.append(str(chunk.get("name", "")))
	var ops: Array = [["write_int", selected.size()]]
	for chunk_name in selected:
		ops.append(["write_utf", chunk_name])
		ops.append(["write_chunk", chunk_name])
	return {"ops": ops, "selected": selected, "count": selected.size()}

# SaveVersion.readCustomChunks(DataInput)
# (SaveVersion.java:99-110, N2778): amount read
# first; per entry read_utf name, known chunk
# read_chunk, unknown skip_chunk, in order.
static func source_save_version_read_custom_chunks_state(entries: Array) -> Dictionary:
	var ops: Array = [["read_int", entries.size()]]
	var read_names: Array = []
	var skipped_names: Array = []
	for entry in entries:
		var chunk_name: String = str(entry.get("name", ""))
		ops.append(["read_utf", chunk_name])
		if bool(entry.get("known", false)):
			ops.append(["read_chunk", chunk_name])
			read_names.append(chunk_name)
		else:
			ops.append(["skip_chunk", chunk_name])
			skipped_names.append(chunk_name)
	return {"ops": ops, "read_names": read_names, "skipped_names": skipped_names}

# SaveVersion.writeMeta(DataOutput, StringMap)
# (SaveVersion.java:112-149, N2781): campaign
# prepare/save-info descriptor, node_save per
# tech node in order, result starts as tags copy
# (null tags empty) then merged defaults
# overwrite tags; values stringified Java-style
# in GD; JsonIO values are callee-result
# descriptors (body not quoted, F2 untouched);
# non-headless with no control dereferences
# control.input for controlledType and throws
# before the write. Stream-descriptor frame
# confirmed 2026-12-15.
static func source_save_version_write_meta_state(tags: Variant, is_campaign: bool, tech_nodes: Array, saved_millis: int, headless: bool, total_playtime: int, build: int, map_name: String, wave: int, tick: float, wavetime: float, stats_json: String, rules_json: String, sector_preset: Variant, locales_json: String, mods_json: String, control_present: bool, control_groups_json: String, width: int, height: int, viewpos: String, controlled_type: Variant, cores_empty: bool, player_present: bool, player_team_id: int, default_team_id: int, external_assets_size: int) -> Dictionary:
	var ops: Array = []
	if is_campaign:
		ops.append(["sector_prepare"])
		ops.append(["sector_save_info"])
	for node_name in tech_nodes:
		ops.append(["node_save", str(node_name)])
	if not headless and not control_present:
		return {"ops": ops, "result": {}, "count": 0, "error": "NullPointerException", "thrown": true, "completed": false}
	var result: Dictionary = {}
	if tags is Dictionary:
		for key in tags:
			result[str(key)] = str(tags[key])
	var tick_text: String = str(tick)
	if not tick_text.contains(".") and not tick_text.contains("e") and not tick_text.contains("inf") and not tick_text.contains("nan"):
		tick_text += ".0"
	var wavetime_text: String = str(wavetime)
	if not wavetime_text.contains(".") and not wavetime_text.contains("e") and not wavetime_text.contains("inf") and not wavetime_text.contains("nan"):
		wavetime_text += ".0"
	result["saved"] = str(saved_millis)
	result["playtime"] = str(0 if headless else total_playtime)
	result["build"] = str(build)
	result["mapname"] = map_name
	result["wave"] = str(wave)
	result["tick"] = tick_text
	result["wavetime"] = wavetime_text
	result["stats"] = stats_json
	result["rules"] = rules_json
	result["sectorPreset"] = str(sector_preset) if sector_preset != null else ""
	result["locales"] = locales_json
	result["mods"] = mods_json
	result["controlGroups"] = "null" if headless or not control_present else control_groups_json
	result["width"] = str(width)
	result["height"] = str(height)
	result["viewpos"] = viewpos
	result["controlledType"] = "null" if headless or controlled_type == null else str(controlled_type)
	result["nocores"] = "true" if cores_empty else "false"
	result["playerteam"] = str(player_team_id if player_present else default_team_id)
	result["hasExternalAssets"] = "true" if external_assets_size > 0 else "false"
	ops.append(["write_string_map"])
	return {"ops": ops, "result": result, "count": result.size(), "error": "", "thrown": false, "completed": true}

# SaveVersion.readMeta(DataInput, WorldContext)
# (SaveVersion.java:151-197, N2797): read_string_map
# descriptor, wave/wavetime/tick parsed in GD
# (invalid or absent -> default; wavetime default is
# the OLD rules waveSpacing), stats/rules/locales are
# JsonIO callee results (F2 body not quoted), empty
# spawns replaced from waves, sector assigned then
# apply_rules, serpulo+scorching planet replaced with
# erekir, non-headless viewpos/camera/player/team/
# control-groups legs, map by_name with the triple-
# backslash lookup default and Unknown 1x1 fallback.
# Stream-descriptor + JsonIO-callee frame confirmed
# 2026-12-16.
static func source_save_version_read_meta_state(map: Dictionary, wave_spacing: float, stats: Variant, rules: Variant, locales: Variant, rules_spawns_empty: bool, waves_spawns: Variant, sector: Variant, rules_planet: String, rules_has_scorching: bool, headless: bool, controlled_type: Variant, default_team_id: int, net_client: bool, control_groups: Variant, control_groups_length: int, matched_map: Variant) -> Dictionary:
	var ops: Array = [["read_string_map"]]
	var wave: int = int(str(map["wave"])) if map.has("wave") and str(map["wave"]).is_valid_int() else 0
	var wavetime: float = float(str(map["wavetime"])) if map.has("wavetime") and str(map["wavetime"]).is_valid_float() else wave_spacing
	var tick: float = float(str(map["tick"])) if map.has("tick") and str(map["tick"]).is_valid_float() else 0.0
	ops.append(["json_read_stats", str(map.get("stats", "{}"))])
	ops.append(["json_read_rules", str(map.get("rules", "{}"))])
	ops.append(["json_read_locales", str(map.get("locales", "{}"))])
	var out_rules: Dictionary = rules.duplicate() if rules is Dictionary else {}
	if rules_spawns_empty:
		ops.append(["waves_get"])
		out_rules["spawns"] = waves_spawns
	if sector != null:
		ops.append(["sector_assign", sector])
		out_rules["sector"] = sector
		ops.append(["apply_rules", sector])
	var planet: String = rules_planet
	if planet == "serpulo" and rules_has_scorching:
		planet = "erekir"
		ops.append(["planet_replace_erekir"])
	out_rules["planet"] = planet
	var view: Variant = null
	var out_controlled_type: Variant = null
	var player_team_id: int = -1
	var out_control_groups: Variant = null
	if not headless:
		var viewpos_text: Variant = map.get("viewpos")
		ops.append(["try_from_string", viewpos_text])
		view = {"x": 0.0, "y": 0.0}
		if viewpos_text is String:
			var text: String = viewpos_text
			var comma: int = text.find(",", 1)
			if comma != -1 and text.begins_with("(") and text.ends_with(")"):
				var x_text: String = text.substr(1, comma - 1)
				var y_text: String = text.substr(comma + 1, text.length() - comma - 2)
				if x_text.is_valid_float() and y_text.is_valid_float():
					view = {"x": float(x_text), "y": float(y_text)}
		ops.append(["camera_position_set", view])
		ops.append(["player_set", view])
		ops.append(["controlled_type_assign", str(map.get("controlledType", "<none>")), controlled_type])
		out_controlled_type = controlled_type
		var raw_team_id: int = int(str(map["playerteam"])) if map.has("playerteam") and str(map["playerteam"]).is_valid_int() else default_team_id
		var team_id: int = wrapi(raw_team_id, -128, 128) & 0xff
		ops.append(["team_get", raw_team_id, team_id])
		if not net_client and team_id != 0:
			player_team_id = team_id
			ops.append(["player_team_set", team_id])
		ops.append(["json_read_control_groups", str(map.get("controlGroups", "null"))])
		if control_groups is Array and control_groups.size() == control_groups_length:
			out_control_groups = control_groups
			ops.append(["control_groups_assign", control_groups])
	var lookup: String = str(map["mapname"]) if map.has("mapname") else "\\\\\\"
	ops.append(["by_name", lookup])
	var out_map: Variant = matched_map
	if matched_map == null:
		var fallback_name: String = str(map["mapname"]) if map.has("mapname") else "Unknown"
		out_map = {"name": fallback_name, "width": 1, "height": 1}
		ops.append(["construct_map", fallback_name])
	return {"ops": ops, "wave": wave, "wavetime": wavetime, "tick": tick, "stats": stats, "rules": out_rules, "locales": locales, "spawns_replaced": rules_spawns_empty, "sector": sector, "planet": planet, "view": view, "controlled_type": out_controlled_type, "player_team_id": player_team_id, "control_groups": out_control_groups, "map": out_map, "map_name_lookup": lookup, "completed": true}

# SaveVersion.writeMap(DataOutput)
# (SaveVersion.java:199-276, N2797): write_short
# width/height, floor+overlay pass and block pass
# with run-length consecutives capped at 255
# (write_byte signed wrap), packed byte build bit 1 /
# savedata bit 4, savedata 3 write_byte + write_int
# extra, center build write_boolean true + chunk,
# non-center write_boolean false, consecutive blocks
# only for non-entity non-savedata tiles.
# Stream-descriptor frame confirmed 2026-12-16.
static func source_save_version_write_map_state(width: int, height: int, tiles: Array) -> Dictionary:
	var ops: Array = [["write_short", wrapi(width, -32768, 32768)], ["write_short", wrapi(height, -32768, 32768)]]
	var total: int = width * height
	var i: int = 0
	while i < total:
		var tile: Dictionary = tiles[i]
		ops.append(["write_short", wrapi(int(tile.get("floor_id", 0)), -32768, 32768)])
		ops.append(["write_short", wrapi(int(tile.get("overlay_id", 0)), -32768, 32768)])
		var consecutives: int = 0
		var j: int = i + 1
		while j < total and consecutives < 255:
			var next_tile: Dictionary = tiles[j]
			if int(next_tile.get("floor_id", 0)) != int(tile.get("floor_id", 0)) or int(next_tile.get("overlay_id", 0)) != int(tile.get("overlay_id", 0)):
				break
			consecutives += 1
			j += 1
		ops.append(["write_byte", wrapi(consecutives, -128, 128)])
		i += consecutives + 1
	i = 0
	while i < total:
		var tile: Dictionary = tiles[i]
		ops.append(["write_short", wrapi(int(tile.get("block_id", 0)), -32768, 32768)])
		var savedata: bool = bool(tile.get("should_save_data", false))
		var build: Variant = tile.get("build")
		var packed: int = (1 if build != null else 0) | (4 if savedata else 0)
		ops.append(["write_byte", wrapi(packed, -128, 128)])
		if savedata:
			ops.append(["write_byte", wrapi(int(tile.get("data", 0)), -128, 128)])
			ops.append(["write_byte", wrapi(int(tile.get("floor_data", 0)), -128, 128)])
			ops.append(["write_byte", wrapi(int(tile.get("overlay_data", 0)), -128, 128)])
			ops.append(["write_int", int(tile.get("extra_data", 0))])
		if build != null:
			if bool(build.get("is_center", false)):
				ops.append(["write_boolean", true])
				ops.append(["write_chunk", int(build.get("version", 0))])
			else:
				ops.append(["write_boolean", false])
			i += 1
		elif not savedata:
			var consecutives: int = 0
			var j: int = i + 1
			while j < total and consecutives < 255:
				var next_tile: Dictionary = tiles[j]
				if int(next_tile.get("block_id", 0)) != int(tile.get("block_id", 0)) or savedata != bool(next_tile.get("should_save_data", false)):
					break
				consecutives += 1
				j += 1
			ops.append(["write_byte", wrapi(consecutives, -128, 128)])
			i += consecutives + 1
		else:
			i += 1
	return {"ops": ops, "count": ops.size(), "width": width, "height": height}

# SaveVersion.readMap(DataInput,WorldContext)
# (SaveVersion.java:278-378, N2821): unsigned
# short width/height, begin only when not
# generating (a begin throw never reaches the
# finally end), resize, floor runs of short
# floor/ore + unsigned byte consecutives with
# air floor swapped to stone, then per tile
# short block (null becomes air), packed byte
# bit0 entity / bit2 data, data bytes + extra
# int, center boolean, setBlock + build
# enabled, tile data assign + onReadTileData,
# center entity chunk readAll (throw wrapped
# in IOException) or skipChunk, onReadBuilding;
# no entity and no data reads unsigned byte
# consecutives and setBlocks the run. Finally
# end only when not generating.
# Frame: stream/entity-descriptor.
static func source_save_version_read_map_state(width: int, height: int, generating: bool, air_id: int, stone_id: int, floor_runs: Array, block_entries: Array, throws_at: String, error: String) -> Dictionary:
	var w: int = wrapi(width, 0, 65536)
	var h: int = wrapi(height, 0, 65536)
	var ops: Array = [["read_unsigned_short", "width", w], ["read_unsigned_short", "height", h], ["is_generating", generating]]
	var creates: Array = []
	var set_blocks: Array = []
	var begun: bool = false
	var ended: bool = false
	if not generating:
		ops.append(["begin"])
		if throws_at == "begin":
			return {"ops": ops, "creates": creates, "set_blocks": set_blocks, "begun": false, "ended": false, "error": error, "completed": false}
		begun = true
	ops.append(["resize", w, h])
	if throws_at == "resize":
		if not generating:
			ops.append(["end"])
			ended = true
		return {"ops": ops, "creates": creates, "set_blocks": set_blocks, "begun": begun, "ended": ended, "error": error, "completed": false}
	var total: int = w * h
	var i: int = 0
	var run_index: int = 0
	while i < total:
		var run: Dictionary = floor_runs[run_index] if run_index < floor_runs.size() else {}
		run_index += 1
		var floor_id: int = wrapi(int(run.get("floor_id", 0)), -32768, 32768)
		var ore_id: int = wrapi(int(run.get("ore_id", 0)), -32768, 32768)
		var consecutives: int = wrapi(int(run.get("consecutives", 0)), 0, 256)
		ops.append(["read_short", "floor_id", floor_id])
		ops.append(["read_short", "ore_id", ore_id])
		ops.append(["read_unsigned_byte", "consecutives", consecutives])
		if floor_id == air_id:
			floor_id = stone_id
		creates.append([i % w, i / w, floor_id, ore_id, 0])
		ops.append(["create", i % w, i / w, floor_id, ore_id, 0])
		for j in range(i + 1, i + 1 + consecutives):
			creates.append([j % w, j / w, floor_id, ore_id, 0])
			ops.append(["create", j % w, j / w, floor_id, ore_id, 0])
		i += consecutives + 1
	i = 0
	var entry_index: int = 0
	while i < total:
		var entry: Dictionary = block_entries[entry_index] if entry_index < block_entries.size() else {}
		entry_index += 1
		var block_id: int = wrapi(int(entry.get("block_id", 0)), -32768, 32768)
		ops.append(["read_short", "block_id", block_id])
		ops.append(["tile", i])
		var block: int = air_id if bool(entry.get("block_is_null", false)) else block_id
		var packed: int = wrapi(int(entry.get("packed_check", 0)), -128, 128)
		ops.append(["read_byte", "packed_check", packed])
		var had_entity: bool = (packed & 1) != 0
		var had_data: bool = (packed & 4) != 0
		var data: int = 0
		var floor_data: int = 0
		var overlay_data: int = 0
		var extra_data: int = 0
		if had_data:
			data = wrapi(int(entry.get("data", 0)), -128, 128)
			floor_data = wrapi(int(entry.get("floor_data", 0)), -128, 128)
			overlay_data = wrapi(int(entry.get("overlay_data", 0)), -128, 128)
			extra_data = wrapi(int(entry.get("extra_data", 0)), -2147483648, 2147483648)
			ops.append(["read_byte", "data", data])
			ops.append(["read_byte", "floor_data", floor_data])
			ops.append(["read_byte", "overlay_data", overlay_data])
			ops.append(["read_int", "extra_data", extra_data])
		var is_center: bool = true
		if had_entity:
			is_center = bool(entry.get("is_center", true))
			ops.append(["read_boolean", "is_center", is_center])
		if is_center:
			ops.append(["set_block", i, block])
			set_blocks.append([i, block])
			if bool(entry.get("build_present", false)):
				ops.append(["build_enabled", i, true])
		if had_data:
			ops.append(["tile_data", i, data, floor_data, overlay_data, extra_data])
			ops.append(["on_read_tile_data"])
		if had_entity:
			if is_center:
				if bool(entry.get("has_building", false)):
					var revision: int = wrapi(int(entry.get("revision", 0)), -128, 128)
					ops.append(["read_chunk_reads", revision])
					if throws_at == "read_all_" + str(i):
						if not generating:
							ops.append(["end"])
							ended = true
						return {"ops": ops, "creates": creates, "set_blocks": set_blocks, "begun": begun, "ended": ended, "error": "Failed to read tile entity of block: " + str(entry.get("block_name", "")), "completed": false}
					ops.append(["read_all", i, revision])
				else:
					ops.append(["skip_chunk"])
					if throws_at == "skip_chunk_" + str(i):
						if not generating:
							ops.append(["end"])
							ended = true
						return {"ops": ops, "creates": creates, "set_blocks": set_blocks, "begun": begun, "ended": ended, "error": error, "completed": false}
				ops.append(["on_read_building"])
		elif not had_data:
			var block_consecutives: int = wrapi(int(entry.get("consecutives", 0)), 0, 256)
			ops.append(["read_unsigned_byte", "consecutives", block_consecutives])
			for j in range(i + 1, i + 1 + block_consecutives):
				ops.append(["tile", j])
				ops.append(["set_block", j, block])
				set_blocks.append([j, block])
			i += block_consecutives
		i += 1
	if not generating:
		ops.append(["end"])
		ended = true
	return {"ops": ops, "creates": creates, "set_blocks": set_blocks, "begun": begun, "ended": ended, "error": "", "completed": true}

# SaveVersion.writeTeamBlocks(DataOutput)
# (SaveVersion.java:380-399, N2779): active team
# list descriptor copied in GD, sharded appended
# only when absent; write_int count, per team
# write_int id/plans size, per plan write_short
# x/y/rotation/block_id + write_object config.
static func source_save_version_write_team_blocks_state(active_teams: Array, sharded_team: Variant) -> Dictionary:
	var data: Array = active_teams.duplicate()
	var sharded_id: int = int(sharded_team.get("team_id", -1)) if sharded_team is Dictionary else -1
	var has_sharded: bool = false
	for team in data:
		if int(team.get("team_id", -2)) == sharded_id:
			has_sharded = true
	if not has_sharded:
		data.append(sharded_team)
	var ops: Array = [["write_int", data.size()]]
	var team_ids: Array = []
	for team in data:
		team_ids.append(int(team.get("team_id", 0)))
		ops.append(["write_int", int(team.get("team_id", 0))])
		var plans: Array = team.get("plans", [])
		ops.append(["write_int", plans.size()])
		for block in plans:
			ops.append(["write_short", wrapi(int(block.get("x", 0)), -32768, 32768)])
			ops.append(["write_short", wrapi(int(block.get("y", 0)), -32768, 32768)])
			ops.append(["write_short", wrapi(int(block.get("rotation", 0)), -32768, 32768)])
			ops.append(["write_short", wrapi(int(block.get("block_id", 0)), -32768, 32768)])
			ops.append(["write_object", block.get("config")])
	return {"ops": ops, "team_ids": team_ids, "count": data.size()}

# SaveVersion.writeWorldEntities(DataOutput)
# (SaveVersion.java:401-413, N2779): write_int
# serialize count first, non-serialize skipped,
# per entity write_chunk b(classId)/i(id)/
# before_write/write in lambda order.
static func source_save_version_write_world_entities_state(entities: Array) -> Dictionary:
	var written_ids: Array = []
	for entity in entities:
		if bool(entity.get("serialize", false)):
			written_ids.append(int(entity.get("id", 0)))
	var ops: Array = [["write_int", written_ids.size()]]
	for entity in entities:
		if not bool(entity.get("serialize", false)):
			continue
		ops.append(["write_chunk", [["b", int(entity.get("class_id", 0))], ["i", int(entity.get("id", 0))], ["before_write"], ["write"]]])
	return {"ops": ops, "written_ids": written_ids, "count": written_ids.size()}

# SaveVersion.writeEntityMapping(DataOutput)
# (SaveVersion.java:415-421, N2779): write_short
# size first, per entry write_short key +
# write_utf value, visited-order.
static func source_save_version_write_entity_mapping_state(entries: Array) -> Dictionary:
	var ops: Array = [["write_short", wrapi(entries.size(), -32768, 32768)]]
	for entry in entries:
		ops.append(["write_short", wrapi(int(entry.get("key", 0)), -32768, 32768)])
		ops.append(["write_utf", str(entry.get("value", ""))])
	return {"ops": ops, "count": entries.size()}

# SaveVersion.writeEntities(DataOutput)
# (SaveVersion.java:423-427, N2779): delegate
# descriptor mapping/team_blocks/world in order.
static func source_save_version_write_entities_state() -> Dictionary:
	return {"ops": [["write_entity_mapping"], ["write_team_blocks"], ["write_world_entities"]]}

# SaveVersion.writeMarkers(DataOutput)
# (SaveVersion.java:429-431, N2778): single
# delegate descriptor, markers identity kept.
static func source_save_version_write_markers_state(markers: Variant) -> Dictionary:
	return {"ops": [["markers_write", markers]], "markers": markers}

# SaveVersion.readMarkers(DataInput)
# (SaveVersion.java:433-435, N2778): single
# delegate descriptor, markers identity kept.
static func source_save_version_read_markers_state(markers: Variant) -> Dictionary:
	return {"ops": [["markers_read", markers]], "markers": markers}

# SaveVersion.readTeamBlocks(DataInput)
# (SaveVersion.java:437-459, N2798): read_int
# teamc first, new Reads, per team Team.get of
# read_int (id wraps ((byte)id)&0xff), read_int
# blocks, plans cleared, capacity capped at
# min(blocks, 1000), per block read_short
# x/y/rot/bid + read_object config (config read
# even for duplicates), packed-position dedupe
# keeps the first plan only.
static func source_save_version_read_team_blocks_state(teams: Array) -> Dictionary:
	var ops: Array = [["read_int", teams.size()], ["new_reads"]]
	var out_teams: Array = []
	for team in teams:
		var raw_id: int = int(team.get("team_id", 0))
		var team_id: int = raw_id & 0xff
		var blocks: Array = team.get("blocks", [])
		var block_count: int = int(team.get("blocks_count", blocks.size()))
		ops.append(["read_int", raw_id])
		ops.append(["team_get", team_id])
		ops.append(["team_data", team_id])
		ops.append(["read_int", block_count])
		ops.append(["plans_clear", team_id])
		var capacity: int = mini(block_count, 1000)
		ops.append(["ensure_capacity", capacity])
		var seen: Array = []
		var plans: Array = []
		var limit: int = mini(block_count, blocks.size())
		for j in range(maxi(limit, 0)):
			var block: Dictionary = blocks[j]
			var x: int = wrapi(int(block.get("x", 0)), -32768, 32768)
			var y: int = wrapi(int(block.get("y", 0)), -32768, 32768)
			var rotation: int = wrapi(int(block.get("rotation", 0)), -32768, 32768)
			var block_id: int = wrapi(int(block.get("block_id", 0)), -32768, 32768)
			ops.append(["read_short", x])
			ops.append(["read_short", y])
			ops.append(["read_short", rotation])
			ops.append(["read_short", block_id])
			ops.append(["read_object", block.get("config")])
			var packed: int = (x << 16) | (y & 0xffff)
			if not seen.has(packed):
				seen.append(packed)
				plans.append({"x": x, "y": y, "rotation": rotation, "block_id": block_id, "config": block.get("config")})
		out_teams.append({"team_id": team_id, "capacity": capacity, "plans": plans})
	return {"ops": ops, "teams": out_teams, "count": teams.size()}

# SaveVersion.readWorldEntities(DataInput, Prov[])
# (SaveVersion.java:461-495, N2798): read_int
# amount first, per chunk ub typeid; unmapped
# type skips len-1 bytes and returns; mapped
# reads i id, creates entity, checkNextId,
# sets id, entity read, first-seen id adds,
# duplicate id warns and queues reassignment;
# reassigned get nextId and add after the loop;
# afterReadAll runs last, even for negative
# amount.
static func source_save_version_read_world_entities_state(amount: int, entries: Array, next_ids: Array) -> Dictionary:
	var ops: Array = [["read_int", amount]]
	var used_ids: Array = []
	var reassign: Array = []
	var added: Array = []
	var limit: int = mini(amount, entries.size())
	for j in range(maxi(limit, 0)):
		var entry: Dictionary = entries[j]
		var type_id: int = int(entry.get("type_id", 0))
		var chunk_ops: Array = [["ub", type_id]]
		if not bool(entry.get("mapped", false)):
			chunk_ops.append(["skip", int(entry.get("length", 0)) - 1])
			ops.append(["read_chunk", chunk_ops])
			continue
		var id: int = int(entry.get("id", 0))
		chunk_ops.append(["i", id])
		chunk_ops.append(["entity_get", type_id])
		chunk_ops.append(["check_next_id", id])
		chunk_ops.append(["set_id", id])
		chunk_ops.append(["entity_read"])
		if not used_ids.has(id):
			used_ids.append(id)
			chunk_ops.append(["add"])
			added.append({"id": id, "entity": entry.get("entity")})
		else:
			chunk_ops.append(["warn_duplicate", id, entry.get("entity")])
			reassign.append(entry.get("entity"))
		ops.append(["read_chunk", chunk_ops])
	for i in range(reassign.size()):
		var next_id: int = int(next_ids[i]) if i < next_ids.size() else 0
		ops.append(["next_id", next_id])
		ops.append(["set_id", next_id])
		ops.append(["add"])
		added.append({"id": next_id, "entity": reassign[i]})
	ops.append(["after_read_all"])
	return {"ops": ops, "added": added, "used_ids": used_ids, "reassigned": reassign.size(), "count": amount}

# SaveVersion.readEntityMapping(DataInput)
# (SaveVersion.java:497-511, N2779): base idMap
# descriptor copied in GD, read_short amount
# first, per entry read_short id + read_utf name
# + map(name) Prov descriptor assigned at id.
static func source_save_version_read_entity_mapping_state(base_mapping: Array, entries: Array) -> Dictionary:
	var mapping: Array = base_mapping.duplicate()
	var ops: Array = [["read_short", entries.size()]]
	for entry in entries:
		ops.append(["read_short", int(entry.get("id", 0))])
		ops.append(["read_utf", str(entry.get("name", ""))])
		ops.append(["map", str(entry.get("name", ""))])
		mapping[int(entry.get("id", 0))] = entry.get("prov")
	return {"ops": ops, "mapping": mapping, "amount": entries.size()}

# SaveVersion.readEntities(DataInput)
# (SaveVersion.java:513-517, N2779): delegate
# descriptor mapping/team_blocks/world(mapping),
# mapping identity preserved.
static func source_save_version_read_entities_state(mapping: Variant) -> Dictionary:
	return {"ops": [["read_entity_mapping"], ["read_team_blocks"], ["read_world_entities", mapping]], "mapping": mapping}

# SaveVersion.readDataPatches(DataInput)
# (SaveVersion.java:519-555, N2791): version
# read_int ignored, total read_int, negative
# total throws NegativeArraySize (Seq capacity),
# per entry read_byte type id validated against
# DataAssetType.all size 6, read_utf path,
# read_boolean embedded, create + set_path, then
# asset_read or read_fully 32-byte hash +
# set_hash + log_warn when not cached; fire
# DataPatchLoadEvent then data load.
static func source_save_version_read_data_patches_state(version: int, total: int, entries: Array) -> Dictionary:
	var ops: Array = [["read_int", version], ["read_int", total]]
	var assets: Array = []
	if total < 0:
		return {"ops": ops, "assets": assets, "count": 0, "error": "NegativeArraySizeException: " + str(total), "thrown": true, "completed": false}
	for i in total:
		var entry: Dictionary = entries[i]
		var type_id: int = wrapi(int(entry.get("type_id", 0)), -128, 128)
		ops.append(["read_byte", type_id])
		if type_id < 0 or type_id >= 6:
			return {"ops": ops, "assets": assets, "count": assets.size(), "error": "Invalid asset type ID: " + str(type_id), "thrown": true, "completed": false}
		var path: String = str(entry.get("path", ""))
		var embedded: bool = bool(entry.get("embedded", false))
		ops.append(["read_utf", path])
		ops.append(["read_boolean", embedded])
		ops.append(["create", type_id])
		ops.append(["set_path", entry.get("asset"), path])
		if embedded:
			ops.append(["asset_read", entry.get("asset")])
		else:
			ops.append(["read_fully", entry.get("hash"), entry.get("asset")])
			ops.append(["set_hash", entry.get("asset"), entry.get("hash")])
			if not bool(entry.get("is_cached", false)):
				ops.append(["log_warn", "Asset @: cache file not found.", path])
		assets.append(entry.get("asset"))
	ops.append(["fire_data_patch_load", assets])
	ops.append(["data_load", assets])
	return {"ops": ops, "assets": assets, "count": assets.size(), "error": "", "thrown": false, "completed": true}

# SaveVersion.writeDataPatches(DataOutput, boolean)
# (SaveVersion.java:557-578, N2791): write_int
# patch format version 2, write_int asset count,
# per asset embed = force_embed or always
# embedded or byte hash null, write_byte type
# ordinal, write_utf path, write_boolean embed,
# then asset_write or write of the hash bytes.
static func source_save_version_write_data_patches_state(force_embed: bool, assets: Array) -> Dictionary:
	var ops: Array = [["write_int", 2], ["write_int", assets.size()]]
	var embed_flags: Array = []
	for asset in assets:
		var embed: bool = force_embed or bool(asset.get("always_embedded", false)) or asset.get("byte_hash") == null
		embed_flags.append(embed)
		ops.append(["write_byte", wrapi(int(asset.get("type_ordinal", 0)), -128, 128)])
		ops.append(["write_utf", str(asset.get("path", ""))])
		ops.append(["write_boolean", embed])
		if embed:
			ops.append(["asset_write", asset.get("asset")])
		else:
			ops.append(["write", asset.get("byte_hash")])
	return {"ops": ops, "count": assets.size(), "embed_flags": embed_flags}

# SaveVersion.readContentHeader(DataInput)
# (SaveVersion.java:580-607, N2792): read
# unsigned byte mapped count, per entry read_byte
# type ordinal into ContentType.all (18 entries),
# read_short total, read_utf names resolved via
# getByName with the block-only fallback map; set
# temporary mapper, then versions below 11 fire
# the patch load event with an empty asset list.
static func source_save_version_read_content_header_state(version: int, mapped: int, entries: Array, fallback: Dictionary) -> Dictionary:
	var mapped_count: int = wrapi(mapped, 0, 256)
	var ops: Array = [["read_unsigned_byte", mapped_count]]
	var map: Array = []
	for i in 18:
		map.append([])
	for i in mapped_count:
		var entry: Dictionary = entries[i]
		var type_ordinal: int = wrapi(int(entry.get("type_byte", 0)), -128, 128)
		ops.append(["read_byte", type_ordinal])
		if type_ordinal < 0 or type_ordinal >= 18:
			return {"ops": ops, "map": map, "mapped": mapped_count, "thrown": true, "error": "ArrayIndexOutOfBoundsException: Index " + str(type_ordinal) + " out of bounds for length 18", "completed": false}
		var total: int = wrapi(int(entry.get("total", 0)), -32768, 32768)
		ops.append(["read_short", total])
		if total < 0:
			return {"ops": ops, "map": map, "mapped": mapped_count, "thrown": true, "error": "NegativeArraySizeException: " + str(total), "completed": false}
		var row: Array = []
		var names: Array = entry.get("names", [])
		for j in total:
			var item: Dictionary = names[j]
			var name: String = str(item.get("name", ""))
			ops.append(["read_utf", name])
			var lookup: String = str(fallback.get(name, name)) if type_ordinal == 1 else name
			ops.append(["get_by_name", type_ordinal, lookup])
			row.append(item.get("resolved"))
		map[type_ordinal] = row
	ops.append(["set_temporary_mapper", map])
	if version < 11:
		ops.append(["fire_data_patch_load", []])
		ops.append(["data_load", []])
	return {"ops": ops, "map": map, "mapped": mapped_count, "thrown": false, "error": "", "completed": true}

# SaveVersion.writeContentHeader(DataOutput)
# (SaveVersion.java:609-629, N2792): count groups
# whose first entry is mappable, write_byte that
# count, then per qualifying group write_byte type
# ordinal, write_short size, write_utf each name
# in visited order.
static func source_save_version_write_content_header_state(groups: Array) -> Dictionary:
	var mappable: int = 0
	for group in groups:
		if int(group.get("size", 0)) > 0 and bool(group.get("first_mappable", false)):
			mappable += 1
	var ops: Array = [["write_byte", wrapi(mappable, -128, 128)]]
	var written: int = 0
	for group in groups:
		if int(group.get("size", 0)) > 0 and bool(group.get("first_mappable", false)):
			ops.append(["write_byte", wrapi(int(group.get("type_ordinal", 0)), -128, 128)])
			ops.append(["write_short", wrapi(int(group.get("size", 0)), -32768, 32768)])
			for name in group.get("names", []):
				ops.append(["write_utf", str(name)])
				written += 1
	return {"ops": ops, "mappable": mappable, "written": written}

# SavePreviewLoader.loadAsync(AssetManager, String,
# Fi, TextureParameter) (SavePreviewLoader.java:
# 15-22, N2774): sibling path precomputed; super
# delegate descriptor, on throw printStackTrace then
# sibling delete in Java order.
static func source_save_preview_loader_load_async_state(manager: Variant, file_name: String, sibling_file: String, parameter: Variant, super_throws: bool, error: Variant) -> Dictionary:
	var ops: Array = [["super_load_async", manager, file_name, sibling_file, parameter]]
	var deleted: bool = false
	if super_throws:
		ops.append(["print_stack_trace", error])
		ops.append(["delete", sibling_file])
		deleted = true
	return {"ops": ops, "deleted": deleted}

# LegacyIO.readServers() (N2819,
# LegacyIO.java:26-49): Seq<Server> arr; try{
# bytes = Core.settings.getBytes("server-list");
# length = stream.readInt(); if(length > 0){
# stream.readUTF(); for each: server.ip =
# stream.readUTF(); server.port = stream.readInt();
# arr.add(server); } }catch(Exception e){
# e.printStackTrace(); } return arr;
# Frame: stream-descriptor -- length <= 0 skips
# type-name UTF and loop; any exception caught,
# printed, partially filled arr still returned.
static func source_legacy_io_read_servers_state(length: int, entries: Array, throws_at: String, error: String) -> Dictionary:
	var ops: Array = [["get_bytes", "server-list"]]
	var result: Array = []
	if throws_at == "get_bytes":
		ops.append(["print_stack_trace", error])
		return {"ops": ops, "result": result, "printed": true}
	if throws_at == "read_int":
		ops.append(["print_stack_trace", error])
		return {"ops": ops, "result": result, "printed": true}
	ops.append(["read_int", length])
	if length > 0:
		if throws_at == "read_utf_type":
			ops.append(["print_stack_trace", error])
			return {"ops": ops, "result": result, "printed": true}
		ops.append(["read_utf_type"])
		for i in range(length):
			var entry: Array = entries[i] if i < entries.size() else ["", 0]
			if throws_at == "read_utf_ip_" + str(i):
				ops.append(["print_stack_trace", error])
				return {"ops": ops, "result": result, "printed": true}
			ops.append(["read_utf_ip", entry[0]])
			if throws_at == "read_int_port_" + str(i):
				ops.append(["print_stack_trace", error])
				return {"ops": ops, "result": result, "printed": true}
			ops.append(["read_int_port", entry[1]])
			ops.append(["add_server", entry[0], entry[1]])
			result.append([entry[0], entry[1]])
	return {"ops": ops, "result": result, "printed": false}

# LegacyRegionSaveVersion.read (N2819,
# LegacyRegionSaveVersion.java:18-29):
# readRegion meta; readRegion content; try{
# readRegion map; readRegion entities; }finally{
# content.setTemporaryMapper(null); }
# Frame: stream-descriptor -- no patches/markers/
# custom regions (<=6 legacy shape); content is
# OUTSIDE the try, so meta/content throws do NOT
# clear the temporary mapper, map/entities throws
# clear it in finally.
static func source_legacy_region_save_version_read_state(context: Variant, throws_at: String, error: String) -> Dictionary:
	var ops: Array = [["read_region", "meta", context]]
	if throws_at == "meta":
		return {"ops": ops, "mapper_cleared": false, "error": error, "completed": false}
	ops.append(["read_region", "content"])
	if throws_at == "content":
		return {"ops": ops, "mapper_cleared": false, "error": error, "completed": false}
	ops.append(["read_region", "map", context])
	if throws_at == "map":
		ops.append(["set_temporary_mapper", null])
		return {"ops": ops, "mapper_cleared": true, "error": error, "completed": false}
	ops.append(["read_region", "entities"])
	ops.append(["set_temporary_mapper", null])
	if throws_at == "entities":
		return {"ops": ops, "mapper_cleared": true, "error": error, "completed": false}
	return {"ops": ops, "mapper_cleared": true, "error": "", "completed": true}

# Save1.readEntities (N2820, Save1.java:12-14):
# pure delegate to readLegacyEntities(stream).
# Frame: stream-descriptor -- callee body is a
# callee result, not ported here.
static func source_save1_read_entities_state(throws_at: String, error: String) -> Dictionary:
	var ops: Array = [["read_legacy_entities"]]
	if throws_at == "read_legacy_entities":
		return {"ops": ops, "error": error, "completed": false}
	return {"ops": ops, "error": "", "completed": true}

# Save2.readEntities (N2820, Save2.java:12-14):
# pure delegate to readLegacyEntities(stream),
# identical shape to Save1.
static func source_save2_read_entities_state(throws_at: String, error: String) -> Dictionary:
	var ops: Array = [["read_legacy_entities"]]
	if throws_at == "read_legacy_entities":
		return {"ops": ops, "error": error, "completed": false}
	return {"ops": ops, "error": "", "completed": true}

# Save3.readEntities (N2820, Save3.java:17-29):
# readInt teamc; per team Team.get(readInt),
# team.data(), readInt blocks, per block
# plans.addLast(new BlockPlan(readShort x3,
# content.block(readShort), readInt config));
# then readLegacyEntities(stream). Negative
# teamc runs zero team iterations but the legacy
# read still happens. Frame: stream-descriptor.
static func source_save3_read_entities_state(teamc: int, team_entries: Array, throws_at: String, error: String) -> Dictionary:
	var ops: Array = [["read_int", "teamc", teamc]]
	var plans: Array = []
	for i in range(maxi(teamc, 0)):
		var entry: Array = team_entries[i] if i < team_entries.size() else [0, []]
		var team_id: int = int(entry[0])
		if throws_at == "team_get_" + str(i):
			ops.append(["team_get", team_id])
			return {"ops": ops, "plans": plans, "error": error, "completed": false}
		ops.append(["team_get", team_id])
		ops.append(["team_data", team_id])
		var blocks: Array = entry[1]
		if throws_at == "read_blocks_" + str(i):
			ops.append(["read_int", "blocks"])
			return {"ops": ops, "plans": plans, "error": error, "completed": false}
		ops.append(["read_int", "blocks", blocks.size()])
		for j in range(blocks.size()):
			var b: Array = blocks[j]
			if throws_at == "add_plan_" + str(i) + "_" + str(j):
				ops.append(["add_plan", team_id])
				return {"ops": ops, "plans": plans, "error": error, "completed": false}
			var plan: Array = [team_id, wrapi(int(b[0]), -32768, 32768), wrapi(int(b[1]), -32768, 32768), wrapi(int(b[2]), -32768, 32768), wrapi(int(b[3]), -32768, 32768), wrapi(int(b[4]), -2147483648, 2147483648)]
			ops.append(["add_plan", plan])
			plans.append(plan)
	ops.append(["read_legacy_entities"])
	if throws_at == "read_legacy_entities":
		return {"ops": ops, "plans": plans, "error": error, "completed": false}
	return {"ops": ops, "plans": plans, "error": "", "completed": true}

# Save4.readEntities (N2820, Save4.java:15-18):
# readTeamBlocks(stream) then
# readWorldEntities(stream, EntityMapping.idMap).
# No entity ID mapping read of its own.
static func source_save4_read_entities_state(throws_at: String, error: String) -> Dictionary:
	var ops: Array = [["read_team_blocks"]]
	if throws_at == "read_team_blocks":
		return {"ops": ops, "error": error, "completed": false}
	ops.append(["read_world_entities", "EntityMapping.idMap"])
	if throws_at == "read_world_entities":
		return {"ops": ops, "error": error, "completed": false}
	return {"ops": ops, "error": "", "completed": true}

# Save11.read (N2820, Save11.java:26-39):
# readRegion meta; readRegion content; try{
# readRegion patches; readRegion map;
# readRegion entities; readRegion markers;
# readRegion custom; }finally{
# content.setTemporaryMapper(null); }
# Patches sit BEFORE the map (unlike >= 12) and
# inside the try; meta/content are outside, so
# their throws do NOT clear the temporary
# mapper. Frame: stream-descriptor.
static func source_save11_read_state(context: Variant, throws_at: String, error: String) -> Dictionary:
	var ops: Array = [["read_region", "meta", context]]
	if throws_at == "meta":
		return {"ops": ops, "mapper_cleared": false, "error": error, "completed": false}
	ops.append(["read_region", "content"])
	if throws_at == "content":
		return {"ops": ops, "mapper_cleared": false, "error": error, "completed": false}
	for region in ["patches", "map", "entities", "markers", "custom"]:
		if region == "map":
			ops.append(["read_region", "map", context])
		else:
			ops.append(["read_region", region])
		if throws_at == region:
			ops.append(["set_temporary_mapper", null])
			return {"ops": ops, "mapper_cleared": true, "error": error, "completed": false}
	ops.append(["set_temporary_mapper", null])
	return {"ops": ops, "mapper_cleared": true, "error": "", "completed": true}

# Save11.readDataPatches(DataInput)
# (Save11.java:43-57, N2878, twin-register
# qua owner goc N2791): old simplified
# string-only patches; unsigned byte amount,
# per patch int len, byte[len] readFully,
# PatchAsset from the UTF-8 string; then fire
# DataPatchLoadEvent and state.data.load, in
# that order, only when the loop completes.
# Negative len throws NegativeArraySize, short
# stream throws EOF; partial assets are kept
# and neither fire nor load runs. Frame:
# stream-descriptor.
static func source_save11_read_data_patches_state(amount: int, entries: Array) -> Dictionary:
	var amount_count: int = wrapi(amount, 0, 256)
	var ops: Array = [["read_unsigned_byte", amount_count]]
	var assets: Array = []
	for i in amount_count:
		if i >= entries.size():
			return {"ops": ops, "assets": assets, "count": assets.size(), "error": "EOFException", "thrown": true, "completed": false}
		var entry: Dictionary = entries[i]
		var length: int = wrapi(int(entry.get("len", 0)), -2147483648, 2147483648)
		ops.append(["read_int", length])
		if length < 0:
			return {"ops": ops, "assets": assets, "count": assets.size(), "error": "NegativeArraySizeException: " + str(length), "thrown": true, "completed": false}
		var bytes_in: Array = entry.get("bytes", [])
		if bytes_in.size() < length:
			ops.append(["read_fully", length])
			return {"ops": ops, "assets": assets, "count": assets.size(), "error": "EOFException", "thrown": true, "completed": false}
		var used: PackedByteArray = PackedByteArray()
		var used_arr: Array = []
		for j in length:
			var byte_value: int = wrapi(int(bytes_in[j]), 0, 256)
			used.append(byte_value)
			used_arr.append(byte_value)
		ops.append(["read_fully", used_arr])
		var text: String = used.get_string_from_utf8()
		assets.append(text)
		ops.append(["add_patch_asset", text])
	ops.append(["fire_data_patch_load", assets])
	ops.append(["data_load", assets])
	return {"ops": ops, "assets": assets, "count": assets.size(), "error": "", "thrown": false, "completed": true}

# Save12.readDataPatches (Save12.java:22-49,
# N2879, twin-register qua owner goc N2791):
# version int read and ignored, patch loop
# (int len, byte[len] readFully, PatchAsset
# from the UTF-8 string), then image loop
# (UTF name, width/height shorts read and
# ignored, byte[readInt] readFully, ImageAsset
# over the cached bytes); then fire
# DataPatchLoadEvent and state.data.load, in
# that order, only when both loops complete.
# Negative counts skip their loop; negative
# len throws NegativeArraySize, short stream
# throws EOF; partial assets are kept and
# neither fire nor load runs. Frame:
# stream-descriptor.
static func source_save12_read_data_patches_state(version: int, patch_amount: int, patch_entries: Array, image_amount: int, image_entries: Array) -> Dictionary:
	var ops: Array = [["read_int_version", wrapi(version, -2147483648, 2147483648)]]
	var assets: Array = []
	var patches: int = wrapi(patch_amount, -2147483648, 2147483648)
	ops.append(["read_int_patch_amount", patches])
	for i in maxi(patches, 0):
		if i >= patch_entries.size():
			return {"ops": ops, "assets": assets, "count": assets.size(), "error": "EOFException", "thrown": true, "completed": false}
		var entry: Dictionary = patch_entries[i]
		var length: int = wrapi(int(entry.get("len", 0)), -2147483648, 2147483648)
		ops.append(["read_int", length])
		if length < 0:
			return {"ops": ops, "assets": assets, "count": assets.size(), "error": "NegativeArraySizeException: " + str(length), "thrown": true, "completed": false}
		var bytes_in: Array = entry.get("bytes", [])
		if bytes_in.size() < length:
			ops.append(["read_fully", length])
			return {"ops": ops, "assets": assets, "count": assets.size(), "error": "EOFException", "thrown": true, "completed": false}
		var used: PackedByteArray = PackedByteArray()
		var used_arr: Array = []
		for j in length:
			var byte_value: int = wrapi(int(bytes_in[j]), 0, 256)
			used.append(byte_value)
			used_arr.append(byte_value)
		ops.append(["read_fully", used_arr])
		var text: String = used.get_string_from_utf8()
		assets.append(text)
		ops.append(["add_patch_asset", text])
	var images: int = wrapi(image_amount, -2147483648, 2147483648)
	ops.append(["read_int_image_amount", images])
	for i in maxi(images, 0):
		if i >= image_entries.size():
			return {"ops": ops, "assets": assets, "count": assets.size(), "error": "EOFException", "thrown": true, "completed": false}
		var entry: Dictionary = image_entries[i]
		var image_name: String = str(entry.get("name", ""))
		ops.append(["read_utf", image_name])
		ops.append(["read_short", wrapi(int(entry.get("width", 0)), -32768, 32768)])
		ops.append(["read_short", wrapi(int(entry.get("height", 0)), -32768, 32768)])
		var length: int = wrapi(int(entry.get("len", 0)), -2147483648, 2147483648)
		ops.append(["read_int", length])
		if length < 0:
			return {"ops": ops, "assets": assets, "count": assets.size(), "error": "NegativeArraySizeException: " + str(length), "thrown": true, "completed": false}
		var bytes_in: Array = entry.get("bytes", [])
		if bytes_in.size() < length:
			ops.append(["read_fully", length])
			return {"ops": ops, "assets": assets, "count": assets.size(), "error": "EOFException", "thrown": true, "completed": false}
		var used_arr: Array = []
		for j in length:
			used_arr.append(wrapi(int(bytes_in[j]), 0, 256))
		ops.append(["read_fully", used_arr])
		assets.append([image_name, used_arr])
		ops.append(["add_image_asset", image_name, used_arr])
	ops.append(["fire_data_patch_load", assets])
	ops.append(["data_load", assets])
	return {"ops": ops, "assets": assets, "count": assets.size(), "error": "", "thrown": false, "completed": true}

# LegacySaveVersion.readMap
# (LegacySaveVersion.java:19-105, N2859,
# twin-register qua owner goc N2821): unsigned
# short dims, begin only when not generating
# (begin throw never reaches finally end),
# resize, floor runs short floor/ore + unsigned
# byte consecutives, air floor swapped to
# stone, create run; per tile short block (null
# becomes air), occupied multiblock part
# (build present, not center, same block or
# air; short-circuit flags pinned) is not
# overridden, else setBlock + build enabled;
# hasBuilding reads legacy short chunk: version
# from in, health/packedrot/team/skip byte from
# the OUTER stream (bug-faithful), team extra
# byte only when Pack.leftByte == 8, rotation
# Pack.rightByte, items/power/liquids + build
# read from in, throw wrapped in IOException,
# onReadBuilding; else unsigned byte
# consecutives, non-air run setBlocks, air run
# only advances. Finally end when not
# generating. Frame: stream/entity-descriptor.
static func source_legacy_save_version_read_map_state(width: int, height: int, generating: bool, air_id: int, stone_id: int, floor_runs: Array, block_entries: Array, throws_at: String, error: String) -> Dictionary:
	var w: int = wrapi(width, 0, 65536)
	var h: int = wrapi(height, 0, 65536)
	var ops: Array = [["read_unsigned_short", "width", w], ["read_unsigned_short", "height", h], ["is_generating", generating]]
	var creates: Array = []
	var set_blocks: Array = []
	var begun: bool = false
	var ended: bool = false
	if not generating:
		ops.append(["begin"])
		if throws_at == "begin":
			return {"ops": ops, "creates": creates, "set_blocks": set_blocks, "begun": false, "ended": false, "error": error, "completed": false}
		begun = true
	ops.append(["resize", w, h])
	if throws_at == "resize":
		if not generating:
			ops.append(["end"])
			ended = true
		return {"ops": ops, "creates": creates, "set_blocks": set_blocks, "begun": begun, "ended": ended, "error": error, "completed": false}
	var total: int = w * h
	var i: int = 0
	var run_index: int = 0
	while i < total:
		var run: Dictionary = floor_runs[run_index] if run_index < floor_runs.size() else {}
		run_index += 1
		var floor_id: int = wrapi(int(run.get("floor_id", 0)), -32768, 32768)
		var ore_id: int = wrapi(int(run.get("ore_id", 0)), -32768, 32768)
		var consecutives: int = wrapi(int(run.get("consecutives", 0)), 0, 256)
		ops.append(["read_short", "floor_id", floor_id])
		ops.append(["read_short", "ore_id", ore_id])
		ops.append(["read_unsigned_byte", "consecutives", consecutives])
		if floor_id == air_id:
			floor_id = stone_id
		creates.append([i % w, i / w, floor_id, ore_id, 0])
		ops.append(["create", i % w, i / w, floor_id, ore_id, 0])
		for j in range(i + 1, i + 1 + consecutives):
			creates.append([j % w, j / w, floor_id, ore_id, 0])
			ops.append(["create", j % w, j / w, floor_id, ore_id, 0])
		i += consecutives + 1
	i = 0
	var entry_index: int = 0
	while i < total:
		var entry: Dictionary = block_entries[entry_index] if entry_index < block_entries.size() else {}
		entry_index += 1
		var block_id: int = wrapi(int(entry.get("block_id", 0)), -32768, 32768)
		ops.append(["read_short", "block_id", block_id])
		ops.append(["tile", i])
		var block: int = air_id if bool(entry.get("block_is_null", false)) else block_id
		var build_present: bool = bool(entry.get("build_present", false))
		var center_checked: bool = build_present
		var is_center: bool = bool(entry.get("is_center", true))
		var block_checked: bool = build_present and not is_center
		var occupied: bool = block_checked and (int(entry.get("build_block_id", -1)) == block or block == air_id)
		ops.append(["occupied", i, occupied, center_checked, block_checked])
		if not occupied:
			ops.append(["set_block", i, block])
			set_blocks.append([i, block])
			if bool(entry.get("build_present_after_set", entry.get("has_building", false))):
				ops.append(["build_enabled", i, true])
		if bool(entry.get("has_building", false)):
			ops.append(["read_legacy_short_chunk", i])
			var version: int = wrapi(int(entry.get("version", 0)), -128, 128)
			ops.append(["read_byte", "version", version, "in"])
			var health: int = wrapi(int(entry.get("health", 0)), 0, 65536)
			ops.append(["read_unsigned_short", "health", health, "stream"])
			ops.append(["build_health", i, health])
			var packed_rot: int = wrapi(int(entry.get("packed_rot", 0)), -128, 128)
			ops.append(["read_byte", "packed_rot", packed_rot, "stream"])
			var left: int = (packed_rot >> 4) & 15
			var team: int = left
			if left == 8:
				team = wrapi(int(entry.get("team_byte", 0)), -128, 128)
				ops.append(["read_byte", "team", team, "stream"])
			var rotation: int = packed_rot & 15
			ops.append(["set_team", i, team])
			ops.append(["build_rotation", i, rotation])
			if bool(entry.get("items_present", false)):
				ops.append(["items_read", i, true])
			if bool(entry.get("power_present", false)):
				ops.append(["power_read", i, true])
			if bool(entry.get("liquids_present", false)):
				ops.append(["liquids_read", i, true])
			ops.append(["read_byte", "skip_cons_valid", "stream"])
			ops.append(["build_read", i, version])
			if throws_at == "build_read_" + str(i):
				if not generating:
					ops.append(["end"])
					ended = true
				return {"ops": ops, "creates": creates, "set_blocks": set_blocks, "begun": begun, "ended": ended, "error": "Failed to read tile entity of block: " + str(entry.get("block_name", "")), "completed": false}
			ops.append(["on_read_building"])
		else:
			var block_consecutives: int = wrapi(int(entry.get("consecutives", 0)), 0, 256)
			ops.append(["read_unsigned_byte", "consecutives", block_consecutives])
			if block != air_id:
				for j in range(i + 1, i + 1 + block_consecutives):
					ops.append(["tile", j])
					ops.append(["set_block", j, block])
					set_blocks.append([j, block])
			i += block_consecutives
		i += 1
	if not generating:
		ops.append(["end"])
		ended = true
	return {"ops": ops, "creates": creates, "set_blocks": set_blocks, "begun": begun, "ended": ended, "error": "", "completed": true}

# ShortChunkSaveVersion.readWorldEntities
# (ShortChunkSaveVersion.java:21-43, N2880,
# twin-register qua owner goc N2798): read_int
# amount first, per legacy short chunk ub
# typeid; typeid past mapping length throws
# ArrayIndexOutOfBounds, unmapped type skips
# len-1 bytes (len wraps unsigned short, skip
# can be -1) and returns; mapped reads i id,
# creates entity, checkNextId, sets id, entity
# read, then adds UNCONDITIONALLY (no used-id
# dedupe or reassignment unlike SaveVersion,
# duplicate ids both add); afterReadAll runs
# last, even for negative amount; a throw or
# missing chunk entry skips afterReadAll.
# Frame: stream/entity-descriptor.
static func source_short_chunk_save_version_read_world_entities_state(amount: int, entries: Array, mapping_size: int, throws_at: String, error: String) -> Dictionary:
	var ops: Array = [["read_int", amount]]
	var added: Array = []
	var limit: int = mini(amount, entries.size())
	for j in range(maxi(limit, 0)):
		var entry: Dictionary = entries[j]
		var type_id: int = wrapi(int(entry.get("type_id", 0)), 0, 256)
		var chunk_ops: Array = [["ub", type_id]]
		if type_id >= mapping_size:
			ops.append(["read_legacy_short_chunk", chunk_ops])
			return {"ops": ops, "added": added, "count": amount, "error": "ArrayIndexOutOfBoundsException: Index " + str(type_id) + " out of bounds for length " + str(mapping_size), "completed": false}
		if not bool(entry.get("mapped", false)):
			chunk_ops.append(["skip", wrapi(int(entry.get("length", 0)), 0, 65536) - 1])
			ops.append(["read_legacy_short_chunk", chunk_ops])
			continue
		var id: int = int(entry.get("id", 0))
		chunk_ops.append(["i", id])
		chunk_ops.append(["entity_get", type_id])
		chunk_ops.append(["check_next_id", id])
		chunk_ops.append(["set_id", id])
		chunk_ops.append(["entity_read"])
		if throws_at == "entity_read_" + str(j):
			ops.append(["read_legacy_short_chunk", chunk_ops])
			return {"ops": ops, "added": added, "count": amount, "error": error, "completed": false}
		chunk_ops.append(["add"])
		added.append({"id": id, "entity": entry.get("entity")})
		ops.append(["read_legacy_short_chunk", chunk_ops])
	if amount > entries.size():
		ops.append(["read_legacy_short_chunk"])
		return {"ops": ops, "added": added, "count": amount, "error": "EOFException", "completed": false}
	ops.append(["after_read_all"])
	return {"ops": ops, "added": added, "count": amount, "error": "", "completed": true}

# ShortChunkSaveVersion.readMap
# (ShortChunkSaveVersion.java:46-153, N2860,
# twin-register qua owner goc N2821): unsigned
# short dims, begin only when not generating
# (begin throw never reaches finally end),
# resize, floor runs short floor/ore + unsigned
# byte consecutives, air floor swapped to
# stone, create run; per tile short block (null
# becomes air), packedCheck bit0 entity, bit1
# old data, bit2 new data; new data reads
# data/floorData/overlayData bytes + extraData
# int before center boolean (read only with
# entity, isCenter defaults true); setBlock +
# build enabled only at center; new data
# assigned after setBlock + onReadTileData;
# entity at center reads legacy short chunk
# revision + build.readAll (throw wrapped in
# IOException) or skips legacy short chunk when
# no building, then onReadBuilding; entity off
# center reads nothing more; no entity with
# old-or-new data never reads consecutives, and
# old data setBlocks AGAIN then reads one data
# byte (both formats can run); otherwise
# unsigned byte consecutives setBlock run.
# Finally end when not generating.
# Frame: stream/entity-descriptor.
static func source_short_chunk_save_version_read_map_state(width: int, height: int, generating: bool, air_id: int, stone_id: int, floor_runs: Array, block_entries: Array, throws_at: String, error: String) -> Dictionary:
	var w: int = wrapi(width, 0, 65536)
	var h: int = wrapi(height, 0, 65536)
	var ops: Array = [["read_unsigned_short", "width", w], ["read_unsigned_short", "height", h], ["is_generating", generating]]
	var creates: Array = []
	var set_blocks: Array = []
	var begun: bool = false
	var ended: bool = false
	if not generating:
		ops.append(["begin"])
		if throws_at == "begin":
			return {"ops": ops, "creates": creates, "set_blocks": set_blocks, "begun": false, "ended": false, "error": error, "completed": false}
		begun = true
	ops.append(["resize", w, h])
	if throws_at == "resize":
		if not generating:
			ops.append(["end"])
			ended = true
		return {"ops": ops, "creates": creates, "set_blocks": set_blocks, "begun": begun, "ended": ended, "error": error, "completed": false}
	var total: int = w * h
	var i: int = 0
	var run_index: int = 0
	while i < total:
		var run: Dictionary = floor_runs[run_index] if run_index < floor_runs.size() else {}
		run_index += 1
		var floor_id: int = wrapi(int(run.get("floor_id", 0)), -32768, 32768)
		var ore_id: int = wrapi(int(run.get("ore_id", 0)), -32768, 32768)
		var consecutives: int = wrapi(int(run.get("consecutives", 0)), 0, 256)
		ops.append(["read_short", "floor_id", floor_id])
		ops.append(["read_short", "ore_id", ore_id])
		ops.append(["read_unsigned_byte", "consecutives", consecutives])
		if floor_id == air_id:
			floor_id = stone_id
		creates.append([i % w, i / w, floor_id, ore_id, 0])
		ops.append(["create", i % w, i / w, floor_id, ore_id, 0])
		for j in range(i + 1, i + 1 + consecutives):
			creates.append([j % w, j / w, floor_id, ore_id, 0])
			ops.append(["create", j % w, j / w, floor_id, ore_id, 0])
		i += consecutives + 1
	i = 0
	var entry_index: int = 0
	while i < total:
		var entry: Dictionary = block_entries[entry_index] if entry_index < block_entries.size() else {}
		entry_index += 1
		var block_id: int = wrapi(int(entry.get("block_id", 0)), -32768, 32768)
		ops.append(["read_short", "block_id", block_id])
		ops.append(["tile", i])
		var block: int = air_id if bool(entry.get("block_is_null", false)) else block_id
		var is_center: bool = true
		var packed: int = wrapi(int(entry.get("packed_check", 0)), -128, 128)
		ops.append(["read_byte", "packed_check", packed])
		var had_entity: bool = (packed & 1) != 0
		var had_data_old: bool = (packed & 2) != 0
		var had_data_new: bool = (packed & 4) != 0
		ops.append(["packed_check", i, had_entity, had_data_old, had_data_new])
		var data: int = 0
		var floor_data: int = 0
		var overlay_data: int = 0
		var extra_data: int = 0
		if had_data_new:
			data = wrapi(int(entry.get("data", 0)), -128, 128)
			floor_data = wrapi(int(entry.get("floor_data", 0)), -128, 128)
			overlay_data = wrapi(int(entry.get("overlay_data", 0)), -128, 128)
			extra_data = wrapi(int(entry.get("extra_data", 0)), -2147483648, 2147483648)
			ops.append(["read_byte", "data", data])
			ops.append(["read_byte", "floor_data", floor_data])
			ops.append(["read_byte", "overlay_data", overlay_data])
			ops.append(["read_int", "extra_data", extra_data])
		if had_entity:
			is_center = bool(entry.get("is_center", true))
			ops.append(["read_boolean", "is_center", is_center])
		if is_center:
			ops.append(["set_block", i, block])
			set_blocks.append([i, block])
			if bool(entry.get("build_present", false)):
				ops.append(["build_enabled", i, true])
		if had_data_new:
			ops.append(["tile_data", i, data, floor_data, overlay_data, extra_data])
			ops.append(["on_read_tile_data"])
		if had_entity:
			if is_center:
				if bool(entry.get("has_building", false)):
					ops.append(["read_legacy_short_chunk", i])
					var revision: int = wrapi(int(entry.get("revision", 0)), -128, 128)
					ops.append(["read_byte", "revision", revision, "in"])
					if throws_at == "read_all_" + str(i):
						if not generating:
							ops.append(["end"])
							ended = true
						return {"ops": ops, "creates": creates, "set_blocks": set_blocks, "begun": begun, "ended": ended, "error": "Failed to read tile entity of block: " + str(entry.get("block_name", "")), "completed": false}
					ops.append(["read_all", i, revision])
				else:
					ops.append(["skip_legacy_short_chunk", i])
					if throws_at == "skip_chunk_" + str(i):
						if not generating:
							ops.append(["end"])
							ended = true
						return {"ops": ops, "creates": creates, "set_blocks": set_blocks, "begun": begun, "ended": ended, "error": error, "completed": false}
				ops.append(["on_read_building"])
		elif had_data_old or had_data_new:
			if had_data_old:
				ops.append(["set_block", i, block])
				set_blocks.append([i, block])
				var old_data: int = wrapi(int(entry.get("old_data", 0)), -128, 128)
				ops.append(["read_byte", "old_data", old_data])
				ops.append(["old_tile_data", i, old_data])
		else:
			var block_consecutives: int = wrapi(int(entry.get("consecutives", 0)), 0, 256)
			ops.append(["read_unsigned_byte", "consecutives", block_consecutives])
			for j in range(i + 1, i + 1 + block_consecutives):
				ops.append(["tile", j])
				ops.append(["set_block", j, block])
				set_blocks.append([j, block])
			i += block_consecutives
		i += 1
	if not generating:
		ops.append(["end"])
		ended = true
	return {"ops": ops, "creates": creates, "set_blocks": set_blocks, "begun": begun, "ended": ended, "error": "", "completed": true}

# LegacySaveVersion.readLegacyEntities
# (LegacySaveVersion.java:107-117, N2821):
# signed byte groups, per group readInt amount
# and skip that many legacy short chunks.
# Negative groups or amount run zero iterations
# of their loop; a negative amount still moves
# to the next group. Frame: stream-descriptor.
static func source_legacy_save_version_read_legacy_entities_state(groups: int, amounts: Array, throws_at: String, error: String) -> Dictionary:
	var group_count: int = wrapi(groups, -128, 128)
	var ops: Array = [["read_byte", "groups", group_count]]
	var skips: int = 0
	for i in range(maxi(group_count, 0)):
		var amount: int = int(amounts[i]) if i < amounts.size() else 0
		ops.append(["read_int", "amount", amount])
		if throws_at == "amount_" + str(i):
			return {"ops": ops, "skips": skips, "error": error, "completed": false}
		for j in range(maxi(amount, 0)):
			ops.append(["skip_legacy_short_chunk"])
			if throws_at == "skip_" + str(i) + "_" + str(j):
				return {"ops": ops, "skips": skips, "error": error, "completed": false}
			skips += 1
	return {"ops": ops, "skips": skips, "error": "", "completed": true}

# LegacySaveVersion2.readWorldEntities
# (LegacySaveVersion2.java:16-32, N2821):
# readInt amount, per entity a legacy short
# chunk whose first unsigned byte is the type
# id; unmapped types skip len - 1, mapped
# types get/read/add with NO entity id read
# and NO afterReadAll pass (unlike the
# SaveVersion override). Negative amount runs
# zero chunks. Frame: stream/entity-descriptor.
static func source_legacy_save_version2_read_world_entities_state(amount: int, entries: Array, throws_at: String, error: String) -> Dictionary:
	var ops: Array = [["read_int", amount]]
	var added: Array = []
	var limit: int = mini(amount, entries.size())
	for j in range(maxi(limit, 0)):
		var entry: Dictionary = entries[j]
		var type_id: int = wrapi(int(entry.get("type_id", 0)), 0, 256)
		var chunk_ops: Array = [["ub", type_id]]
		if not bool(entry.get("mapped", false)):
			chunk_ops.append(["skip", int(entry.get("length", 0)) - 1])
			ops.append(["read_legacy_short_chunk", chunk_ops])
			continue
		chunk_ops.append(["entity_get", type_id])
		chunk_ops.append(["entity_read"])
		if throws_at == "entity_read_" + str(j):
			ops.append(["read_legacy_short_chunk", chunk_ops])
			return {"ops": ops, "added": added, "count": amount, "error": error, "completed": false}
		chunk_ops.append(["add"])
		added.append(entry.get("entity"))
		ops.append(["read_legacy_short_chunk", chunk_ops])
	return {"ops": ops, "added": added, "count": amount, "error": "", "completed": true}
