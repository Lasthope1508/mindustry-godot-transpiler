"""Register GenerateFilter.icon() (N2667, bundled).

GenerateFilter.icon() (GenerateFilter.java:87-88) is one of the ten bundled
methods of N2667 (batch C8-38, C8-31 SLOT-A1, Tier A, canonical-only):
    public char icon(){
        return \'\\0\';
    }
on `public abstract class GenerateFilter implements Cloneable, Serializable{` (GenerateFilter.java). The base icon is the \'\\0\' sentinel (no icon): the only consumer (MapGenerateDialog.java:349) renders it as the empty string (`icon == \'\\0\' ? "" : icon + " "). GD returns the empty String -- Godot replaces a NUL char with U+FFFD (verified live 2026-12-10: char(0) reads back as code 65533), so the sentinel must NOT travel as char(0).
It takes no params, so no input schema is upserted (the N2486/N2422
zero-param contract precedent: `source_generate_filter_icon_state_result` exists
with no `_input` schema). One new result symbol: icon.

NOT a twin-register: the decl line `public char icon(){` is identical
across all 17 icon() methods, so the decl+return pair is the twin
test (draft C8-31 section 2 trap) -- this method return line
`return \'\\0\';` is 0-hit in ledger exact_exprs (main-thread
verified at HEAD 86dc432a), and the class line is decl-share with
N2591/N2592/N2613, not a body twin. One slice source for the method itself:
core/src/mindustry/maps/filters/GenerateFilter.java.

Bundled-slice note: this script registers ONLY the GenerateFilter icon.
The other nine methods (Blend, Clear, CoreSpawn, Distort, EnemySpawn,
Generate, Logic, Median, Mirror, Noise icon()) have their own register
scripts and merge into the SAME N2667 ledger entry (combined
java_method / godot_owner / runtime_proof joined with "; ", the
N1800/N1999 precedent); the merge is idempotent and order preserving,
so the scripts run in draft order and any single run leaves the entry
coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/maps/filters/GenerateFilter.java'
PROOF = '/root/C08GenerateFilterIconProof'
OWNER = 'SourceGenerateFilterState.source_generate_filter_icon_state'
TESTS = ['test_c08_generate_filter_icon_registration', 'test_all_c08_generate_filter_icon_input_evidence_is_exact', 'test_generate_filter_icon_state', 'test_reference_graph_and_actual_c08_generate_filter_icon']
# The 1 slice source the N2667 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear
# verbatim in this file.
SLICE_SOURCES = [
    'core/src/mindustry/maps/filters/GenerateFilter.java',
]
FORMULA = '        return \'\\0\';'
EXACT_EXPRS = [
    '    public char icon(){',
    FORMULA,
    'public abstract class GenerateFilter implements Cloneable, Serializable{',
]
JAVA_METHOD = 'GenerateFilter.icon()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'GenerateFilter.icon() Windows Godot proof -- debt in GOAL.md section 5: the N2667 proof runs headless on Linux here and waits for a Windows Godot run.',
    'GenerateFilter.icon() is CLEAN, verified by the main thread (2026-12-10, HEAD 86dc432a): java_method `GenerateFilter.icon()` is 0-hit, the decl line `public char icon(){` is identical across all 17 icon() methods so the decl+return pair is the twin test (draft C8-31 section 2 trap) -- this method return line `return \'\\0\';` is 0-hit in ledger exact_exprs, the class line is decl-share with N2591/N2592/N2613, not a body twin, and the registry has 0 `generate_filter_icon` symbols before this slice. No twin-register needed.',
    'Frame (C8-31 SLOT-A1): the base icon is the \'\\0\' sentinel (GenerateFilter.java:87-88) -- the only consumer (MapGenerateDialog.java:349) renders it as the empty string (`icon == \'\\0\' ? "" : icon + " "`); GD returns the empty String because Godot replaces a NUL char with U+FFFD (verified live 2026-12-10: char(0) reads back as code 65533).',
    'GenerateFilter.icon() is a trivial-default constant (`return \'\\0\';`) -- the GD function takes no params (the N2486/N2422 zero-param precedent) and the proof pins the constant as a real String (TYPE_STRING). Do not invent an input for it.',
    'The other nine icon() methods of the N2667 bundle (Blend, Clear, CoreSpawn, Distort, EnemySpawn, Generate, Logic, Median, Mirror, Noise) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY the GenerateFilter icon.',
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

    # Zero params: GenerateFilter.icon() takes no state -- no input schema
    # is registered (the N2486/N2422 precedent) -- an empty keys object fails
    # state-schema validation.
    icon_inputs = {}
    icon_outputs = {
        'icon': a('String', FORMULA, 'The base icon (GenerateFilter.java:87-88, `return \'\\0\';`): the \'\\0\' sentinel means \'no icon\' -- the only consumer (MapGenerateDialog.java:349) renders it as the empty string. GD returns the empty String (Godot replaces a NUL char with U+FFFD, verified live 2026-12-10).'),
    }
    return icon_inputs, icon_outputs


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
    icon_inputs, icon_outputs = definitions()

    entries = [
        ('N2667', OWNER, 'source_generate_filter_icon_state', JAVA_FILE, 'mindustry.maps.filters.GenerateFilter', JAVA_METHOD, icon_inputs, icon_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed GenerateFilter.icon() state from GenerateFilter.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed GenerateFilter.icon() state from GenerateFilter.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2667', {})
    source_symbols.upsert_source_slice(GODOT, 'N2667', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.maps.filters.GenerateFilter'),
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
