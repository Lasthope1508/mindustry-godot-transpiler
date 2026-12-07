"""Register ContentLoader.getContentMap() (N2607, bundled).

ContentLoader.getContentMap() (ContentLoader.java:218-220) is the
second of the five bundled methods of N2607
(batch C8-26 SLOT-A2, Tier A -- the ContentLoader
+ Content leftovers):
    public Seq<Content>[] getContentMap(){
        return contentMap;
    }
on `public class ContentLoader` (ContentLoader.java:27).
contentMap (ContentLoader.java:29) is a
`Seq<Content>[]` indexed by ContentType.ordinal(),
holding every registered content by type. The
frame carries it as a precomputed flattened
Array (one entry per ContentType, each entry an
Array of content identifiers in id order). Java
returns the reference, not a copy, so the GD
function returns the input Array itself (alias --
mutating it mutates the frame, the N2558 getBy
precedent). One new result symbol: content_map
(Array).

NOT a twin-register: the decl+return pair is
empty -- no slice quotes `public Seq<Content>[]
getContentMap(){` together with this return
(main-thread verified: java_method 0-hit
whitespace-normalized, registry 0
`source_content_loader_get_content_map_*`
symbols before this slice). One slice source
for the method itself:
core/src/mindustry/core/ContentLoader.java.

Bundled-slice note: this script registers ONLY
the ContentLoader getContentMap. The other four
methods (getLastAdded(), bullet(int),
Content.toString(),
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
JAVA_FILE = 'core/src/mindustry/core/ContentLoader.java'
PROOF = '/root/C08ContentLoaderGetContentMapProof'
OWNER = 'SourceContentRegistryRuntimeState.source_content_loader_get_content_map_state'
TESTS = ['test_c08_content_loader_get_content_map_registration', 'test_all_c08_content_loader_get_content_map_input_evidence_is_exact', 'test_content_loader_get_content_map_state', 'test_reference_graph_and_actual_c08_content_loader_get_content_map']
# The slice sources the N2607 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/core/ContentLoader.java',
]
FORMULA = '        return contentMap;'
EXACT_EXPRS = [
    '    public Seq<Content>[] getContentMap(){',
    FORMULA,
    'public class ContentLoader{',
]
JAVA_METHOD = 'ContentLoader.getContentMap()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'ContentLoader.getContentMap() Windows Godot proof -- debt in GOAL.md section 5: the N2607 proof runs headless on Linux here and waits for a Windows Godot run.',
    'ContentLoader.getContentMap() is CLEAN, verified by the main thread (2026-12-07), no twin-register needed: java_method `ContentLoader.getContentMap()` is 0-hit (whitespace-normalized), the decl+return pair (`public Seq<Content>[] getContentMap(){` + `return contentMap;`) is 0-hit in ledger exact_exprs, and the registry has 0 `source_content_loader_get_content_map_*` symbols before this slice. No GD function computes the ContentLoader getContentMap yet.',
    'The other four methods of the N2607 bundle (ContentLoader.getLastAdded(), ContentLoader.bullet(int), Content.toString(), UnlockableContent.displayDescription()) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY the ContentLoader getContentMap.',
    'The frame carries the whole contentMap as a precomputed flattened Array (ContentLoader.java:29, `private Seq<Content>[] contentMap = new Seq[ContentType.all.length];`): one entry per ContentType ordinal, each entry an Array of content identifiers in id order. Java returns the reference, not a copy -- the GD function returns the input Array itself (alias, the N2558 getBy precedent); the proof pins the alias by mutation.',
    'ContentLoader.each(Cons<Content>) (ContentLoader.java:222-226) is NOT ported here: it iterates the map with a live callback, not a pure read.',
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

    get_content_map_inputs = {
        'content_map': a('Array', '    private Seq<Content>[] contentMap = new Seq[ContentType.all.length];', 'The whole contentMap (ContentLoader.java:29, `private Seq<Content>[] contentMap`, indexed by ContentType.ordinal()): the frame carries it as a precomputed flattened Array, one entry per ContentType, each entry an Array of content identifiers in id order.'),
    }
    get_content_map_outputs = {
        'content_map': a('Array', FORMULA, 'The whole contentMap (ContentLoader.java:218-220, `return contentMap;`): the frame Array itself (passthrough alias -- Java returns the reference, not a copy).'),
    }
    return get_content_map_inputs, get_content_map_outputs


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
    get_content_map_inputs, get_content_map_outputs = definitions()

    entries = [
        ('N2607', OWNER, 'source_content_loader_get_content_map_state', JAVA_FILE, 'mindustry.core.ContentLoader', JAVA_METHOD, get_content_map_inputs, get_content_map_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed ContentLoader.getContentMap() state from ContentLoader.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed ContentLoader.getContentMap() state from ContentLoader.java.'))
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
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.core.ContentLoader'),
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
