import 'dart:math' as math;
import 'package:flutter/material.dart';
import 'source_design.dart';

class SourceAction {
  const SourceAction(this.nodeId, this.label, this.onTap, {this.enabled = true, this.selected, this.hitShiftX = 0});
  final String nodeId, label;
  final VoidCallback onTap;
  final bool enabled;
  final bool? selected;
  final double hitShiftX;
}

/// Invisible source-bound hit region; selected state is a derived visual state.
class SourceActionRegion extends StatelessWidget {
  const SourceActionRegion({super.key, required this.node, required this.action,
    required this.x, required this.y, required this.scale});
  final DesignNode node;
  final SourceAction action;
  final double x, y, scale;
  @override
  Widget build(BuildContext context) {
    final box = node['box'] as DesignNode;
    final width = math.max(44.0, number(box['w']) * scale);
    final height = math.max(44.0, number(box['h']) * scale);
    return Positioned(left: (number(box['x']) - x) * scale - (width - number(box['w']) * scale) / 2 + action.hitShiftX * scale + action.hitShiftX.sign * math.max(0, 22 * (1 - scale)),
      top: (number(box['y']) - y) * scale - math.max(0, height - number(box['h']) * scale) / 2,
      width: width, height: height,
      child: Semantics(button: true, label: action.label, enabled: action.enabled, selected: action.selected,
        child: GestureDetector(key: ValueKey('action-${action.nodeId}'),
          behavior: HitTestBehavior.opaque, onTap: action.enabled ? action.onTap : null,
            child: action.selected == true ? DecoratedBox(decoration: BoxDecoration(
              color: Theme.of(context).colorScheme.primary.withValues(alpha: 0.2), borderRadius: BorderRadius.circular(22))) : const SizedBox.expand())));
  }
}

/// Reject stale bindings instead of silently leaving a new design control inert.
Map<String, DesignNode> bindSourceActions(DesignNode root, List<SourceAction> actions) {
  final nodes = <String, DesignNode>{};
  void walk(DesignNode node) {
    final id = node['id'] as String;
    if (nodes.containsKey(id)) throw StateError('Duplicate source node: $id');
    nodes[id] = node;
    for (final child in node['children'] as List? ?? []) { walk(child as DesignNode); }
  }
  walk(root);
  final seen = <String>{};
  for (final action in actions) {
    if (!nodes.containsKey(action.nodeId) || !seen.add(action.nodeId)
        || action.label.trim().isEmpty || !action.hitShiftX.isFinite) {
      throw StateError('Missing, duplicate or invalid source action: ${action.nodeId}');
    }
  }
  return nodes;
}
