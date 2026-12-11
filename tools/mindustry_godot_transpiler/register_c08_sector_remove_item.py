"""Sector.removeItem(Item, int) register (N2685, bundled).

Sector.removeItem(Item, int) (Sector.java:213-217) is one of the six
bundled Sector items + react + clear methods of N2685 (batch C8-41, C8-33
SLOT-B1, Tier B, MIRROR).
Frame (draft C8-33 SLOT-B1): the sector frame of addItems plus the item id, amount and item count; GD builds the fresh seq through the ported N2676 add callee, then delegates to the addItems function of this slice.

NOT a twin-register: java_method `Sector.removeItem(Item, int)` is 0-hit in
the ledger and the distinctive decl/body lines are 0-hit
in ledger exact_exprs (main-thread FREE-check plus
body-literal check at HEAD 3a35b798; only generic
fragments are shared with other methods, and the
decl+body pair decides). One slice source for the method
itself: core/src/mindustry/type/Sector.java.

Bundled-slice note: this script registers ONLY
Sector.removeItem(Item, int). The other five methods of N2685 (Sector.removeItems(ItemSeq), Sector.addItems(ItemSeq), ItemSeq.clear(), Liquid.react(Liquid, float, Tile, float, float), CellLiquid.react(Liquid, float, Tile, float, float))
have their own register scripts and merge into the SAME
N2685 ledger entry (combined java_method / godot_owner /
runtime_proof joined with "; ", the N1800/N1999
precedent); the merge is idempotent and order
preserving, so the scripts run in draft order. MIRROR:
java_source is under /type/, so after all six register
scripts run, the merged contract keyed by the
"; "-joined godot_owner is created manually
(upsert_source_api_contract + shard rebuild, slices
shard before contracts shard) -- it does not
auto-generate from this script.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/type/Sector.java'
PROOF = '/root/C08SectorRemoveItemProof'
OWNER = 'SourceContentRegistryRuntimeState.source_sector_remove_item_state'
TESTS = ['test_c08_sector_remove_item_registration', 'test_all_c08_sector_remove_item_input_evidence_is_exact', 'test_sector_remove_item_state', 'test_reference_graph_and_actual_c08_sector_remove_item']
SLICE_SOURCES = ['core/src/mindustry/game/SectorInfo.java', 'core/src/mindustry/type/ItemSeq.java', 'core/src/mindustry/type/Sector.java', 'core/src/mindustry/world/modules/ItemModule.java']
EXACT_EXPRS = ['    public void removeItem(Item item, int amount){', '        ItemSeq seq = new ItemSeq();', '        seq.add(item, -amount);', '        addItems(seq);', 'public class Sector{']
JAVA_METHOD = 'Sector.removeItem(Item, int)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['Sector.removeItem(Item, int) Windows Godot proof -- debt in GOAL.md section 5: the N2685 proof runs headless on Linux here and waits for a Windows Godot run.', 'Sector.removeItem(Item, int) is CLEAN, verified at HEAD 3a35b798: java_method `Sector.removeItem(Item, int)` is 0-hit in the ledger, the distinctive decl/body lines are 0-hit in ledger exact_exprs (only generic fragments shared with other methods, decl+body pair decides), and the registry has 0 `source_sector_remove_item` symbols before this slice. No twin-register needed.', 'Frame (C8-33 SLOT-B1): the sector frame of addItems plus the item id, amount and item count; GD builds the fresh seq through the ported N2676 add callee, then delegates to the addItems function of this slice. VOID/float in Java as declared; GD returns the new state in the Dictionary envelope and never mutates frame inputs.', 'TRAP: a zero amount builds an all-zero seq that each skips entirely, but the info branch still runs saveInfo.', 'The other five methods of the N2685 bundle (Sector.removeItems(ItemSeq), Sector.addItems(ItemSeq), ItemSeq.clear(), Liquid.react(Liquid, float, Tile, float, float), CellLiquid.react(Liquid, float, Tile, float, float)) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY Sector.removeItem(Item, int).', 'Second of the six N2685 bundled methods, in Java order removeItem (213) -> addItems (219).', 'MIRROR bundle (java_source under /type/): the merged contract keyed by the "; "-joined godot_owner is created manually after all six register scripts run (upsert_source_api_contract + shard rebuild, slices shard before contracts shard); the individual contracts stay canonical-only.']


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
        'is_being_played': a('bool', '        if(isBeingPlayed()){', 'The precomputed isBeingPlayed() flag (Sector.java:221, callee ported N2672): while this sector is being played, items go to the default team core storage.'),
        'has_base': a('bool', '        }else if(hasBase()){', 'The precomputed hasBase() flag (Sector.java:227, callee ported N2673): only consulted in the else-if branch, never while being played.'),
        'core_present': a('bool', '            if(state.rules.defaultTeam.core() != null){', 'The precomputed core presence (Sector.java:222): without a core the played branch adds nothing and the hasBase branch is still not consulted.'),
        'core_values': a('Array', '    protected int[] items = new int[content.items().size];', 'The precomputed core storage values (ItemModule.items): per-item amounts indexed by item id. GD duplicates it, so the input is never mutated.', source='core/src/mindustry/world/modules/ItemModule.java'),
        'core_total': a('int', '    protected int total;', 'The precomputed core storage total (ItemModule.total), adjusted by exactly the added delta per slot.', source='core/src/mindustry/world/modules/ItemModule.java'),
        'storage_capacity': a('int', '                int cap = state.rules.defaultTeam.core().storageCapacity;', 'The precomputed core storageCapacity (Sector.java:224): the per-item cap in Math.min(cap - storage.get(item), amount), which can make the delta negative.'),
        'info_values': a('Array', '    public ItemSeq items = new ItemSeq();', 'The precomputed info.items values (SectorInfo.items): the sector info item amounts. GD duplicates/thread them through the ported ItemSeq callees, never mutating the input.', source='core/src/mindustry/game/SectorInfo.java'),
        'info_total': a('int', '    public int total;', 'The precomputed info.items total (ItemSeq.total), threaded through the ported add/checkNegative callees.', source='core/src/mindustry/type/ItemSeq.java'),
        'info_storage_capacity': a('int', '    public int storageCapacity = 0;', 'The precomputed info.storageCapacity (SectorInfo.java:40): the per-item cap in the info branch Math.min.', source='core/src/mindustry/game/SectorInfo.java'),
        'item_id': a('int', '        seq.add(item, -amount);', 'The precomputed item.id (Sector.java:215): the seq slot the negated amount is added to. The live Item is never carried into the frame.'),
        'amount': a('int', '        seq.add(item, -amount);', 'The amount argument (Sector.java:213): negated into the fresh seq, so a negative amount adds items.'),
        'item_count': a('int', '    protected final int[] values = new int[Vars.content.items().size];', 'The precomputed item count sizing the fresh seq values Array (ItemSeq.values length).', source='core/src/mindustry/type/ItemSeq.java'),
    }
    method_outputs = {
        'seq': a('Dictionary', '        ItemSeq seq = new ItemSeq();', 'The built seq (Sector.java:214-215) as a {values, total} Dictionary, before addItems consumes it.'),
        'core_values': a('Array', '    protected int[] items = new int[content.items().size];', 'The core storage values after the call: a fresh Array; unchanged outside the played-with-core branch.', source='core/src/mindustry/world/modules/ItemModule.java'),
        'core_total': a('int', '    protected int total;', 'The core storage total after the call, adjusted by the same deltas as the slots; no checkNegative runs in the played branch, so slots and total can go negative.', source='core/src/mindustry/world/modules/ItemModule.java'),
        'info_values': a('Array', '    public ItemSeq items = new ItemSeq();', 'The info.items values after the call: a fresh Array; in the info branch negative slots are clamped by checkNegative.', source='core/src/mindustry/game/SectorInfo.java'),
        'info_total': a('int', '    public int total;', 'The info.items total after the call; checkNegative clamps slots without adjusting total, so it can stay negative.', source='core/src/mindustry/type/ItemSeq.java'),
        'save_info': a('bool', '            saveInfo();', 'Whether saveInfo() ran (Sector.java:230): true exactly in the hasBase info branch, even when every amount was zero.'),
    }
    return method_inputs, method_outputs


def verify():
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
        ('N2685', OWNER, 'source_sector_remove_item', JAVA_FILE, 'mindustry.type.Sector', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Sector.removeItem(Item, int) state from Sector.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Sector.removeItem(Item, int) state from Sector.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2685', {})
    source_symbols.upsert_source_slice(GODOT, 'N2685', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.type.Sector'),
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
