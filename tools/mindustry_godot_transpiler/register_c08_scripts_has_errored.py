"""Register Scripts.hasErrored() (N2610, bundled).

Scripts.hasErrored() (Scripts.java:40-42) is
the third of the three bundled Tier A singles of
N2610 (batch C8-26 SLOT-A5, the last slice of the
batch):
    public boolean hasErrored(){
        return errored;
    }
on `public class Scripts implements Disposable`
(Scripts.java:17). The frame carries the
precomputed errored field (Scripts.java:21,
`private boolean errored;`) and returns it in a
one-key envelope. One new input symbol (errored)
and one new result symbol (has_errored).

NOT a twin-register: the decl+return pair is
empty -- no slice quotes `public boolean
hasErrored(){` together with this return
(main-thread verified: java_method 0-hit
whitespace-normalized, registry 0
`source_scripts_has_errored_state` symbols before
this slice). One slice source for the method
itself: core/src/mindustry/mod/Scripts.java.

Bundled-slice note: this script registers ONLY
the Scripts hasErrored. The other two methods
(GameService.enabled(), Control.isHighScore()) have
their own register scripts and merge into the SAME
N2610 ledger entry (combined java_method /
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
JAVA_FILE = 'core/src/mindustry/mod/Scripts.java'
PROOF = '/root/C08ScriptsHasErroredProof'
OWNER = 'SourceScriptsState.source_scripts_has_errored_state'
TESTS = ['test_c08_scripts_has_errored_registration', 'test_all_c08_scripts_has_errored_input_evidence_is_exact', 'test_scripts_has_errored_state', 'test_reference_graph_and_actual_c08_scripts_has_errored']
# The slice sources the N2610 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/mod/Scripts.java',
]
FORMULA = '        return errored;'
EXACT_EXPRS = [
    '    public boolean hasErrored(){',
    FORMULA,
    'public class Scripts implements Disposable{',
]
JAVA_METHOD = 'Scripts.hasErrored()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'Scripts.hasErrored() Windows Godot proof -- debt in GOAL.md section 5: the N2610 proof runs headless on Linux here and waits for a Windows Godot run.',
    'Scripts.hasErrored() is CLEAN, verified by the main thread (2026-12-07), no twin-register needed: java_method `Scripts.hasErrored()` is 0-hit (whitespace-normalized), the decl+return pair (`public boolean hasErrored(){` + `return errored;`) is 0-hit in ledger exact_exprs, and the registry has 0 `source_scripts_has_errored_state` symbols before this slice. No GD function computes the Scripts errored flag yet.',
    'The other two Tier A singles of the N2610 bundle (GameService.enabled(), Control.isHighScore()) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY the Scripts hasErrored.',
    'The errored field (Scripts.java:21, `private boolean errored;`) is a precomputed frame input: the GD function takes the field value as a bool and returns it as the has_errored bool (TYPE_BOOL, never an int). The constructor path that sets errored = true when global.js fails to run (Scripts.java:36-38) is NOT ported here.',
    'Scripts.run(String) / runConsole(String) / the live script execution of Scripts.java are NOT ported here.',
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

    has_errored_inputs = {
        'errored': a('bool', '    private boolean errored;', 'The errored field (Scripts.java:21, `private boolean errored;`): the precomputed frame input for the script error flag -- a real bool.'),
    }
    has_errored_outputs = {
        'has_errored': a('bool', FORMULA, 'Whether the scripts have errored (Scripts.java:40-42, `return errored;`): the errored field returned as-is -- a real bool (TYPE_BOOL).'),
    }
    return has_errored_inputs, has_errored_outputs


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
    has_errored_inputs, has_errored_outputs = definitions()

    entries = [
        ('N2610', OWNER, 'source_scripts_has_errored_state', JAVA_FILE, 'mindustry.mod.Scripts', JAVA_METHOD, has_errored_inputs, has_errored_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Scripts.hasErrored() state from Scripts.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Scripts.hasErrored() state from Scripts.java.'))
        all_names.extend(names)

    # The N2610 ledger entry is shared by the three bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2610', {})
    source_symbols.upsert_source_slice(GODOT, 'N2610', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.mod.Scripts'),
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
