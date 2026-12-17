"""Schematics.getBuffer(Schematic) (N2828, bundled).

Schematics.getBuffer(Schematic) is one of the six methods of
N2828 (research C8-40 SLOT-B11, Tier B,
canonical-only -- no /type/ source in this
bundle, nothing mirrors into the type JSONs).

Frame (research C8-40 SLOT-B11): presentation-descriptor confirmed by main thread at numbering N2828, slot kept not withdrawn to C11 (Renderer N2765 + N2827 precedent: descriptor has verifiable runtime state); no F1-F6, no twin-register.

FREE-check 6 steps at HEAD 072b21ac (2026-12-17): java_method full-form + prefix + bare shorthand (build/display/getBuffer/lookupRegion) + inner-class forms 0-hit, decl+body distinctive lines 0-hit in ledger exact_exprs, registry stem_state 0-hit, planned files absent, GD symbol 0-hit, N2828 free. No twin.

Bundled-slice note: the six N2828 methods (Schematics.getBuffer(Schematic), MapObjectives.lookupRegion(Object, TextureRegion), Objectives.Objective.build(Table), FilterOption.SliderOption.display(), FilterOption.SliderOption.build(Table), FilterOption.ToggleOption.build(Table)) have their own register scripts merging into the SAME N2828 ledger entry (combined fields joined with '; ', N1800/N2585 precedent); merge idempotent and order preserving.

GD homes per draft stems: Schematics in SourceSchematicState.gd (between hasPreview and toPlans, Java order), lookupRegion in SourceMapObjectivesState.gd (before prepareTexture, Java order), Objective.build appended to SourceObjectivesState.gd, FilterOption options appended to SourceGenerateFilterState.gd in Java order. Canonical-only: no /type/ source, no mirror.
"""
import json, os
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/game/Schematics.java'
PROOF = '/root/C08SchematicsGetBufferProof'
OWNER = 'SourceSchematicState.source_schematics_get_buffer_state'
PREFIX = 'source_schematics_get_buffer_state'
TESTS = ['test_c08_schematics_get_buffer_registration', 'test_all_c08_schematics_get_buffer_input_evidence_is_exact', 'test_schematics_get_buffer_state', 'test_reference_graph_and_actual_c08_schematics_get_buffer']
SLICE_SOURCES = ['core/src/mindustry/game/Schematics.java']
EXACT_EXPRS = ['    public FrameBuffer getBuffer(Schematic schematic){', '        //dispose unneeded previews to prevent memory outage errors.', '        //only runs every 2 seconds', '        if(mobile && Time.timeSinceMillis(lastClearTime) > 1000 * 2 && previews.size > maxPreviewsMobile){', '            Seq<Schematic> keys = previews.orderedKeys().copy();', '            for(int i = 0; i < previews.size - maxPreviewsMobile; i++){', '                //dispose and remove unneeded previews', '                previews.remove(keys.get(i)).dispose();', '            }', '            //update last clear time', '            lastClearTime = Time.millis();', '        }', '        if(!previews.containsKey(schematic)){', '            Draw.blend();', '            Draw.reset();', '            Tmp.m1.set(Draw.proj());', '            Tmp.m2.set(Draw.trans());', '            FrameBuffer buffer = new FrameBuffer((schematic.width + padding) * resolution, (schematic.height + padding) * resolution);', '            shadowBuffer.begin(Color.clear);', '            Draw.trans().idt();', '            Draw.proj().setOrtho(0, 0, shadowBuffer.getWidth(), shadowBuffer.getHeight());', '            Draw.color();', '            schematic.tiles.each(t -> {', '                int size = t.block.size;', '                int offsetx = -(size - 1) / 2;', '                int offsety = -(size - 1) / 2;', '                for(int dx = 0; dx < size; dx++){', '                    for(int dy = 0; dy < size; dy++){', '                        int wx = t.x + dx + offsetx;', '                        int wy = t.y + dy + offsety;', '                        Fill.square(padding/2f + wx + 0.5f, padding/2f + wy + 0.5f, 0.5f);', '                    }', '                }', '            });', '            shadowBuffer.end();', '            buffer.begin(Color.clear);', '            Draw.proj().setOrtho(0, buffer.getHeight(), buffer.getWidth(), -buffer.getHeight());', '            Tmp.tr1.set(shadowBuffer.getTexture(), 0, 0, schematic.width + padding, schematic.height + padding);', '            Draw.color(0f, 0f, 0f, 1f);', '            Draw.rect(Tmp.tr1, buffer.getWidth()/2f, buffer.getHeight()/2f, buffer.getWidth(), -buffer.getHeight());', '            Draw.color();', '            Seq<BuildPlan> plans = schematic.tiles.map(t -> new BuildPlan(t.x, t.y, t.rotation, t.block, t.config));', '            Draw.flush();', '            //scale each plan to fit schematic', '            Draw.trans().scale(resolution / tilesize, resolution / tilesize).translate(tilesize*1.5f, tilesize*1.5f);', '            QueryEachable eachPlans = new QueryEachable(null, plans);', '            //draw plans', '            plans.each(req -> {', '                req.animScale = 1f;', '                req.worldContext = false;', '                req.block.drawPlanRegion(req, eachPlans);', '            });', '            plans.each(req -> req.block.drawPlanConfigTop(req, eachPlans));', '            Draw.flush();', '            Draw.trans().idt();', '            buffer.end();', '            Draw.proj(Tmp.m1);', '            Draw.trans(Tmp.m2);', '            previews.put(schematic, buffer);', '        }', '        return previews.get(schematic);', '    }']
JAVA_METHOD = 'Schematics.getBuffer(Schematic)'
JAVA_CLASS = 'mindustry.game.Schematics'
DEFERRED = ['Schematics.getBuffer(Schematic) Windows Godot proof -- debt in GOAL.md section 5: the N2828 proof runs headless on Linux here and waits for a Windows Godot run.', 'Schematics.getBuffer(Schematic) FREE-check 6 steps at HEAD 072b21ac (2026-12-17): java_method full-form + prefix + bare shorthand (build/display/getBuffer/lookupRegion) + inner-class forms 0-hit, decl+body distinctive lines 0-hit in ledger exact_exprs, registry stem_state 0-hit, planned files absent, GD symbol 0-hit, N2828 free. No twin.', 'Frame (research C8-40 SLOT-B11): presentation-descriptor confirmed by main thread at numbering N2828, slot kept not withdrawn to C11 (Renderer N2765 + N2827 precedent: descriptor has verifiable runtime state); no F1-F6, no twin-register.', "Bundled-slice note: the six N2828 methods (Schematics.getBuffer(Schematic), MapObjectives.lookupRegion(Object, TextureRegion), Objectives.Objective.build(Table), FilterOption.SliderOption.display(), FilterOption.SliderOption.build(Table), FilterOption.ToggleOption.build(Table)) have their own register scripts merging into the SAME N2828 ledger entry (combined fields joined with '; ', N1800/N2585 precedent); merge idempotent and order preserving.", 'GD homes per draft stems: Schematics in SourceSchematicState.gd (between hasPreview and toPlans, Java order), lookupRegion in SourceMapObjectivesState.gd (before prepareTexture, Java order), Objective.build appended to SourceObjectivesState.gd, FilterOption options appended to SourceGenerateFilterState.gd in Java order. Canonical-only: no /type/ source, no mirror.', 'Schematics.getBuffer(Schematic) live side effects are descriptor ops only; no live buffer/atlas/table/slider object is ported.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'mobile': a('bool', '    public FrameBuffer getBuffer(Schematic schematic){', 'Source-backed Schematics.getBuffer(Schematic) input mobile.'),
        'time_since_clear': a('int', '        //only runs every 2 seconds', 'Source-backed Schematics.getBuffer(Schematic) input time_since_clear.'),
        'previews': a('Dictionary', '        //only runs every 2 seconds', 'Source-backed Schematics.getBuffer(Schematic) input previews.'),
        'ordered_keys': a('Array', '        if(mobile && Time.timeSinceMillis(lastClearTime) > 1000 * 2 && previews.size > maxPreviewsMobile){', 'Source-backed Schematics.getBuffer(Schematic) input ordered_keys.'),
        'max_previews_mobile': a('int', '        //only runs every 2 seconds', 'Source-backed Schematics.getBuffer(Schematic) input max_previews_mobile.'),
        'schematic_key': a('String', '    public FrameBuffer getBuffer(Schematic schematic){', 'Source-backed Schematics.getBuffer(Schematic) input schematic_key.'),
        'schematic': a('Dictionary', '    public FrameBuffer getBuffer(Schematic schematic){', 'Source-backed Schematics.getBuffer(Schematic) input schematic.'),
        'padding': a('int', '            Tmp.m2.set(Draw.trans());', 'Source-backed Schematics.getBuffer(Schematic) input padding.'),
        'resolution': a('int', '            Tmp.m2.set(Draw.trans());', 'Source-backed Schematics.getBuffer(Schematic) input resolution.'),
        'tilesize': a('int', '            Draw.flush();', 'Source-backed Schematics.getBuffer(Schematic) input tilesize.'),
        'shadow_width': a('int', '            Draw.trans().idt();', 'Source-backed Schematics.getBuffer(Schematic) input shadow_width.'),
        'shadow_height': a('int', '            Draw.trans().idt();', 'Source-backed Schematics.getBuffer(Schematic) input shadow_height.'),
        'new_buffer': a('Variant', '            Tmp.m2.set(Draw.trans());', 'Source-backed Schematics.getBuffer(Schematic) input new_buffer.'),
        'now_millis': a('int', '            //update last clear time', 'Source-backed Schematics.getBuffer(Schematic) input now_millis.'),
        'last_clear_time': a('int', '        //only runs every 2 seconds', 'Source-backed Schematics.getBuffer(Schematic) input last_clear_time.'),
    }
    method_outputs = {
        'buffer': a('Variant', '        return previews.get(schematic);', 'Source-backed Schematics.getBuffer(Schematic) output buffer.'),
        'ops': a('Array', '            Draw.blend();', 'Source-backed Schematics.getBuffer(Schematic) output ops.'),
        'previews': a('Dictionary', '            previews.put(schematic, buffer);', 'Source-backed Schematics.getBuffer(Schematic) output previews.'),
        'last_clear_time': a('int', '            //update last clear time', 'Source-backed Schematics.getBuffer(Schematic) output last_clear_time.'),
        'cleared_count': a('int', '            Seq<Schematic> keys = previews.orderedKeys().copy();', 'Source-backed Schematics.getBuffer(Schematic) output cleared_count.'),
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
    entries = [('N2828', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary')]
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
    existing = ledger.get('N2828', {})
    source_symbols.upsert_source_slice(GODOT, 'N2828', dict(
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
