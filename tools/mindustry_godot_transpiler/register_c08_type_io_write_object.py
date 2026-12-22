"""Register TypeIO.writeObject(Writes, Object) (N2876).

C8-42 SLOT-C3 part 1/2, Tier C, canonical-only
(TypeIO lives in io/, nothing mirrors into the
type JSONs). readObject full is the next slice.

FRAME F1: the TypeIO write-frame (op-list
descriptor [[kind, value], ...], kind
b/s/i/l/f/d/bool/str/bytes) was approved by the
main thread on 2026-12-12 for TypeIO write slots
and consumed by N2711-N2714/N2731; the frame/twin
approval of 2026-12-21 covers this C8-42 slot.
The frame supplies an object descriptor dict
whose "kind" names the Java runtime type plus
its fields; GD returns the ordered narrowed
write ops of the instanceof dispatch (tags 0-23,
15 unused, Bullet/Seq written as null), with
Java narrowing replicated via wrapi/float32.
Array guards throw ArcRuntimeException before
any op; null elements / null TechNode content
throw NullPointerException mid-stream with
partial ops; Object[] recurses and a nested
throw keeps ops already written; unknown types
throw IllegalArgumentException. No Payload
branch exists in this method body, so no
Windows-line Payload body is touched.

NOT a twin-register: java_method
`TypeIO.writeObject(Writes, Object)` is 0-hit in
the ledger (exact/shorthand/prefix checked),
the decl+body pair is unowned in ledger
exact_exprs, registry/GD symbol
`source_type_io_write_object_state` 0-hit
(stem boundary: write_objectives is a different
stem) at HEAD de79bfdd. A few generic body
lines are already exact_exprs of earlier slices
(write.i(i); N2712, writeString(write, s);
N2731, write.b(9); N2714, the Vec2 write.f
lines N2712, braces/else) and are NOT
re-claimed here; duplicate lines inside the
body are claimed once.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/io/TypeIO.java'
PROOF = '/root/C08TypeIOWriteObjectProof'
OWNER = 'SourceTypeIOState.source_type_io_write_object_state'
TESTS = ['test_c08_type_io_write_object_registration', 'test_all_c08_type_io_write_object_input_evidence_is_exact', 'test_type_io_write_object_state', 'test_reference_graph_and_actual_c08_type_io_write_object']
SLICE_SOURCES = ['core/src/mindustry/io/TypeIO.java']
DECL = '    public static void writeObject(Writes write, Object object){'
BODY = '        if(object == null){'
EXACT_EXPRS = ['    public static void writeObject(Writes write, Object object){', '        if(object == null){', '            write.b((byte)0);', '        }else if(object instanceof Integer i){', '            write.b((byte)1);', '        }else if(object instanceof Long l){', '            write.b((byte)2);', '            write.l(l);', '        }else if(object instanceof Float f){', '            write.b((byte)3);', '            write.f(f);', '        }else if(object instanceof String s){', '            write.b((byte)4);', '        }else if(object instanceof Content map){', '            write.b((byte)5);', '            write.b((byte)map.getContentType().ordinal());', '            write.s(map.id);', '        }else if(object instanceof IntSeq arr){', '            if(arr.size > maxArraySize) throw new ArcRuntimeException("Array size too large: " + arr.size);', '            write.b((byte)6);', '            write.s((short)arr.size);', '            for(int i = 0; i < arr.size; i++){', '                write.i(arr.items[i]);', '        }else if(object instanceof Point2 p){', '            write.b((byte)7);', '            write.i(p.x);', '            write.i(p.y);', '        }else if(object instanceof Point2[] p){', "            //255 is the limit here, because it's a byte for some reason", '            if(p.length > 255) throw new ArcRuntimeException("Array size too large: " + p.length);', '            write.b((byte)8);', '            write.b(p.length);', '            for(Point2 point2 : p){', '                write.i(point2.pack());', '        }else if(object instanceof TechNode map){', '            write.b((byte)map.content.getContentType().ordinal());', '            write.s(map.content.id);', '        }else if(object instanceof Boolean b){', '            write.b((byte)10);', '            write.bool(b);', '        }else if(object instanceof Double d){', '            write.b((byte)11);', '            write.d(d);', '        }else if(object instanceof Building b){', '            write.b(12);', '            write.i(b.pos());', '        }else if(object instanceof BuildingBox b){', '            write.i(b.pos);', '        }else if(object instanceof LAccess l){', '            write.b((byte)13);', '            write.s(l.ordinal());', '        }else if(object instanceof byte[] b){', '            if(b.length > maxByteArraySize) throw new ArcRuntimeException("Array size too large: " + b.length);', '            write.b((byte)14);', '            write.i(b.length);', '            write.b(b);', '        }else if(object instanceof boolean[] b){', '            if(b.length > maxArraySize) throw new ArcRuntimeException("Array size too large: " + b.length);', '            write.b(16);', '            for(boolean bool : b){', '                write.bool(bool);', '        }else if(object instanceof Unit u){', '            write.b(17);', '            write.i(u.id);', '        }else if(object instanceof UnitBox u){', '        }else if(object instanceof Vec2[] vecs){', '            if(vecs.length > maxArraySize) throw new ArcRuntimeException("Array size too large: " + vecs.length);', '            write.b(18);', '            write.s(vecs.length);', '            for(Vec2 v : vecs){', '                write.f(v.x);', '                write.f(v.y);', '        }else if(object instanceof Vec2 v){', '            write.b((byte)19);', '        }else if(object instanceof Team t){', '            write.b((byte)20);', '            write.b(t.id);', '        }else if(object instanceof int[] i){', '            if(i.length > maxArraySize) throw new ArcRuntimeException("Array size too large: " + i.length);', '            write.b((byte)21);', '            writeInts(write, i);', '        }else if(object instanceof Object[] objs){', '            if(objs.length > maxArraySize) throw new ArcRuntimeException("Array size too large: " + objs.length);', '            write.b((byte)22);', '            write.i(objs.length);', '            for(Object obj : objs){', '                writeObject(write, obj);', '        }else if(object instanceof UnitCommand command){', '            write.b(23);', '            write.s(command.id);', '        }else if(object instanceof Bullet b || object instanceof Seq<?> s){ //write bullets as null', '            throw new IllegalArgumentException("Unknown object type: " + object.getClass());', 'public class TypeIO{']
JAVA_METHOD = 'TypeIO.writeObject(Writes, Object)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['TypeIO.writeObject(Writes, Object) Windows Godot proof -- debt in GOAL.md section 5: the N2876 proof runs headless on Linux here and waits for a Windows Godot run.', 'TypeIO.writeObject(Writes, Object) is CLEAN, verified at HEAD de79bfdd: java_method 0-hit in the ledger (exact/shorthand/prefix TypeIO.writeObject( checked), decl+body pair unowned in ledger exact_exprs, registry 0 source_type_io_write_object_state symbols (write_objectives is a different stem), GD symbol 0-hit, N2876 free in ledger/git log/GOAL.md/registry. No twin-register needed.', 'Frame F1 (C8-42 SLOT-C3, approved 2026-12-21; write-frame op-list approved 2026-12-12, N2711-N2714/N2731 precedent): frame supplies an object descriptor dict (kind + fields); GD returns ordered [[kind, narrowed_value], ...] ops of the instanceof dispatch tags 0-23 (15 unused, Bullet/Seq as null tag 0), Java narrowing via wrapi/float32, string/int[] delegate to writeString/writeInts ops. Array guards (1000 / Point2[] 255 / byte[] 40000) throw ArcRuntimeException before any op; null element or null TechNode content throws NullPointerException mid-stream with partial ops; Object[] recurses, nested throw keeps written ops; unknown type throws IllegalArgumentException with the class name. No Payload branch in this body; no Windows Payload body touched.', 'Exact lines already owned by earlier slices are not re-claimed: write.i(i); (N2712), writeString(write, s); (N2731), write.b(9); (N2714), Vec2-branch write.f(v.x);/write.f(v.y); (N2712), plus generic brace/else lines; duplicate body lines claimed once. The class line is a generic literal shared by many slices -- not a twin (the pair decides).', 'Canonical-only: java_source io/TypeIO.java has no /type/, so no type mirror contract is created for N2876.']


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
        'object': a('Dictionary', BODY, 'Frame input for TypeIO.writeObject(Writes, Object): precomputed object descriptor dict (kind naming the Java runtime type plus its fields) the Java body dispatches on'),
    }
    method_outputs = {
        'ops': a('Array', BODY, 'Result of TypeIO.writeObject(Writes, Object): ordered op-list descriptor [[kind, narrowed_value], ...] (kind b/s/i/l/f/d/bool/str/bytes) of the write ops Java performs.'),
        'throws': a('bool', BODY, 'Result of TypeIO.writeObject(Writes, Object): true when Java throws (array guard, null element/content, unknown type), with partial ops kept for mid-stream throws.'),
        'error': a('String', BODY, 'Result of TypeIO.writeObject(Writes, Object): empty on success, else the Java exception name and message.'),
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
        ('N2876', OWNER, 'source_type_io_write_object_state', JAVA_FILE, 'mindustry.io.TypeIO', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed TypeIO.writeObject(Writes, Object) state from TypeIO.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed TypeIO.writeObject(Writes, Object) state from TypeIO.java.'))
        all_names.extend(names)

    # Single-method slice; the merge is idempotent.
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2876', {})
    source_symbols.upsert_source_slice(GODOT, 'N2876', dict(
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
