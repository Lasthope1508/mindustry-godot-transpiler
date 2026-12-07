"""Register GameService.enabled() (N2610, bundled).

GameService.enabled() (GameService.java:50-52) is
the first of the three bundled Tier A singles of
N2610 (batch C8-26 SLOT-A5, the last slice of the
batch):
    public boolean enabled(){
        return false;
    }
on `public class GameService` (GameService.java:33).
A base-class constant: the base service is never
enabled (the Steam subclass overrides it). The GD
function takes no input and returns the constant
false in a one-key envelope. One new result symbol:
enabled (bool).

NOT a twin-register: the decl+return pair is
empty -- no slice quotes `public boolean enabled(){`
together with this return (main-thread verified:
java_method 0-hit whitespace-normalized, registry 0
`source_game_service_enabled_state` symbols before
this slice). The body literal `return false;` is a
generic literal quoted by ~90 slices -- it does not
decide a twin (the pair decides, the N2493
precedent). One slice source for the method itself:
core/src/mindustry/service/GameService.java.

Bundled-slice note: this script registers ONLY
the GameService enabled. The other two methods
(Control.isHighScore(), Scripts.hasErrored()) have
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
JAVA_FILE = 'core/src/mindustry/service/GameService.java'
PROOF = '/root/C08GameServiceEnabledProof'
OWNER = 'SourceGameServiceState.source_game_service_enabled_state'
TESTS = ['test_c08_game_service_enabled_registration', 'test_all_c08_game_service_enabled_input_evidence_is_exact', 'test_game_service_enabled_state', 'test_reference_graph_and_actual_c08_game_service_enabled']
# The slice sources the N2610 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/service/GameService.java',
]
FORMULA = '        return false;'
EXACT_EXPRS = [
    '    public boolean enabled(){',
    FORMULA,
    'public class GameService{',
]
JAVA_METHOD = 'GameService.enabled()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'GameService.enabled() Windows Godot proof -- debt in GOAL.md section 5: the N2610 proof runs headless on Linux here and waits for a Windows Godot run.',
    'GameService.enabled() is CLEAN, verified by the main thread (2026-12-07), no twin-register needed: java_method `GameService.enabled()` is 0-hit (whitespace-normalized), the decl+return pair (`public boolean enabled(){` + `return false;`) is 0-hit in ledger exact_exprs, and the registry has 0 `source_game_service_enabled_state` symbols before this slice. No GD function computes the GameService enabled flag yet. The body literal `return false;` is generic (quoted by ~90 slices) and does not decide a twin (the pair decides, the N2493 precedent).',
    'The other two Tier A singles of the N2610 bundle (Control.isHighScore(), Scripts.hasErrored()) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY the GameService enabled.',
    'The base GameService.enabled() is the constant false (GameService.java:50-52); the Steam subclass overrides it -- the GD function takes no input and returns the constant false (TYPE_BOOL, never an int). The subclass override is NOT ported here.',
    'GameService.completeAchievement(String) / registerEvents and the other live service calls of GameService.java are NOT ported here.',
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

    enabled_inputs = {}
    enabled_outputs = {
        'enabled': a('bool', FORMULA, 'The base service enabled flag (GameService.java:50-52, `return false;`): the base GameService is never enabled -- a real bool (TYPE_BOOL).'),
    }
    return enabled_inputs, enabled_outputs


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
    enabled_inputs, enabled_outputs = definitions()

    entries = [
        ('N2610', OWNER, 'source_game_service_enabled_state', JAVA_FILE, 'mindustry.service.GameService', JAVA_METHOD, enabled_inputs, enabled_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed GameService.enabled() state from GameService.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed GameService.enabled() state from GameService.java.'))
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
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.service.GameService'),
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
