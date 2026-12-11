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
