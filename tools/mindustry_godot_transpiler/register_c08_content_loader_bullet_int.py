"""Register ContentLoader.bullet(int) (N2607, bundled).

ContentLoader.bullet(int) (ContentLoader.java:324-326) is the
third of the five bundled methods of N2607
(batch C8-26 SLOT-A2, Tier A -- the ContentLoader
+ Content leftovers):
    public BulletType bullet(int id){
        return getByID(ContentType.bullet, id);
    }
on `public class ContentLoader` (ContentLoader.java:27).
A pure delegate into getByID (N2551, already
pushed, GD source_content_loader_get_by_id_state
at SourceContentRegistryRuntimeState.gd) with the
type fixed to ContentType.bullet (ordinal 3,
ctype/ContentType.java declares item=0, block=1,
mech_UNUSED=2, bullet=3 -- the fourth declared
constant). NO logic is copied: the mapper
activation triple-condition, the fallback to
contentMap[3][0] (default ID 0) and the
negative-id null all live in the callee (N2551).
If the callee changes, this delegate follows it
with no edit of its own -- the N2552 precedent
(Version.isAtLeast(String) delegating into
N2548). The `_int` suffix follows the getByID
delegate family (block(int) N2559, liquid(int)
N2562): there is no bullet(String) overload,
but the suffix keeps the family uniform.

The slice is CLEAN -- no twin-register: the
signature `ContentLoader.bullet(int)` is 0-hit
in the ledger, the body line `return
getByID(ContentType.bullet, id);` is 0-hit in
every slice's exact_exprs, the registry key
`content_loader_bullet` is 0-hit, the GD
symbol is 0-hit, and no slice's deferred_exprs
reserves this method. The closing `    }` in
EXACT_EXPRS is a generic literal shared by
many slices (precedent: N2548/N2549/N2550/
N2551/N2558 all carry it) -- not a twin. One
slice source: ContentLoader.java. This slice is
the next proof of the delegate-into-ported-
callee pattern for the utility family --
block(int), liquid(int), unit(int) already
follow the same shape.

Bundled-slice note: this script registers ONLY
the ContentLoader bullet(int). The other four
methods (getLastAdded(), getContentMap(),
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
CONTENT_LOADER = 'core/src/mindustry/core/ContentLoader.java'
PROOF = '/root/C08ContentLoaderBulletIntProof'
BULLET_INT_OWNER = 'SourceContentRegistryRuntimeState.source_content_loader_bullet_int_state'
TESTS = ['test_c08_content_loader_bullet_int_registration', 'test_all_c08_content_loader_bullet_int_input_evidence_is_exact', 'test_content_loader_bullet_int_state', 'test_reference_graph_and_actual_c08_content_loader_bullet_int']
# The slice source the N2607 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear
# verbatim in this file.
SLICE_SOURCES = [
    'core/src/mindustry/core/ContentLoader.java',
]
EXACT_EXPRS = [
    '    public BulletType bullet(int id){',
    '        return getByID(ContentType.bullet, id);',
    '    }',
]
JAVA_METHOD = 'ContentLoader.bullet(int)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'Pure delegate into N2551 (ContentLoader.java:325): `return getByID(ContentType.bullet, id);` -- NO logic is copied into this slice. The mapper activation triple-condition, the fallback to contentMap[3][0] (default ID 0) and the negative-id null all live in source_content_loader_get_by_id_state (N2551, SourceContentRegistryRuntimeState.gd). If the callee changes, this delegate follows it with no edit of its own.',
    'Type fixed to ContentType.bullet, ordinal 3 (ContentLoader.java:325, `getByID(ContentType.bullet, id)`; ctype/ContentType.java declares item=0, block=1, mech_UNUSED=2, bullet=3 -- the fourth declared constant): the GD function passes the literal 3 to the callee, never a type parameter. The proof pins that id 0 resolves to the first BULLET ("standard-bullet"), not the first item ("copper").',
    'Id semantics are inherited whole from the callee N2551 (ContentLoader.java:242-259): normal branch -- id < 0 or id >= size returns null; mapper branch (temporaryMapper != null AND its per-type entry != null AND length != 0) -- id < 0 returns null, an id past the mapped length OR a null mapped element returns contentMap[bullet][0] (default ID 0), NOT null. This slice adds no branch of its own; the proof drives the delegate through every callee branch.',
    'No modContentNameMap fallback (unlike getByName, N2554): bullet(int) goes through getByID, which never consults the legacy-name table -- a legacy bullet name has no meaning here, only the numeric id matters. The proof drives ids only, never names.',
    'ContentLoader.bullet(int) Windows Godot proof -- debt in GOAL.md section 5: the N2607 proof runs headless on Linux here and waits for a Windows Godot run.',
]

DELEGATE_CALL = '        return getByID(ContentType.bullet, id);'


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
    def a(typ, expr, rule, source=CONTENT_LOADER, **extra):
        return backed(typ, source, expr, rule, **extra)

    bullet_int_inputs = {
        'id': a('int', '    public BulletType bullet(int id){', 'The bullet id to look up (ContentLoader.java:324, the parameter `id` of bullet(int), passed through untouched to the callee N2551 as its `id` argument; the callee returns null for id < 0 or id >= size in the normal branch).'),
        'content_map': a('Array', DELEGATE_CALL, 'The full contentMap (ContentLoader.java:29, `private Seq<Content>[] contentMap`, indexed by ContentType.ordinal()); the callee N2551 reads contentMap[3] (the bullet Seq, each entry an Array of bullet identifiers in id order) and its element [0] as the default -- passed through untouched by this delegate.'),
        'temporary_mapper': a('Array', DELEGATE_CALL, 'The temporaryMapper (ContentLoader.java:31, `private MappableContent[][] temporaryMapper`, held only while a data patcher maps ids); the callee N2551 reads temporaryMapper[3] when the triple condition holds -- null, a null per-type entry, or an empty per-type entry all fall through to the normal branch -- passed through untouched by this delegate.'),
    }
    bullet_int_outputs = {
        'content': a('Variant', DELEGATE_CALL, 'The BulletType for the id (ContentLoader.java:325, the BulletType returned by the delegate call to getByID(ContentType.bullet, id); the callee returns the element itself (passthrough) in the normal and mapper branches, contentMap[3][0] on a mapper fallback, or null for an invalid id).'),
    }
    return bullet_int_inputs, bullet_int_outputs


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
    bullet_int_inputs, bullet_int_outputs = definitions()

    entries = [
        ('N2607', BULLET_INT_OWNER, 'source_content_loader_bullet_int_state', CONTENT_LOADER, 'mindustry.core.ContentLoader', JAVA_METHOD, bullet_int_inputs, bullet_int_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed ContentLoader.bullet(int) state from ContentLoader.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed ContentLoader.bullet(int) state from ContentLoader.java.'))
        all_names.extend(names)

    # The N2607 ledger entry is shared by the five bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2607', {})
    source_symbols.upsert_source_slice(GODOT, 'N2607', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), CONTENT_LOADER),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.core.ContentLoader'),
        java_method=_merge_combined(existing.get('java_method', ''), JAVA_METHOD),
        godot_owner=_merge_combined(existing.get('godot_owner', ''), BULLET_INT_OWNER),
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
