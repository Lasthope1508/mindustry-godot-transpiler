"""Register Content.toString() (N2607, bundled).

Content.toString() (Content.java:74-76) is the
fourth of the five bundled methods of N2607
(batch C8-26 SLOT-A2, Tier A -- the ContentLoader
+ Content leftovers):
    public String toString(){
        return getContentType().name() + "#" + id;
    }
on `public abstract class Content implements
Comparable<Content>` (Content.java:12). The frame
carries the enum type name -- Enum.name()
returns the BARE constant name, WITHOUT the
ContentType. prefix -- and the short id as a
real int (Java promotes short to int; GD int is
64-bit, no wrap). One new result symbol:
to_string (String).

NOT a twin-register: the decl `public String
toString(){` is shared with 11 other slices,
but the decl+return PAIR is empty -- no slice
quotes the decl together with `return
getContentType().name() + "#" + id;` (main-thread
verified: java_method 0-hit whitespace-normalized,
registry 0 `source_content_to_string_*` symbols
before this slice; the N2493 decl-share
precedent). This is the BASE toString of the
Content hierarchy -- Item/Liquid/StatusEffect
override it with `return localizedName;`
(N2584) and MappableContent.toString() is
twin-pending (N1784) and is NOT ported here.
One slice source for the method itself:
core/src/mindustry/ctype/Content.java.

Bundled-slice note: this script registers ONLY
the Content toString. The other four methods
(getLastAdded(), getContentMap(), bullet(int),
UnlockableContent.displayDescription()) have
their own register scripts and merge into the
SAME N2607 ledger entry (combined java_method /
godot_owner / runtime_proof joined with "; ",
the N1800/N2585 precedent); the merge is
idempotent and order preserving, so the
scripts run in bundle order and any single
run leaves the entry coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/ctype/Content.java'
PROOF = '/root/C08ContentToStringProof'
OWNER = 'SourceContentRegistryRuntimeState.source_content_to_string_state'
TESTS = ['test_c08_content_to_string_registration', 'test_all_c08_content_to_string_input_evidence_is_exact', 'test_content_to_string_state', 'test_reference_graph_and_actual_c08_content_to_string']
# The slice sources the N2607 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/ctype/Content.java',
]
FORMULA = '        return getContentType().name() + "#" + id;'
EXACT_EXPRS = [
    '    public String toString(){',
    FORMULA,
    'public abstract class Content implements Comparable<Content>{',
]
JAVA_METHOD = 'Content.toString()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'Content.toString() Windows Godot proof -- debt in GOAL.md section 5: the N2607 proof runs headless on Linux here and waits for a Windows Godot run.',
    'Content.toString() is CLEAN, verified by the main thread (2026-12-07), no twin-register needed: java_method `Content.toString()` is 0-hit (whitespace-normalized), the decl+return pair (`public String toString(){` + `return getContentType().name() + "#" + id;`) is 0-hit in ledger exact_exprs, and the registry has 0 `source_content_to_string_*` symbols before this slice. The shared decl alone is NOT a twin (the N2493 decl-share precedent).',
    'The other four methods of the N2607 bundle (ContentLoader.getLastAdded(), ContentLoader.getContentMap(), ContentLoader.bullet(int), UnlockableContent.displayDescription()) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY the Content toString.',
    'The enum name is the BARE constant name (Content.java:74-76, `getContentType().name()` -- Enum.name() never carries the ContentType. prefix), and the short id (Content.java:14, `public short id;`) prints as a plain int -- the GD function concatenates `content_type_name + "#" + str(id)` and the proof pins "item#5", never "ContentType.item#5".',
    'MappableContent.toString() is NOT ported here: it is a twin of N1784 (twin-pending, no twin-register approval) -- only the name is ever passed in as a frame input elsewhere, never the MappableContent toString itself.',
]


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

    to_string_inputs = {
        'content_type_name': a('String', '    public abstract ContentType getContentType();', 'The bare enum constant name (Content.java:29, `public abstract ContentType getContentType();` -- Enum.name() returns the constant name WITHOUT the ContentType. prefix, e.g. "item", never "ContentType.item").'),
        'id': a('int', '    public short id;', 'The content id (Content.java:14, `public short id;`): Java promotes short to int when concatenating, so the frame carries it as a real int (TYPE_INT).'),
    }
    to_string_outputs = {
        'to_string': a('String', FORMULA, 'The "type#id" string (Content.java:74-76, `return getContentType().name() + "#" + id;`): the bare type name, "#", then the plain decimal id.'),
    }
    return to_string_inputs, to_string_outputs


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
    to_string_inputs, to_string_outputs = definitions()

    entries = [
        ('N2607', OWNER, 'source_content_to_string_state', JAVA_FILE, 'mindustry.ctype.Content', JAVA_METHOD, to_string_inputs, to_string_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Content.toString() state from Content.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Content.toString() state from Content.java.'))
        all_names.extend(names)

    # The N2607 ledger entry is shared by the five bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2607', {})
    source_symbols.upsert_source_slice(GODOT, 'N2607', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.ctype.Content'),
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
