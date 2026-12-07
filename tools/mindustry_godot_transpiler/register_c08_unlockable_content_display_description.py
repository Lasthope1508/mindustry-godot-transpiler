"""Register UnlockableContent.displayDescription() (N2607, bundled).

UnlockableContent.displayDescription()
(UnlockableContent.java:140-142) is the fifth
of the five bundled methods of N2607 (batch
C8-26 SLOT-A2, Tier A -- the ContentLoader +
Content leftovers):
    public String displayDescription(){
        return minfo.mod == null ? description : description + "\n" + Core.bundle.format("mod.display", minfo.mod.meta.displayName);
    }
on `public abstract class UnlockableContent
extends MappableContent` (UnlockableContent.java:25).
The frame carries the description
(UnlockableContent.java:31, `public @Nullable
String description, details, credit;`), whether
a mod loaded this content (minfo.mod != null --
minfo is the ModContentInfo at Content.java:15,
its `mod` field @Nullable), and the mod suffix
-- "\n" + Core.bundle.format("mod.display",
minfo.mod.meta.displayName) -- PRECOMPUTED
(the bundle lookup is not modeled). One new
result symbol: display_description (String).

NOT a twin-register: the decl+return pair is
empty -- no slice quotes `public String
displayDescription(){` together with this
return (main-thread verified: java_method
0-hit whitespace-normalized, registry 0
`source_unlockable_content_display_description_*`
symbols before this slice). One slice source
for the method itself:
core/src/mindustry/ctype/UnlockableContent.java.

Bundled-slice note: this script registers ONLY
the UnlockableContent displayDescription. The
other four methods (getLastAdded(),
getContentMap(), bullet(int),
Content.toString()) have their own register
scripts and merge into the SAME N2607 ledger
entry (combined java_method / godot_owner /
runtime_proof joined with "; ", the
N1800/N2585 precedent); the merge is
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
JAVA_FILE = 'core/src/mindustry/ctype/UnlockableContent.java'
PROOF = '/root/C08UnlockableContentDisplayDescriptionProof'
OWNER = 'SourceContentRegistryRuntimeState.source_unlockable_content_display_description_state'
TESTS = ['test_c08_unlockable_content_display_description_registration', 'test_all_c08_unlockable_content_display_description_input_evidence_is_exact', 'test_unlockable_content_display_description_state', 'test_reference_graph_and_actual_c08_unlockable_content_display_description']
# The slice sources the N2607 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/ctype/UnlockableContent.java',
]
FORMULA = '        return minfo.mod == null ? description : description + "\\n" + Core.bundle.format("mod.display", minfo.mod.meta.displayName);'
EXACT_EXPRS = [
    '    public String displayDescription(){',
    FORMULA,
    'public abstract class UnlockableContent extends MappableContent{',
]
JAVA_METHOD = 'UnlockableContent.displayDescription()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'UnlockableContent.displayDescription() Windows Godot proof -- debt in GOAL.md section 5: the N2607 proof runs headless on Linux here and waits for a Windows Godot run.',
    'UnlockableContent.displayDescription() is CLEAN, verified by the main thread (2026-12-07), no twin-register needed: java_method `UnlockableContent.displayDescription()` is 0-hit (whitespace-normalized), the decl+return pair (`public String displayDescription(){` + the ternary return) is 0-hit in ledger exact_exprs, and the registry has 0 `source_unlockable_content_display_description_*` symbols before this slice. No GD function computes the UnlockableContent displayDescription yet.',
    'The other four methods of the N2607 bundle (ContentLoader.getLastAdded(), ContentLoader.getContentMap(), ContentLoader.bullet(int), Content.toString()) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY the UnlockableContent displayDescription.',
    'The mod suffix is PRECOMPUTED: the frame carries mod_suffix = "\\n" + Core.bundle.format("mod.display", minfo.mod.meta.displayName) already computed (UnlockableContent.java:141) -- the bundle lookup is NOT modeled here. The GD function returns the bare description when mod_present is false and appends mod_suffix when true; a suffix passed with mod_present false is ignored.',
    'UnlockableContent.getLogicId() (UnlockableContent.java:136-138) is NOT ported here: it calls logicVars.lookupLogicId (live logic state), not a pure read.',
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

    display_description_inputs = {
        'description': a('String', '    public @Nullable String description, details, credit;', 'The localized description (UnlockableContent.java:31, `public @Nullable String description, details, credit;`): the frame carries the description text itself; the proof drives non-null descriptions only.'),
        'mod_present': a('bool', FORMULA, 'Whether a mod loaded this content (UnlockableContent.java:141, the `minfo.mod == null` test -- minfo is the ModContentInfo at Content.java:15, its `mod` field @Nullable): false means base-game content, true means mod content.'),
        'mod_suffix': a('String', FORMULA, 'The precomputed mod suffix (UnlockableContent.java:141): "\\n" + Core.bundle.format("mod.display", minfo.mod.meta.displayName) -- the bundle lookup is NOT modeled, the frame carries the suffix already computed; ignored when mod_present is false.'),
    }
    display_description_outputs = {
        'display_description': a('String', FORMULA, 'The display description (UnlockableContent.java:140-142): the bare description for base-game content, or description + mod_suffix for mod content.'),
    }
    return display_description_inputs, display_description_outputs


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
    display_description_inputs, display_description_outputs = definitions()

    entries = [
        ('N2607', OWNER, 'source_unlockable_content_display_description_state', JAVA_FILE, 'mindustry.ctype.UnlockableContent', JAVA_METHOD, display_description_inputs, display_description_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed UnlockableContent.displayDescription() state from UnlockableContent.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed UnlockableContent.displayDescription() state from UnlockableContent.java.'))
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
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.ctype.UnlockableContent'),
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
