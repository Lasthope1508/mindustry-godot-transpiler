"""UnlockableContent.makeOutline(PageType,MultiPacker,TextureRegion,boolean,Color,int) (N2801, bundled).

UnlockableContent.makeOutline(PageType,MultiPacker,TextureRegion,boolean,Color,int) is one of the six Item/UnlockableContent icon
methods of N2801 (research C8-39 SLOT-B6, Tier B,
MIRROR -- the bundle java_source contains /type/
via Item).

Frame: Pixmap/atlas descriptor frame confirmed by the main thread at numbering 2026-12-16 (research C8-39 SLOT-B6, precedent Pixmap-frame N2761/N2773): atlas finds, packer get/add, Pixmap blend/outline and dispose legs are descriptor ops in Java order; no live Pixmap, TextureRegion, MultiPacker or atlas object is ported.

GD home: SourceContentRegistryRuntimeState.gd;
functions inserted in Java order after source_unlockable_content_create_icons_state, before source_unlockable_content_make_outline_named_state. MIRROR:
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
`source_unlockable_content_make_outline_page_state` symbols, planned files absent,
and the GD symbol 0-hit before this slice.
Fourth of the six N2801 bundled methods
(Java 170).

Bundled-slice note: this script registers ONLY
UnlockableContent.makeOutline(PageType,MultiPacker,TextureRegion,boolean,Color,int). The other five methods of the bundle have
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
JAVA_FILE = 'core/src/mindustry/ctype/UnlockableContent.java'
JAVA_CLASS = 'mindustry.ctype.UnlockableContent'
PROOF = '/root/C08UnlockableContentMakeOutlinePageProof'
OWNER = 'SourceContentRegistryRuntimeState.source_unlockable_content_make_outline_page_state'
PREFIX = 'source_unlockable_content_make_outline_page_state'
TESTS = ['test_c08_unlockable_content_make_outline_page_registration', 'test_all_c08_unlockable_content_make_outline_page_input_evidence_is_exact', 'test_unlockable_content_make_outline_page_state', 'test_reference_graph_and_actual_c08_unlockable_content_make_outline_page']
SLICE_SOURCES = ['core/src/mindustry/ctype/UnlockableContent.java']
EXACT_EXPRS = ['    protected void makeOutline(PageType page, MultiPacker packer, TextureRegion region, boolean makeNew, Color outlineColor, int outlineRadius){', '        if(region instanceof AtlasRegion at && region.found()){', '            String name = at.name;', '            if(!makeNew || !packer.has(name + "-outline")){', '                String regName = name + (makeNew ? "-outline" : "");', '                if(packer.registerOutlined(regName)){', '                    PixmapRegion base = packer.get(region);', '                    var result = Pixmaps.outline(base, outlineColor, outlineRadius);', '                    Drawf.checkBleed(result);', '                    packer.add(page, regName, result);', '                    result.dispose();']
JAVA_METHOD = 'UnlockableContent.makeOutline(PageType,MultiPacker,TextureRegion,boolean,Color,int)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['UnlockableContent.makeOutline(PageType,MultiPacker,TextureRegion,boolean,Color,int) Windows Godot proof -- debt in GOAL.md section 5: the N2801 proof runs headless on Linux here and waits for a Windows Godot run.', 'UnlockableContent.makeOutline(PageType,MultiPacker,TextureRegion,boolean,Color,int) is CLEAN, verified FREE-check 6 steps at HEAD 7c8a3637 (2026-12-16): java_method 0-hit (whitespace-normalized, `(` terminator, shorthand and prefix checked; loadIcon/createIcons decl hits are other classes (SectorPreset N2775, Block N1782, StatusEffect N2782, UnlockableContent base N2799, UnitType N2800); super.createIcons(packer); hits are subclass overrides, not the Item decl+body pair), decl+body pair 0-hit in ledger exact_exprs, registry 0 source_unlockable_content_make_outline_page_state symbols, planned test/register/proof files absent, GD symbol 0-hit. No twin-register needed.', 'Frame (research C8-39 SLOT-B6): Pixmap/atlas descriptor frame confirmed by the main thread at numbering 2026-12-16 (research C8-39 SLOT-B6, precedent Pixmap-frame N2761/N2773): atlas finds, packer get/add, Pixmap blend/outline and dispose legs are descriptor ops in Java order; no live Pixmap, TextureRegion, MultiPacker or atlas object is ported.', "Bundled-slice note: this script registers ONLY UnlockableContent.makeOutline(PageType,MultiPacker,TextureRegion,boolean,Color,int). The six methods of the N2801 bundle (Item.loadIcon(); Item.createIcons(MultiPacker); UnlockableContent.loadIcon(); UnlockableContent.makeOutline(PageType,MultiPacker,TextureRegion,boolean,Color,int); UnlockableContent.makeOutline(MultiPacker,TextureRegion,String,Color,int); UnlockableContent.makeOutline(MultiPacker,TextureRegion,String,Color)) have their own register scripts and merge into the SAME N2801 ledger entry (combined java_method / godot_owner / runtime_proof joined with '; ', the N1800/N2701 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.", "GD home: SourceContentRegistryRuntimeState.gd, Java order after source_unlockable_content_create_icons_state, before source_unlockable_content_make_outline_named_state. MIRROR: bundle java_source contains /type/ (Item); merged contract keyed by '; '-joined godot_owner of ALL bundle owners including the ctype UnlockableContent owners, created manually (upsert_source_api_contract + shard rebuild, slices before contracts).", 'UnlockableContent.makeOutline(PageType,MultiPacker,TextureRegion,boolean,Color,int) live side effects are descriptor ops only; no live Pixmap/atlas/packer object is ported.']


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
        'page': a('String', '    protected void makeOutline(PageType page, MultiPacker packer, TextureRegion region, boolean makeNew, Color outlineColor, int outlineRadius){', 'PageType name the outlined pixmap is added to.'),
        'region': a('Dictionary', '        if(region instanceof AtlasRegion at && region.found()){', 'Region descriptor: is_atlas_region, found, name.'),
        'make_new': a('bool', '            if(!makeNew || !packer.has(name + "-outline")){', 'Whether a separate -outline region is created.'),
        'outline_color': a('Variant', '                    var result = Pixmaps.outline(base, outlineColor, outlineRadius);', 'Outline color descriptor, identity into the outline op.'),
        'outline_radius': a('int', '                    var result = Pixmaps.outline(base, outlineColor, outlineRadius);', 'Outline radius passed to Pixmaps.outline.'),
        'packer_has_outline': a('bool', '            if(!makeNew || !packer.has(name + "-outline")){', 'packer.has(name + "-outline") precomputed; only consulted when make_new.'),
        'register_outlined': a('bool', '                if(packer.registerOutlined(regName)){', 'packer.registerOutlined(regName) precomputed result.'),
        'base': a('Variant', '                    PixmapRegion base = packer.get(region);', 'packer.get(region) precomputed pixmap descriptor.'),
        'result': a('Variant', '                    var result = Pixmaps.outline(base, outlineColor, outlineRadius);', 'Pixmaps.outline precomputed result descriptor.'),
    }
    method_outputs = {
        'ops': a('Array', '                if(packer.registerOutlined(regName)){', 'Descriptor ops in Java order; empty when any guard fails.'),
        'reg_name': a('Variant', '                String regName = name + (makeNew ? "-outline" : "");', 'Region name registered, null when the outer guards fail.'),
        'outlined': a('bool', '                    packer.add(page, regName, result);', 'True only when the outline was generated and added.'),
        'has_checked': a('bool', '            if(!makeNew || !packer.has(name + "-outline")){', 'True only when packer.has was actually consulted (short-circuit pin).'),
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
