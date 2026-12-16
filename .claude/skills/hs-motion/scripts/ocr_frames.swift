// Apple Vision OCR (local, free). Usage: ocr_frames <dir-with-jpgs>
// Prints one JSON object per image: {"f": name, "t": [[text, x, y, w, h, conf], ...]}
// Coordinates are normalized, origin TOP-left.
import Foundation
import Vision
import AppKit
let dir = CommandLine.arguments[1]
let files = (try! FileManager.default.contentsOfDirectory(atPath: dir)).filter { $0.hasSuffix(".jpg") || $0.hasSuffix(".png") }.sorted()
for f in files {
    let url = URL(fileURLWithPath: dir).appendingPathComponent(f)
    guard let img = NSImage(contentsOf: url), let cg = img.cgImage(forProposedRect: nil, context: nil, hints: nil) else { continue }
    let req = VNRecognizeTextRequest()
    req.recognitionLevel = .accurate
    req.usesLanguageCorrection = false
    req.minimumTextHeight = 0.012
    try? VNImageRequestHandler(cgImage: cg, options: [:]).perform([req])
    var out: [[Any]] = []
    for o in req.results ?? [] {
        guard let c = o.topCandidates(1).first else { continue }
        let b = o.boundingBox
        out.append([c.string, b.minX, 1 - b.maxY, b.width, b.height, c.confidence])
    }
    let d = try! JSONSerialization.data(withJSONObject: ["f": f, "t": out])
    print(String(data: d, encoding: .utf8)!)
}
