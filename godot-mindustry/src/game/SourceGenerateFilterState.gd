extends RefCounted
class_name SourceGenerateFilterState

# GenerateFilter.isBuffered() (N2591, GenerateFilter.java:97-99):
#     public boolean isBuffered(){
#         return false;
#     }
# A trivial-default constant: this filter
# needs NO read/write buffer. The frame carries no state -- the
# function takes no params (the N2486
# zero-param precedent). This is the first
# function in this file -- the GenerateFilter
# isBuffered home (draft C8-23 §1); later
# GenerateFilter slices (isPost) append after
# isBuffered in Java order.
static func source_generate_filter_is_buffered_state() -> Dictionary:
	return {"is_buffered": false}

# BlendFilter.isBuffered() (N2591, BlendFilter.java:24-26):
#     public boolean isBuffered(){
#         return true;
#     }
# A trivial-default constant: this filter
# needs a read/write buffer (e.g. not a 1:1 tile mapping). The frame carries no state -- the
# function takes no params (the N2486
# zero-param precedent). This is the second
# function in this file -- the GenerateFilter
# isBuffered home (draft C8-23 §1); later
# GenerateFilter slices (isPost) append after
# isBuffered in Java order.
static func source_blend_filter_is_buffered_state() -> Dictionary:
	return {"is_buffered": true}

# DistortFilter.isBuffered() (N2591, DistortFilter.java:19-21):
#     public boolean isBuffered(){
#         return true;
#     }
# A trivial-default constant: this filter
# needs a read/write buffer (e.g. not a 1:1 tile mapping). The frame carries no state -- the
# function takes no params (the N2486
# zero-param precedent). This is the third
# function in this file -- the GenerateFilter
# isBuffered home (draft C8-23 §1); later
# GenerateFilter slices (isPost) append after
# isBuffered in Java order.
static func source_distort_filter_is_buffered_state() -> Dictionary:
	return {"is_buffered": true}

# MedianFilter.isBuffered() (N2591, MedianFilter.java:26-28):
#     public boolean isBuffered(){
#         return true;
#     }
# A trivial-default constant: this filter
# needs a read/write buffer (e.g. not a 1:1 tile mapping). The frame carries no state -- the
# function takes no params (the N2486
# zero-param precedent). This is the fourth
# function in this file -- the GenerateFilter
# isBuffered home (draft C8-23 §1); later
# GenerateFilter slices (isPost) append after
# isBuffered in Java order.
static func source_median_filter_is_buffered_state() -> Dictionary:
	return {"is_buffered": true}

# OreMedianFilter.isBuffered() (N2591, OreMedianFilter.java:26-28):
#     public boolean isBuffered(){
#         return true;
#     }
# A trivial-default constant: this filter
# needs a read/write buffer (e.g. not a 1:1 tile mapping). The frame carries no state -- the
# function takes no params (the N2486
# zero-param precedent). This is the fifth
# function in this file -- the GenerateFilter
# isBuffered home (draft C8-23 §1); later
# GenerateFilter slices (isPost) append after
# isBuffered in Java order.
static func source_ore_median_filter_is_buffered_state() -> Dictionary:
	return {"is_buffered": true}

