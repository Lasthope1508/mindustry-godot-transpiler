"""Register TypeIO.readObject(Reads, boolean, ContentMapper, boolean, boolean) (N2877).

C8-42 SLOT-C3 part 2/2, Tier C, canonical-only
(TypeIO lives in io/, nothing mirrors into the
type JSONs). writeObject was N2876.

FRAME F1: byte-cursor descriptor (frame/twin
approval 2026-12-21 covers this C8-42 slot; the
TypeIO stream-descriptor precedent is N2711-N2714/
N2731/N2877). The frame supplies the ordered
primitive reads the stream yields as
[[kind, value], ...] plus box/mapper_present/
safe/allow_arrays flags; GD consumes reads in
Java order (signed tag byte, tags 0-23, 15 is the
legacy unit-command tag consuming one extra byte
and yielding null) and returns the result
descriptor plus reads_consumed, so throw points
keep partial consumption. maxArraySize is 1000
when safe else 200 as coded; byte[] caps at
40000; Point2[] has no size guard; negative
lengths throw NegativeArraySizeException; nested
arrays throw before the length read; Object[]
recurses with allowArrays=false. Lookup results
are frame-resolved via lookup_present. No Payload
branch exists in this method body, so no
Windows-line Payload body is touched.

NOT a twin-register: java_method
TypeIO.readObject(Reads, boolean, ContentMapper,
boolean, boolean) is 0-hit in the ledger
(exact/shorthand/prefix checked; the N2863
delegate overloads are different signatures),
the decl+body pair is unowned in ledger
exact_exprs, registry/GD symbol
source_type_io_read_object_full_state 0-hit
(stem boundary: read_objectives is a different
stem) at HEAD 8cc68413. Generic body lines
already exact_exprs of earlier slices (the
switch head/case 0/1/2/3/10/11 lines shared
verbatim with readClientPlanConfig N2654,
byte type = read.b(); N2654/N2849, braces) are
NOT re-claimed; duplicate lines inside the body
are claimed once.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/io/TypeIO.java'
PROOF = '/root/C08TypeIOReadObjectFullProof'
OWNER = 'SourceTypeIOState.source_type_io_read_object_full_state'
TESTS = ['test_c08_type_io_read_object_full_registration', 'test_all_c08_type_io_read_object_full_input_evidence_is_exact', 'test_type_io_read_object_full_state', 'test_reference_graph_and_actual_c08_type_io_read_object_full']
SLICE_SOURCES = ['core/src/mindustry/io/TypeIO.java']
DECL = '    public static @Nullable Object readObject(Reads read, boolean box, @Nullable ContentMapper mapper, boolean safe, boolean allowArrays){'
BODY = '        int maxArraySize = safe ? TypeIO.maxArraySize : 200;'
EXACT_EXPRS = ['    public static @Nullable Object readObject(Reads read, boolean box, @Nullable ContentMapper mapper, boolean safe, boolean allowArrays){', '        //use a much lower array size limit for build plans', '        int maxArraySize = safe ? TypeIO.maxArraySize : 200;', '            case 4 -> {', '                byte exists = read.b();', '                if(exists != 0){', '                    //in a safe context, strings can only be 1200 chars', '                    yield read.str(safe ? 1200 : 0);', '                    yield null;', '            case 5 -> mapper == null ? content.getByID(ContentType.all[read.b()], read.s()) : mapper.get(ContentType.all[read.b()], read.s());', '            case 6 -> {', '                if(!allowArrays) throw new RuntimeException("Nested arrays are not allowed");', '                short len = read.s();', '                if(len > maxArraySize) throw new RuntimeException("Invalid array size: " + len);', '                IntSeq arr = new IntSeq(len);', '                for(int i = 0; i < len; i ++) arr.add(read.i());', '                yield arr;', '            case 7 -> new Point2(read.i(), read.i());', '            case 8 -> {', '                int len = read.ub();', '                Point2[] out = new Point2[len];', '                for(int i = 0; i < len; i ++) out[i] = Point2.unpack(read.i());', '                yield out;', '            case 9 -> content.<UnlockableContent>getByID(ContentType.all[read.b()], read.s()).techNode;', '            case 12 -> !box ? world.build(read.i()) : new BuildingBox(read.i());', '            case 13 -> LAccess.all[read.s()];', '            case 14 -> {', '                int len = read.i();', '                if(len > maxByteArraySize) throw new RuntimeException("Invalid array size: " + len);', '                byte[] bytes = new byte[len];', '                read.b(bytes);', '                yield bytes;', '            //unit command', '            case 15 -> {', '                read.b();', '                yield null;', '            case 16 -> {', '                boolean[] bools = new boolean[len];', '                for(int i = 0; i < len; i ++) bools[i] = read.bool();', '                yield bools;', '            case 17 -> !box ? Groups.unit.getByID(read.i()) : new UnitBox(read.i());', '            case 18 -> {', '                int len = read.s();', '                Vec2[] out = new Vec2[len];', '                for(int i = 0; i < len; i ++) out[i] = new Vec2(read.f(), read.f());', '            case 19 -> new Vec2(read.f(), read.f());', '            case 20 -> Team.all[read.ub()];', '            case 21 -> readInts(read);', '            case 22 -> {', '                Object[] objs = new Object[len];', '                for(int i = 0; i < len; i++){', '                    objs[i] = readObject(read, box, mapper, safe, false);', '                yield objs;', '            case 23 -> content.unitCommand(read.us());', '            default -> throw new IllegalArgumentException("Unknown object type: " + type);', 'public class TypeIO{']
JAVA_METHOD = 'TypeIO.readObject(Reads, boolean, ContentMapper, boolean, boolean)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['TypeIO.readObject(Reads, boolean, ContentMapper, boolean, boolean) Windows Godot proof -- debt in GOAL.md section 5: the N2877 proof runs headless on Linux here and waits for a Windows Godot run.', 'TypeIO.readObject(Reads, boolean, ContentMapper, boolean, boolean) is CLEAN, verified at HEAD 8cc68413: java_method 0-hit in the ledger (exact/shorthand/prefix TypeIO.readObject( checked, overload-aware; N2863 delegates are other signatures), decl+body pair unowned in ledger exact_exprs, registry 0 source_type_io_read_object_full_state symbols (read_objectives is a different stem), GD symbol 0-hit, N2877 free in ledger/git log/GOAL.md/registry. No twin-register needed.', 'Frame F1 (C8-42 SLOT-C3, approved 2026-12-21): frame supplies ordered primitive reads [[kind, value], ...] plus box/mapper_present/safe/allow_arrays; GD consumes in Java order (signed tag 0-23, 15 legacy unit-command consumes one extra byte and yields null, unknown tag IllegalArgumentException) and returns result descriptor + reads_consumed. maxArraySize 1000 when safe else 200 as coded; byte[] cap 40000; Point2[] unguarded; negative lengths NegativeArraySizeException; nested arrays throw before length read; Object[] recurses allowArrays=false; ContentType.all 18 entries, out-of-range ordinal ArrayIndexOutOfBoundsException before id read; lookup results frame-resolved via lookup_present. No Payload branch in this body; no Windows Payload body touched.', 'Exact lines already owned by earlier slices are not re-claimed: byte type = read.b(); (N2654/N2849), return switch(type){ and case 0/1/2/3/10/11 lines shared verbatim with readClientPlanConfig (N2654), plus generic brace lines; duplicate body lines claimed once. The class line is a generic literal shared by many slices -- not a twin (the pair decides).', 'Canonical-only: java_source io/TypeIO.java has no /type/, so no type mirror contract is created for N2877.']


def _merge_combined(existing, own):
    parts = [part for part in (existing or '').split('; ') if part]
    if own not in parts:
        parts.append(own)
    return '; '.join(parts)


def _merge_list(existing, own_items):
    merged = list(existing or [])
    for item in own_items:
        if item not in merged:
            merged.append(item)
    return merged


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'stream': a('Dictionary', BODY, 'Frame input for TypeIO.readObject(Reads, boolean, ContentMapper, boolean, boolean): byte-cursor descriptor with ordered primitive reads [[kind, value], ...] plus box/mapper_present/safe/allow_arrays flags and frame-resolved lookup_present/laccess_count'),
    }
    method_outputs = {
        'result': a('Dictionary', BODY, 'Result of TypeIO.readObject(Reads, boolean, ContentMapper, boolean, boolean): result descriptor dict whose kind names the Java return type plus its fields; null when Java throws.'),
        'reads_consumed': a('int', BODY, 'Result of TypeIO.readObject(Reads, boolean, ContentMapper, boolean, boolean): number of primitive reads consumed, kept partial at throw points.'),
        'throws': a('bool', BODY, 'Result of TypeIO.readObject(Reads, boolean, ContentMapper, boolean, boolean): true when Java throws (unknown tag, nested/invalid array size, negative length, bounds, EOF).'),
        'error': a('String', BODY, 'Result of TypeIO.readObject(Reads, boolean, ContentMapper, boolean, boolean): empty on success, else the Java exception name and message.'),
    }
    return method_inputs, method_outputs


def verify():
    """Check every EXACT_EXPRS line and every input/output
    java_expr appears verbatim in its upstream source, without
    touching any SSOT JSON. Exit 0 when all are present."""
    upstream = {}
    for source in SLICE_SOURCES:
        upstream[source] = (ROOT / 'mindustry-upstream' / source).read_text(encoding='utf-8')
    missing = []
    for expr in EXACT_EXPRS:
        if not any(expr in text for text in upstream.values()):
            missing.append(expr)
    inputs_outputs = definitions()
    total = len(EXACT_EXPRS)
    for keys in inputs_outputs:
        total += len(keys)
        for field, meta in keys.items():
            source = meta['java_source']
            text = (ROOT / 'mindustry-upstream' / source).read_text(encoding='utf-8')
            if meta['java_expr'] not in text:
                missing.append('%s: %s' % (field, meta['java_expr']))
    if missing:
        for expr in missing:
            print('MISSING: %s' % expr)
        print('%d/%d exprs present' % (total - len(missing), total))
        return 1
    print('%d/%d exprs present' % (total, total))
    return 0


def main():
    symbols = {}
    method_inputs, method_outputs = definitions()

    entries = [
        ('N2877', OWNER, 'source_type_io_read_object_full_state', JAVA_FILE, 'mindustry.io.TypeIO', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
    ]
    all_names = []
    for sid, owner, prefix, source, cls, method, inputs, outputs, has_contract, return_type in entries:
        names = []
        for suffix, keys in [('input', inputs), ('result', outputs)]:
            if not keys:
                continue
            name = prefix + '_' + suffix
            for field, meta in keys.items():
                meta['used_by'] = [owner]
                # N2096 symbol naming: schema name + '.' + field.
                symbol = name + '.' + field
                names.append(symbol)
                symbols[symbol] = dict(status='source-backed', godot_owner=owner, godot_symbol=symbol, java_source=meta['java_source'], java_method=method, java_expr=meta['java_expr'], rule=meta['rule'], tests=TESTS, runtime_proof=PROOF)
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed TypeIO.readObject(Reads, boolean, ContentMapper, boolean, boolean) state from TypeIO.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed TypeIO.readObject(Reads, boolean, ContentMapper, boolean, boolean) state from TypeIO.java.'))
        all_names.extend(names)

    # Single-method slice; the merge is idempotent.
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2877', {})
    source_symbols.upsert_source_slice(GODOT, 'N2877', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.io.TypeIO'),
        java_method=_merge_combined(existing.get('java_method', ''), JAVA_METHOD),
        godot_owner=_merge_combined(existing.get('godot_owner', ''), OWNER),
        exact_exprs=_merge_list(existing.get('exact_exprs', []), EXACT_EXPRS),
        source_symbols=_merge_list(existing.get('source_symbols', []), all_names),
        tests=_merge_list(existing.get('tests', []), TESTS),
        runtime_proof=_merge_combined(existing.get('runtime_proof', ''), PROOF),
        deferred_exprs=_merge_list(existing.get('deferred_exprs', []), DEFERRED),
    ))

    source_symbols.upsert_source_symbols(GODOT, symbols)
    source_symbols.write_source_symbol_audit_report(GODOT)
    manifest = json.loads((GODOT / 'src/generated/source_ssot_modules.json').read_text(encoding='utf-8'))
    modules = manifest['modules']
    new_owners = {definition[1] for definition in entries}
    for name, module in modules.items():
        if module.get('canonical_module') == 'api_contracts':
            selected = source_ssot.build_extension_shard(GODOT, name)[module['root_key']]
            if new_owners.intersection(selected):
                optional = module.setdefault('optional_mirror_fields', [])
                if 'return_type' not in optional:
                    optional.append('return_type')
    source_ssot.write_registered_json(GODOT, 'module_manifest', manifest)
    for canonical in ['slice_ledger', 'api_contracts', 'state_schema', 'registry', 'audit_report', 'module_manifest']:
        for name, module in modules.items():
            if module.get('canonical_module') == canonical:
                source_ssot.write_registered_json(GODOT, name, source_ssot.build_extension_shard(GODOT, name))


if __name__ == '__main__':
    if '--verify' in sys.argv:
        sys.exit(verify())
    main()
