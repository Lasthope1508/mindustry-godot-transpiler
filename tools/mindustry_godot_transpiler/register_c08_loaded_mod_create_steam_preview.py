"""Register LoadedMod.createSteamPreview(String) (N2620, bundled).

LoadedMod.createSteamPreview(String) (Mods.java:1390-1392) is one of the
fifteen bundled methods of N2620 (batch C8-28
SLOT-A5, Tier A -- the C8-26 LoadedMod/ModMeta
accessors):
    public Fi createSteamPreview(String id){
        return file.child("preview.png");
on `public static class LoadedMod` (Mods.java:1255).
Frame: the file Fi arrives as its path String.
The id parameter is UNUSED by the Java body, so
it is not a GD parameter at all. The child join
is a plain path append (no trailing-slash or
empty-base edge is pinned -- arc Fi.child would
normalize those, GD concat would not).
GD home: SourceModsState.gd (the Mods family file;
LoadedMod and ModMeta are static inner classes
of Mods, so the whole bundle lives in this one
file) (canonical-only -- the java_source has no
"/type/" segment, nothing mirrors into the type
JSONs).

The slice is CLEAN -- no twin-register: main
thread verified at HEAD 533ad968 (2026-12-08)
that the java_method is 0-hit in the ledger
(whitespace-normalized), the decl+return pair
is 0-hit in every slice's exact_exprs, the
registry has no sibling symbol for this
method and the GD symbol is 0-hit before this
slice.

Bundled-slice note: this script registers ONLY
LoadedMod.createSteamPreview(String). The other fourteen methods of the
bundle have their own register scripts and
merge into the SAME N2620 ledger entry
(combined java_method / godot_owner /
runtime_proof joined with "; ", the
N1800/N2585 precedent); the merge is idempotent
and order preserving, so the scripts run in
bundle order and any single run leaves the
entry coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/mod/Mods.java'
PROOF = '/root/C08LoadedModCreateSteamPreviewProof'
OWNER = 'SourceModsState.source_loaded_mod_create_steam_preview_state'
TESTS = [
    'test_c08_loaded_mod_create_steam_preview_registration',
    'test_all_c08_loaded_mod_create_steam_preview_input_evidence_is_exact',
    'test_loaded_mod_create_steam_preview_state',
    'test_reference_graph_and_actual_c08_loaded_mod_create_steam_preview'
]
# The slice sources the N2620 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear
# verbatim in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/mod/Mods.java',
]
DECL = '        public Fi createSteamPreview(String id){'
FORMULA = '            return file.child("preview.png");'
EXACT_EXPRS = [
    DECL,
    FORMULA,
    '        }',
    '    public static class LoadedMod implements Publishable, Disposable{',
]
JAVA_METHOD = 'LoadedMod.createSteamPreview(String)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'LoadedMod.createSteamPreview(String) Windows Godot proof -- debt in GOAL.md section 5: the N2620 proof runs headless on Linux here and waits for a Windows Godot run.',
    'LoadedMod.createSteamPreview(String) is CLEAN, verified by the main thread (2026-12-08, HEAD 533ad968): java_method 0-hit (whitespace-normalized), the decl+return pair 0-hit in ledger exact_exprs, the registry has no sibling symbol and the GD symbol is 0-hit. No twin-register needed. The closing `        }` and the class line in EXACT_EXPRS are generic literals shared by many slices -- not twins (the pair decides, the N2493 precedent).',
    'Frame (C8-26 SLOT-A10): the LoadedMod.file Fi arrives as its path String; the id parameter is UNUSED by the Java body (Mods.java:1390-1392), so it is not a GD parameter. The child join is a plain "/preview.png" append; trailing-slash and empty-base edges are NOT pinned because arc Fi.child normalizes them while GD concat does not.',
    'No callee is ported by this slice: file.child() is folded into the plain path append by the GD function (the Fi join itself is not modeled).',
    'Bundled-slice note: this script registers ONLY LoadedMod.createSteamPreview(String). The other fourteen methods of the N2620 bundle have their own register scripts and merge into the SAME N2620 ledger entry (combined java_method / godot_owner / runtime_proof joined with "; ", the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.',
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

    method_inputs = {
        'file_path': a('String', FORMULA, 'The LoadedMod.file path the frame read (Mods.java:1391): the mod zip file/folder on disk.'),
    }
    method_outputs = {
        'steam_preview': a('String', FORMULA, 'The Steam workshop preview image path (Mods.java:1390-1392): the mod file path with "/preview.png" appended.'),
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
        ('N2620', OWNER, 'source_loaded_mod_create_steam_preview_state', JAVA_FILE, 'mindustry.mod.Mods.LoadedMod', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed LoadedMod.createSteamPreview(String) state from Mods.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed LoadedMod.createSteamPreview(String) state from Mods.java.'))
        all_names.extend(names)

    # The N2620 ledger entry is shared by the fifteen bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2620', {})
    source_symbols.upsert_source_slice(GODOT, 'N2620', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.mod.Mods.LoadedMod'),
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
