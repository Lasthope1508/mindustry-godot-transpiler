"""Register Schematics.toPlans(Schematic, int, int, boolean) (N2659, bundled).

Schematics.toPlans(Schematic, int, int, boolean)
(Schematics.java:287-289) is one of the five
bundled schematics/mod methods of N2659 (batch
C8-36 SLOT-B8, Tier B, canonical-only):
    public Seq<BuildPlan> toPlans(Schematic schem, int x, int y, boolean checkHidden){
        return schem.tiles.map(t -> new BuildPlan(t.x + x - schem.width/2, t.y + y - schem.height/2, t.rotation, t.block, t.config))
            .removeAll(s -> (checkHidden && !s.block.isVisible() && !(s.block instanceof CoreBlock)) || !s.block.unlockedNow()).sort(Structs.comparingInt(s -> -s.block.schematicPriority));
    }
on `public class Schematics implements Loadable{`
(Schematics.java:46). Pure transform on
precomputed per-tile values; unlockedNow() is
taken as a precomputed bool; sorts descending
by schematicPriority. GD home:
SourceSchematicState.gd (canonical-only --
game/ has no "/type/" in java_source).

The slice is CLEAN -- no twin-register: main
thread verified at HEAD cdbbc10e (2026-12-10)
that the java_method is 0-hit in the ledger
(whitespace-normalized, `(` terminator),
the decl+return pair is 0-hit in every slice's
exact_exprs, the registry has 0
`source_schematics_to_plans_check_hidden_state`
symbols and the GD symbol is 0-hit before this
slice.

Bundled-slice note: this script registers ONLY
Schematics.toPlans(Schematic, int, int, boolean).
The other four methods of the bundle have their
own register scripts and merge into the SAME
N2659 ledger entry (combined java_method /
godot_owner / runtime_proof joined with "; ",
the N1800/N2585 precedent); the merge is
idempotent and order preserving, so the scripts
run in bundle order and any single run leaves
the entry coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/game/Schematics.java'
PROOF = '/root/C08SchematicsToPlansCheckHiddenProof'
OWNER = 'SourceSchematicState.source_schematics_to_plans_check_hidden_state'
TESTS = ['test_c08_schematics_to_plans_check_hidden_registration', 'test_all_c08_schematics_to_plans_check_hidden_input_evidence_is_exact', 'test_schematics_to_plans_check_hidden_state', 'test_reference_graph_and_actual_c08_schematics_to_plans_check_hidden']
# The slice sources the N2659 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/game/Schematics.java',
]
DECL = '    public Seq<BuildPlan> toPlans(Schematic schem, int x, int y, boolean checkHidden){'
FORMULA = '        return schem.tiles.map(t -> new BuildPlan(t.x + x - schem.width/2, t.y + y - schem.height/2, t.rotation, t.block, t.config))'
EXACT_EXPRS = ['    public Seq<BuildPlan> toPlans(Schematic schem, int x, int y, boolean checkHidden){', '        return schem.tiles.map(t -> new BuildPlan(t.x + x - schem.width/2, t.y + y - schem.height/2, t.rotation, t.block, t.config))', '            .removeAll(s -> (checkHidden && !s.block.isVisible() && !(s.block instanceof CoreBlock)) || !s.block.unlockedNow()).sort(Structs.comparingInt(s -> -s.block.schematicPriority));', 'public class Schematics implements Loadable{']
JAVA_METHOD = 'Schematics.toPlans(Schematic, int, int, boolean)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'Schematics.toPlans(Schematic, int, int, boolean) Windows Godot proof -- debt in GOAL.md section 5: the N2659 proof runs headless on Linux here and waits for a Windows Godot run.',
    'Schematics.toPlans(Schematic, int, int, boolean) is CLEAN, verified by the main thread (2026-12-10, HEAD cdbbc10e): java_method 0-hit (whitespace-normalized, `(` terminator), the decl+return pair 0-hit in ledger exact_exprs, the registry has 0 `source_schematics_to_plans_check_hidden_state` symbols before this slice, and the GD symbol is 0-hit. No twin-register needed.',
    'Frame (C8-30 SLOT-B8): The frame supplies the tiles as precomputed dicts {x, y, rotation, block, config, is_visible, is_core_block, unlocked_now, schematic_priority} plus schem.width/height, the center x/y and checkHidden; unlockedNow() and isVisible() arrive as precomputed bools per tile.',
    'Bundled-slice note: this script registers ONLY Schematics.toPlans(Schematic, int, int, boolean). The other four schematics/mod methods of the N2659 bundle have their own register scripts and merge into the SAME N2659 ledger entry (combined java_method / godot_owner / runtime_proof joined with "; ", the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.',
    'Sort stability (Schematics.java:289, Structs.comparingInt + arc Seq.sort is stable): GD sort_custom gets the original tile index as an explicit tie-break, so equal schematicPriority keeps tile order on any GDScript sort implementation.',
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
        'tiles': a('Array', DECL, 'The schematic tiles (Schematics.java:287): each a precomputed dict {x, y, rotation, block, config, is_visible, is_core_block, unlocked_now, schematic_priority}, in tile order.'),
        'width': a('int', FORMULA, 'The schematic width (Schematics.java:288, schem.width/2): the centering divisor is Java int division.'),
        'height': a('int', FORMULA, 'The schematic height (Schematics.java:288, schem.height/2): the centering divisor is Java int division.'),
        'x': a('int', DECL, 'The center x coordinate (Schematics.java:287).'),
        'y': a('int', DECL, 'The center y coordinate (Schematics.java:287).'),
        'check_hidden': a('bool', '            .removeAll(s -> (checkHidden && !s.block.isVisible() && !(s.block instanceof CoreBlock)) || !s.block.unlockedNow()).sort(Structs.comparingInt(s -> -s.block.schematicPriority));', 'The checkHidden flag (Schematics.java:287-289): when true, hidden non-core plans are removed.'),
    }
    method_outputs = {
        'plans': a('Array', '            .removeAll(s -> (checkHidden && !s.block.isVisible() && !(s.block instanceof CoreBlock)) || !s.block.unlockedNow()).sort(Structs.comparingInt(s -> -s.block.schematicPriority));', 'The build plans (Schematics.java:288-289): fresh 12-field BuildPlan dicts, hidden (when checkHidden) non-core and locked plans removed, sorted descending by schematicPriority.')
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
        ('N2659', OWNER, 'source_schematics_to_plans_check_hidden_state', JAVA_FILE, 'mindustry.game.Schematics', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Schematics.toPlans(Schematic, int, int, boolean) state from Schematics.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Schematics.toPlans(Schematic, int, int, boolean) state from Schematics.java.'))
        all_names.extend(names)

    # The N2659 ledger entry is shared by the five bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2659', {})
    source_symbols.upsert_source_slice(GODOT, 'N2659', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.game.Schematics'),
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
