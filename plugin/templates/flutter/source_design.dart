// Experimental source projection for design trials, not a production UI generator.
import 'package:flutter/material.dart';

typedef DesignNode = Map<String, dynamic>;
double number(dynamic value) => (value as num).toDouble();

Color sourceColor(Map<String, dynamic> value) {
  final hex = (value['hex'] as String).replaceFirst('#', '');
  if (hex.length != 6) throw FormatException('Explicit RGB source color required');
  return Color(int.parse('ff$hex', radix: 16))
      .withValues(alpha: number(value['opacity'] ?? 1));
}

class SourceNode extends StatelessWidget {
  const SourceNode({super.key, required this.node, required this.assets, this.scale = 1,
    this.corrections = const {}, this.textRunCandidates = const {}, this.assetGeometryCandidates = const {}});
  final DesignNode node;
  final Map<String, dynamic> assets;
  final double scale;
  final Map<String, dynamic> corrections;
  final Map<String, dynamic> textRunCandidates;
  final Map<String, dynamic> assetGeometryCandidates;

  @override
  Widget build(BuildContext context) {
    final box = node['box'] as Map<String, dynamic>;
    final width = number(box['w']) * scale;
    final height = number(box['h']) * scale;
    Widget? foreground;
    double? assetWidth, assetHeight;
    double assetLeft = 0, assetTop = 0;
    if (node.containsKey('text')) {
      final font = node['font'] as Map<String, dynamic>;
      final candidate = textRunCandidates[node['id']];
      final runs = candidate is Map ? candidate['runs'] as List? : null;
      if (candidate != null && (candidate is! Map
          || candidate['status'] != 'candidate-pending-review'
          || candidate['sourceText'] != node['text']
          || (candidate['reason'] as String?)?.trim().isNotEmpty != true
          || !RegExp(r'^[a-f0-9]{64}$').hasMatch(candidate['sourceSha256'] as String? ?? '')
          || !RegExp(r'^[a-f0-9]{64}$').hasMatch(candidate['referenceSha256'] as String? ?? '')
          || runs == null || runs.isEmpty
          || runs.map((r) => r['text']).join() != node['text']
          || runs.any((r) => r['size'] is! num || !number(r['size']).isFinite || number(r['size']) <= 0 || number(r['size']) > 200))) {
        throw StateError('Unbound text-run candidate for ${node['id']}');
      }
      if (font['size'] is! num && runs == null) throw StateError('Missing source font size for ${node['id']}');
      final size = runs == null ? number(font['size']) : number(runs.first['size']);
      final lineHeight = font['lineHeight'];
      final lines = (node['text'] as String).split('\n').length;
      var spacing = number(font['letterSpacing'] ?? 0);
      final correction = corrections[node['id']];
      if (correction != null) {
        if (correction is! Map || correction['property'] != 'font.letterSpacing'
            || correction['status'] != 'candidate-pending-review'
            || correction['sourceValue'] is! num || correction['value'] is! num
            || (spacing - number(correction['sourceValue'])).abs() > 0.000001
            || (correction['reason'] as String?)?.trim().isNotEmpty != true
            || !RegExp(r'^[a-f0-9]{64}$').hasMatch(correction['referenceSha256'] as String? ?? '')) {
          throw StateError('Unbound or stale visual correction for ${node['id']}');
        }
        spacing = number(correction['value']);
        if (!spacing.isFinite || spacing.abs() > 10) throw StateError('Invalid visual correction');
      }
      foreground = runs == null ? Text(node['text'] as String,
          textAlign: switch (font['align']) {
            'CENTER' => TextAlign.center,
            'RIGHT' => TextAlign.right,
            _ => TextAlign.left,
          },
          style: TextStyle(
              fontFamily: font['family'] as String,
              fontSize: size * scale,
              fontWeight: FontWeight.values[((number(font['weight'] ?? 400) / 100).round() - 1).clamp(0, 8)],
              height: lineHeight is num && lineHeight > 0 ? lineHeight / size : number(box['h']) / size / lines,
              letterSpacing: spacing * scale,
              color: sourceColor(node['color'] as Map<String, dynamic>)),
          maxLines: node['maxLines'] as int?, overflow: node['maxLines']==null?TextOverflow.visible:TextOverflow.ellipsis) : Text.rich(TextSpan(children: [
          for (final run in runs) TextSpan(text: run['text'] as String,
            style: TextStyle(fontSize: number(run['size']) * scale))]),
        style: TextStyle(fontFamily: font['family'] as String, fontSize: size * scale,
          fontWeight: FontWeight.values[((number(font['weight'] ?? 400) / 100).round() - 1).clamp(0, 8)],
          height: number(box['h']) / size / lines, letterSpacing: spacing * scale,
          color: sourceColor(node['color'] as Map<String, dynamic>)), maxLines: node['maxLines'] as int?, overflow: node['maxLines']==null?TextOverflow.visible:TextOverflow.ellipsis);
    } else if (node.containsKey('asset') || node.containsKey('assets')) {
      final source = node['asset'] ?? (node['assets'] as Map).values.first;
      final path = assets[source];
      if (path is! String) throw StateError('Unbound source asset: $source');
      final geometry = assetGeometryCandidates[node['id']];
      if (geometry != null) {
        if (geometry is! Map || geometry['asset'] != source
            || !['export-intrinsic-top-left', 'export-intrinsic-centered'].contains(geometry['policy'])
            || geometry['status'] != 'candidate-pending-review'
            || geometry['sourceWidth'] != box['w'] || geometry['sourceHeight'] != box['h']
            || geometry['width'] is! num || geometry['height'] is! num
            || !number(geometry['width']).isFinite || !number(geometry['height']).isFinite
            || number(geometry['width']) <= 0 || number(geometry['height']) <= 0) {
          throw StateError('Unbound asset geometry candidate for ${node['id']}');
        }
        assetWidth = number(geometry['width']) * scale;
        assetHeight = number(geometry['height']) * scale;
        if (geometry['policy'] == 'export-intrinsic-centered') {
          assetLeft = (width - assetWidth) / 2; assetTop = (height - assetHeight) / 2;
        }
      }
      foreground = Image.asset(path, fit: BoxFit.fill, width: assetWidth ?? width, height: assetHeight ?? height,
          excludeFromSemantics: true);
    }
    final children = (node['children'] as List<dynamic>? ?? []).cast<DesignNode>();
    final fills = (node['fills'] as List<dynamic>? ?? []);
    final fill = fills.isNotEmpty && (fills.first as Map).containsKey('hex')
        ? sourceColor(Map<String, dynamic>.from(fills.first as Map)) : null;
    final rawRadius = node['cornerRadius'];
    final borderRadius = rawRadius is Map ? BorderRadius.only(
      topLeft: Radius.circular(number(rawRadius['t']) * scale),
      topRight: Radius.circular(number(rawRadius['r']) * scale),
      bottomRight: Radius.circular(number(rawRadius['b']) * scale),
      bottomLeft: Radius.circular(number(rawRadius['l']) * scale))
      : BorderRadius.circular(number(rawRadius ?? 0) * scale);
    final strokes = node['strokes'] as List<dynamic>? ?? [];
    final border = strokes.isNotEmpty && node['strokeWeight'] is num
      ? Border.all(color: sourceColor(Map<String, dynamic>.from(strokes.first as Map)),
          width: number(node['strokeWeight']) * scale) : null;
    Widget result = SizedBox(width: width, height: height,
      child: DecoratedBox(decoration: BoxDecoration(color: fill, border: border,
        borderRadius: borderRadius),
        child: Stack(clipBehavior: Clip.none, children: [
          if (foreground != null)
            if (assetWidth != null) Positioned(left: assetLeft, top: assetTop, width: assetWidth, height: assetHeight, child: foreground)
            else Positioned.fill(child: foreground),
          for (final child in children)
            Positioned(
              left: (number(child['box']['x']) - number(box['x'])) * scale,
              top: (number(child['box']['y']) - number(box['y'])) * scale,
              child: SourceNode(node: child, assets: assets, scale: scale, corrections: corrections, textRunCandidates: textRunCandidates, assetGeometryCandidates: assetGeometryCandidates)),
        ])));
    if (borderRadius != BorderRadius.zero) result = ClipRRect(borderRadius: borderRadius, child: result);
    return result;
  }
}
