"""Register Control.isHighScore() (N2610, bundled).

Control.isHighScore() (Control.java:589-591) is
the second of the three bundled Tier A singles of
N2610 (batch C8-26 SLOT-A5, the last slice of the
batch):
    public boolean isHighScore(){
        return hiscore;
    }
on `public class Control implements
ApplicationListener, Loadable` (Control.java:50).
The frame carries the precomputed hiscore field
(Control.java:58, `private boolean hiscore =
false;`) and returns it in a one-key envelope.
One new input symbol (hiscore) and one new result
symbol (is_high_score).

NOT a twin-register: the decl+return pair is
empty -- no slice quotes `public boolean
isHighScore(){` together with this return
(main-thread verified: java_method 0-hit
whitespace-normalized, registry 0
`source_control_is_high_score_state` symbols
before this slice). One slice source for the
method itself: core/src/mindustry/core/Control.java.

Bundled-slice note: this script registers ONLY
the Control isHighScore. The other two methods
(GameService.enabled(), Scripts.hasErrored()) have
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
JAVA_FILE = 'core/src/mindustry/core/Control.java'
PROOF = '/root/C08ControlIsHighScoreProof'
OWNER = 'SourceGameHeadlessState.source_control_is_high_score_state'
TESTS = ['test_c08_control_is_high_score_registration', 'test_all_c08_control_is_high_score_input_evidence_is_exact', 'test_control_is_high_score_state', 'test_reference_graph_and_actual_c08_control_is_high_score']
# The slice sources the N2610 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/core/Control.java',
]
FORMULA = '        return hiscore;'
EXACT_EXPRS = [
    '    public boolean isHighScore(){',
    FORMULA,
    'public class Control implements ApplicationListener, Loadable{',
]
JAVA_METHOD = 'Control.isHighScore()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'Control.isHighScore() Windows Godot proof -- debt in GOAL.md section 5: the N2610 proof runs headless on Linux here and waits for a Windows Godot run.',
    'Control.isHighScore() is CLEAN, verified by the main thread (2026-12-07), no twin-register needed: java_method `Control.isHighScore()` is 0-hit (whitespace-normalized), the decl+return pair (`public boolean isHighScore(){` + `return hiscore;`) is 0-hit in ledger exact_exprs, and the registry has 0 `source_control_is_high_score_state` symbols before this slice. No GD function computes the Control high-score flag yet.',
    'The other two Tier A singles of the N2610 bundle (GameService.enabled(), Scripts.hasErrored()) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY the Control isHighScore.',
    'The hiscore field (Control.java:58, `private boolean hiscore = false;`) is a precomputed frame input: the GD function takes the field value as a bool and returns it as the is_high_score bool (TYPE_BOOL, never an int). The field setter path (where hiscore is set true) is NOT ported here.',
    'Control.dispose() / reload() / the live Control lifecycle of Control.java are NOT ported here.',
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

    is_high_score_inputs = {
        'hiscore': a('bool', '    private boolean hiscore = false;', 'The hiscore field (Control.java:58, `private boolean hiscore = false;`): the precomputed frame input for the high-score flag -- a real bool.'),
    }
    is_high_score_outputs = {
        'is_high_score': a('bool', FORMULA, 'Whether this run is a high score (Control.java:589-591, `return hiscore;`): the hiscore field returned as-is -- a real bool (TYPE_BOOL).'),
    }
    return is_high_score_inputs, is_high_score_outputs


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
    is_high_score_inputs, is_high_score_outputs = definitions()

    entries = [
        ('N2610', OWNER, 'source_control_is_high_score_state', JAVA_FILE, 'mindustry.core.Control', JAVA_METHOD, is_high_score_inputs, is_high_score_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Control.isHighScore() state from Control.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Control.isHighScore() state from Control.java.'))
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
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.core.Control'),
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
