"""Item.createIcons(MultiPacker) (N2801, bundled).

Item.createIcons(MultiPacker) is one of the six Item/UnlockableContent icon
methods of N2801 (research C8-39 SLOT-B6, Tier B,
MIRROR -- the bundle java_source contains /type/
via Item).

Frame: Pixmap/atlas descriptor frame confirmed by the main thread at numbering 2026-12-16 (research C8-39 SLOT-B6, precedent Pixmap-frame N2761/N2773): atlas finds, packer get/add, Pixmap blend/outline and dispose legs are descriptor ops in Java order; no live Pixmap, TextureRegion, MultiPacker or atlas object is ported.

GD home: SourceContentRegistryRuntimeState.gd;
functions inserted in Java order after source_item_load_icon_state, before source_liquid_is_hidden_state. MIRROR:
the bundle java_source contains /type/, so after all
six register scripts run, the merged contract keyed
by the '; '-joined godot_owner of ALL bundle owners
(including the ctype UnlockableContent owners) is
created manually (upsert_source_api_contract + shard
rebuild, slices shard before contracts shard) -- it
does not auto-generate from this script.

The slice is CLEAN -- no twin-register: FREE-check
6 steps at HEAD 7c8a3637 (2026-12-16) verified the
java_method 0-hit in the ledger
(whitespace-normalized, `(` terminator, shorthand
and prefix forms checked), the decl+body pair 0-hit
in every slice's exact_exprs, the registry has 0
`source_item_create_icons_state` symbols, planned files absent,
and the GD symbol 0-hit before this slice.
Second of the six N2801 bundled methods
(Java 124).

Bundled-slice note: this script registers ONLY
Item.createIcons(MultiPacker). The other five methods of the bundle have
their own register scripts and merge into the SAME
N2801 ledger entry (combined java_method /
godot_owner / runtime_proof joined with "; ", the
N1800/N2701 precedent); the merge is idempotent
and order preserving, so the scripts run in bundle
order and any single run leaves the entry coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/type/Item.java'
JAVA_CLASS = 'mindustry.type.Item'
PROOF = '/root/C08ItemCreateIconsProof'
OWNER = 'SourceContentRegistryRuntimeState.source_item_create_icons_state'
PREFIX = 'source_item_create_icons_state'
TESTS = ['test_c08_item_create_icons_registration', 'test_all_c08_item_create_icons_input_evidence_is_exact', 'test_item_create_icons_state', 'test_reference_graph_and_actual_c08_item_create_icons']
SLICE_SOURCES = ['core/src/mindustry/type/Item.java']
EXACT_EXPRS = ['    public void createIcons(MultiPacker packer){', '        super.createIcons(packer);', '        if(frames > 0 && transitionFrames > 0){', '            var pixmaps = new PixmapRegion[frames];', '            for(int i = 0; i < frames; i++){', '                pixmaps[i] = packer.get(name + (i + 1));', '            for(int i = 0; i < frames; i++){', '                for(int j = 1; j <= transitionFrames; j++){', '                    float f = (float)j / (transitionFrames + 1);', '                    int index = i * (transitionFrames + 1) + j;', '                    Pixmap res = Pixmaps.blend(pixmaps[i], pixmaps[(i + 1) % frames], f);', '                    packer.add(PageType.main, name + "-t" + index, res);', '                    res.dispose();']
JAVA_METHOD = 'Item.createIcons(MultiPacker)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['Item.createIcons(MultiPacker) Windows Godot proof -- debt in GOAL.md section 5: the N2801 proof runs headless on Linux here and waits for a Windows Godot run.', 'Item.createIcons(MultiPacker) is CLEAN, verified FREE-check 6 steps at HEAD 7c8a3637 (2026-12-16): java_method 0-hit (whitespace-normalized, `(` terminator, shorthand and prefix checked; loadIcon/createIcons decl hits are other classes (SectorPreset N2775, Block N1782, StatusEffect N2782, UnlockableContent base N2799, UnitType N2800); super.createIcons(packer); hits are subclass overrides, not the Item decl+body pair), decl+body pair 0-hit in ledger exact_exprs, registry 0 source_item_create_icons_state symbols, planned test/register/proof files absent, GD symbol 0-hit. No twin-register needed.', 'Frame (research C8-39 SLOT-B6): Pixmap/atlas descriptor frame confirmed by the main thread at numbering 2026-12-16 (research C8-39 SLOT-B6, precedent Pixmap-frame N2761/N2773): atlas finds, packer get/add, Pixmap blend/outline and dispose legs are descriptor ops in Java order; no live Pixmap, TextureRegion, MultiPacker or atlas object is ported.', "Bundled-slice note: this script registers ONLY Item.createIcons(MultiPacker). The six methods of the N2801 bundle (Item.loadIcon(); Item.createIcons(MultiPacker); UnlockableContent.loadIcon(); UnlockableContent.makeOutline(PageType,MultiPacker,TextureRegion,boolean,Color,int); UnlockableContent.makeOutline(MultiPacker,TextureRegion,String,Color,int); UnlockableContent.makeOutline(MultiPacker,TextureRegion,String,Color)) have their own register scripts and merge into the SAME N2801 ledger entry (combined java_method / godot_owner / runtime_proof joined with '; ', the N1800/N2701 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.", "GD home: SourceContentRegistryRuntimeState.gd, Java order after source_item_load_icon_state, before source_liquid_is_hidden_state. MIRROR: bundle java_source contains /type/ (Item); merged contract keyed by '; '-joined godot_owner of ALL bundle owners including the ctype UnlockableContent owners, created manually (upsert_source_api_contract + shard rebuild, slices before contracts).", 'Item.createIcons(MultiPacker) live side effects are descriptor ops only; no live Pixmap/atlas/packer object is ported.']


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
        'packer': a('Variant', '    public void createIcons(MultiPacker packer){', 'MultiPacker descriptor, null allowed; the empty base body never touches it.'),
    }
    method_outputs = {
        'packer': a('Variant', '    public void createIcons(MultiPacker packer){', 'The same packer by identity, unchanged.'),
        'ops': a('Array', '    public void createIcons(MultiPacker packer){', 'Always empty: the base body has no statements.'),
    }
    return method_inputs, method_outputs


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'name': a('String', '    public void createIcons(MultiPacker packer){', 'Content name; frame pixmaps are name+i, transitions name-tIndex.'),
        'frames': a('int', '        if(frames > 0 && transitionFrames > 0){', 'Animation frame count; both counts must be positive.'),
        'transition_frames': a('int', '        if(frames > 0 && transitionFrames > 0){', 'Transition frames blended between consecutive frames.'),
        'pixmaps': a('Array', '                pixmaps[i] = packer.get(name + (i + 1));', 'Precomputed packer.get results per frame, identity preserved into blend ops.'),
    }
    method_outputs = {
        'ops': a('Array', '        super.createIcons(packer);', 'Descriptor ops: super leg, all packer gets, then blend/add/dispose per transition.'),
        'transitions': a('Array', '                    Pixmap res = Pixmaps.blend(pixmaps[i], pixmaps[(i + 1) % frames], f);', 'One entry per transition with index, fraction, from/to pixmaps and region name.'),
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
        ('N2801', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed ' + JAVA_METHOD + ' state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed ' + JAVA_METHOD + ' state.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2801', {})
    source_symbols.upsert_source_slice(GODOT, 'N2801', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), JAVA_CLASS),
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
