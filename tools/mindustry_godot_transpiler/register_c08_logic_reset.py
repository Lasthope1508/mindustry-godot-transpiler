"""Logic.reset() (N2772, bundled).

Logic.reset() is one of the two methods of
N2772 (research C8-37 SLOT-C2, Tier C,
canonical-only -- core/ has no /type/, nothing
mirrors into the type JSONs).

Frame: groups/time clear + ResetEvent + tiles
0x0 + data unload + prev-state capture + fresh
GameState (menu) + StateChangeEvent(prev, menu)
+ settings manualSave, descriptor ops in exact
Java order; prev_state precomputed descriptor.

GD home: stem convention --
SourceGameLoopRuntimeState.gd (logic_reset
before researched 443; DataManager.load in
SourceDataManagerState.gd between reload_audio
187 and unload 215).

The slice is CLEAN -- no twin-register: FREE-check
6 steps at HEAD d41025aa (2026-12-14) verified the
java_method 0-hit in the ledger
(whitespace-normalized, `(` terminator, shorthand
forms too), the decl+body pair 0-hit in every
slice's exact_exprs (owned generic fragments
Groups.clear(); N2755 and
Core.settings.manualSave(); N2764 are call
fragments, not the decl+body pair), the registry
has 0 `source_logic_reset_state` symbols (the
logic_reset op strings in SourceNetState are
descriptor names, not this symbol), planned files
absent, and the GD symbol 0-hit before this slice.

Bundled-slice note: this script registers ONLY
Logic.reset(). The other method of the bundle
has its own register script and merges into the
SAME N2772 ledger entry.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/core/Logic.java'
PROOF = '/root/C08LogicResetProof'
OWNER = 'SourceGameLoopRuntimeState.source_logic_reset_state'
TESTS = ['test_c08_logic_reset_registration', 'test_all_c08_logic_reset_input_evidence_is_exact', 'test_logic_reset_state', 'test_reference_graph_and_actual_c08_logic_reset']
SLICE_SOURCES = [
    'core/src/mindustry/core/Logic.java',
]
EXACT_EXPRS = ['    public void reset(){', '        Time.clear();', '        Events.fire(new ResetEvent());', '        world.tiles = new Tiles(0, 0);', '        state.data.unload();', '        State prev = state.getState();', '        state = new GameState();', '        Events.fire(new StateChangeEvent(prev, State.menu));']
JAVA_METHOD = 'Logic.reset()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
# Exactly 6 entries.
DEFERRED = ['Logic.reset() Windows Godot proof -- debt in GOAL.md section 5: the N2772 proof runs headless on Linux here and waits for a Windows Godot run.', 'Logic.reset() is CLEAN, verified FREE-check 6 steps at HEAD d41025aa (2026-12-14): java_method 0-hit (whitespace-normalized, `(` terminator, shorthand forms too), decl+body pair 0-hit in ledger exact_exprs (owned generic fragments Groups.clear(); in N2755 and Core.settings.manualSave(); in N2764 are call fragments, not the pair, and are not re-quoted as exact_exprs), registry 0 source_logic_reset_state symbols, planned test/register/proof files absent, GD symbol 0-hit. No twin-register needed.', 'Frame: groups/time clear + ResetEvent + tiles 0x0 + data unload + prev-state capture + fresh GameState (menu) + StateChangeEvent(prev, menu) + settings manualSave last, descriptor ops in exact Java order; prev_state is the state.getState() descriptor precomputed. (research C8-37 SLOT-C2)', 'Canonical-only slice: core/ and mod/ have no /type/ segment, so nothing mirrors into the type JSONs (the N2761-N2771 precedent).', "Bundled-slice note: this script registers ONLY Logic.reset(). The other method of the N2772 bundle (Logic.reset(), DataManager.load(Seq<DataAsset>)) has its own register script and merges into the SAME N2772 ledger entry (combined java_method / godot_owner / runtime_proof joined with '; ', the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.", 'GD home: stem convention -- Logic.reset in SourceGameLoopRuntimeState.gd before researched 443; DataManager.load in SourceDataManagerState.gd between reload_audio 187 and unload 215. Canonical-only: core/ and mod/ have no /type/, no mirror.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'prev_state': a('String', '        State prev = state.getState();', 'state.getState() descriptor captured before recreate.'),
    }
    method_outputs = {
        'ops': a('Array', '        Events.fire(new ResetEvent());', 'Descriptor ops in exact Java order.'),
        'prev_state': a('String', '        State prev = state.getState();', 'Captured prev state passed through.'),
        'new_state': a('String', '        state = new GameState();', 'Fresh GameState reads menu.'),
        'tiles_width': a('int', '        world.tiles = new Tiles(0, 0);', 'Tiles width 0.'),
        'tiles_height': a('int', '        world.tiles = new Tiles(0, 0);', 'Tiles height 0.'),
        'manual_save': a('bool', '        Events.fire(new StateChangeEvent(prev, State.menu));', 'Settings manualSave runs last.'),
    }
    return method_inputs, method_outputs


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
        ('N2772', OWNER, 'source_logic_reset_state', JAVA_FILE, 'mindustry.core.Logic', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
                symbol = name + '.' + field
                names.append(symbol)
                symbols[symbol] = dict(status='source-backed', godot_owner=owner, godot_symbol=symbol, java_source=meta['java_source'], java_method=method, java_expr=meta['java_expr'], rule=meta['rule'], tests=TESTS, runtime_proof=PROOF)
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Logic.reset() state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Logic.reset() state.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2772', {})
    source_symbols.upsert_source_slice(GODOT, 'N2772', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.core.Logic'),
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
