// Deterministic PDF asset rasterization for Flutter; never rasterize whole screen references.
import AppKit
import PDFKit

guard CommandLine.arguments.count == 4,
      let scale = Double(CommandLine.arguments[3]), scale >= 1, scale <= 4 else {
    fputs("Usage: render_pdf_asset input.pdf output.png scale(1..4)\n", stderr)
    exit(1)
}
let input = URL(fileURLWithPath: CommandLine.arguments[1])
let output = URL(fileURLWithPath: CommandLine.arguments[2])
guard let document = PDFDocument(url: input), document.pageCount == 1,
      let page = document.page(at: 0) else {
    fputs("A readable, single-page PDF asset is required\n", stderr)
    exit(1)
}
let box = page.bounds(for: .mediaBox)
let width = Int(ceil(box.width * scale)), height = Int(ceil(box.height * scale))
guard width > 0, height > 0, width <= 8192, height <= 8192,
      let bitmap = NSBitmapImageRep(bitmapDataPlanes: nil, pixelsWide: width,
          pixelsHigh: height, bitsPerSample: 8, samplesPerPixel: 4, hasAlpha: true,
          isPlanar: false, colorSpaceName: .deviceRGB, bytesPerRow: 0, bitsPerPixel: 0),
      let context = NSGraphicsContext(bitmapImageRep: bitmap) else { exit(1) }
NSGraphicsContext.saveGraphicsState()
NSGraphicsContext.current = context
let cg = context.cgContext
cg.clear(CGRect(x: 0, y: 0, width: width, height: height))
cg.scaleBy(x: scale, y: scale)
cg.translateBy(x: -box.origin.x, y: -box.origin.y)
page.draw(with: .mediaBox, to: cg)
NSGraphicsContext.restoreGraphicsState()
guard let data = bitmap.representation(using: .png, properties: [:]) else { exit(1) }
do { try data.write(to: output, options: .atomic) }
catch { fputs("PNG write failed\n", stderr); exit(1) }
print("\(width)x\(height)")
