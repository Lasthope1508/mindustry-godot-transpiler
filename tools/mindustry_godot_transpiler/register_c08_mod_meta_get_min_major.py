"""Register ModMeta.getMinMajor() (N2627, bundled).

ModMeta.getMinMajor() (Mods.java:1466-1470) is the fifth
of the six bundled methods of N2627 (batch C8-30, C8-28
SLOT-B6, Tier B, draft section 2 -- the whole
mixed-singles bundle bundles into 1 slice number: same
frame style, mirror java_source; N2627 ports Sector.name
+ Planet.getLastSector + World.getQuadBounds +
PayloadSeq.contains(Seq) + ModMeta.getMinMajor +
ModListing.toString):
    public int getMinMajor(){
        String ver = minGameVersion == null ? "0" : minGameVersion;
        int dot = ver.indexOf(".");
        return dot != -1 ? Strings.parseInt(ver.substring(0, dot), 0) : Strings.parseInt(ver, 0);
    }
on `public static class ModMeta` (Mods.java:1420). The
frame carries minGameVersion as-is (null or String). The
trap: arc Strings.parseInt returns the default 0 for ANY
string that is not a pure integer (with an optional
sign), while GD to_int() reads a numeric prefix ("12a"
-> 12) -- the GD port validates the whole head with
is_valid_int() first.

Bundled-slice note: this script registers ONLY
the ModMeta getMinMajor. The other five methods
have their own register scripts and merge into the
SAME N2627 ledger entry (combined java_method /
godot_owner / runtime_proof joined with "; ", the
N1800/N1999 precedent); the merge is idempotent
and order preserving, so the scripts run in draft
order and any single run leaves the entry
coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
MODS = 'core/src/mindustry/mod/Mods.java'
PROOF = '/root/C08ModMetaGetMinMajorProof'
SOURCE_MOD_META_GET_MIN_MAJOR_STATE_OWNER = 'SourceModsState.source_mod_meta_get_min_major_state'
TESTS = ['test_c08_mod_meta_get_min_major_registration', 'test_all_c08_mod_meta_get_min_major_input_evidence_is_exact', 'test_mod_meta_get_min_major_state', 'test_reference_graph_and_actual_c08_mod_meta_get_min_major']
# The slice sources the N2627 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/mod/Mods.java',
]
FORMULA = '            return dot != -1 ? Strings.parseInt(ver.substring(0, dot), 0) : Strings.parseInt(ver, 0);'
EXACT_EXPRS = [
    '        public int getMinMajor(){',
    '            String ver = minGameVersion == null ? "0" : minGameVersion;',
    '            int dot = ver.indexOf(".");',
    FORMULA,
    '    public static class ModMeta{',
]
JAVA_METHOD = 'ModMeta.getMinMajor()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'ModMeta.getMinMajor() Windows Godot proof -- debt in GOAL.md section 5: the N2627 proof runs headless on Linux here and waits for a Windows Godot run.',
    'ModMeta.getMinMajor() is CLEAN, verified by the main thread (2026-12-08), no twin-register needed: java_method `ModMeta.getMinMajor()` is 0-hit (whitespace-normalized), the decl+return pairs are 0-hit in ledger exact_exprs, and the registry has 0 `source_mod_meta_get_min_major_state` symbols before this slice. No GD function computes a mod min major yet.',
    'The other five N2627 methods (Sector.name(), Planet.getLastSector(), World.getQuadBounds(Rect), PayloadSeq.contains(Seq), ModListing.toString()) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY the ModMeta getMinMajor.',
    'arc Strings.parseInt returns the default 0 for ANY string that is not a pure integer (with an optional sign); GD to_int() reads a numeric prefix ("12a" -> 12), so the GD port validates the whole head with is_valid_int() first -- is_valid_int() was checked against arc Strings.parseInt (arc-core Strings.java:506-515) in a headless Godot run: it accepts an optional sign and digits only, and rejects "", "abc", "12a", "8.1" and " 8" exactly like arc. The head is the part before the first dot, or the whole version when there is no dot. Out of frame: a head that overflows the 32-bit arc int (arc returns 0) but fits a 64-bit GD int -- version majors never reach that size.',
    'LoadedMod.getMinMajor() was ported in N2620 as a delegate taking the precomputed min_major as its frame input -- this slice ports the ModMeta computation that produces it.',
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
    def a(typ, expr, rule, source=MODS, **extra):
        return backed(typ, source, expr, rule, **extra)

    mod_meta_get_min_major_inputs = {
        'min_game_version': a('Variant', '        public String minGameVersion = "0";', 'The minimum game version (Mods.java:1426, `public String minGameVersion = "0";`): the version String, or null when unset -- Variant because it may be null.'),
    }
    mod_meta_get_min_major_outputs = {
        'min_major': a('int', FORMULA, 'The major version number (Mods.java:1466-1470, `return dot != -1 ? Strings.parseInt(ver.substring(0, dot), 0) : Strings.parseInt(ver, 0);`): the integer before the first dot, or 0 when the head is not a pure integer -- a real int (TYPE_INT).'),
    }
    return mod_meta_get_min_major_inputs, mod_meta_get_min_major_outputs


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
    mod_meta_get_min_major_inputs, mod_meta_get_min_major_outputs = definitions()

    entries = [
        ('N2627', SOURCE_MOD_META_GET_MIN_MAJOR_STATE_OWNER, 'source_mod_meta_get_min_major_state', MODS, 'mindustry.mod.Mods.ModMeta', JAVA_METHOD, mod_meta_get_min_major_inputs, mod_meta_get_min_major_outputs, True, 'Dictionary'),
    ]
    all_names = []
    for sid, owner, prefix, source, cls, method, inputs, outputs, has_contract, return_type in entries:
        names = []
        for suffix, keys in [('input', inputs), ('result', outputs)]:
            # Zero params: skip the input schema entirely (the
            # N2486/N2422 precedent) -- an empty keys object fails
            # state-schema validation.
            if not keys:
                continue
            name = prefix + '_' + suffix
            for field, meta in keys.items():
                meta['used_by'] = [owner]
                # N2096 symbol naming: schema name + '.' + field.
                symbol = name + '.' + field
                names.append(symbol)
                symbols[symbol] = dict(status='source-backed', godot_owner=owner, godot_symbol=symbol, java_source=meta['java_source'], java_method=method, java_expr=meta['java_expr'], rule=meta['rule'], tests=TESTS, runtime_proof=PROOF)
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed ModMeta.getMinMajor() state from Mods.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed ModMeta.getMinMajor() state from Mods.java.'))
        all_names.extend(names)

    # The N2627 ledger entry is shared by the six bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2627', {})
    source_symbols.upsert_source_slice(GODOT, 'N2627', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), MODS),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.mod.Mods.ModMeta'),
        java_method=_merge_combined(existing.get('java_method', ''), JAVA_METHOD),
        godot_owner=_merge_combined(existing.get('godot_owner', ''), SOURCE_MOD_META_GET_MIN_MAJOR_STATE_OWNER),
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
