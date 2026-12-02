// Save stills from a video: tools/.frames <in> <outdir> <seconds...> (JPEG, max 960px). Build: swiftc -O tools/frames.swift -o tools/.frames
import AVFoundation
import AppKit
let a = CommandLine.arguments; let asset = AVURLAsset(url: URL(fileURLWithPath: a[1])); let out = a[2]
let gen = AVAssetImageGenerator(asset: asset); gen.appliesPreferredTrackTransform = true; gen.maximumSize = CGSize(width: 960, height: 960)
gen.requestedTimeToleranceBefore = .zero; gen.requestedTimeToleranceAfter = CMTime(seconds: 0.5, preferredTimescale: 600)
for t in a[3...].compactMap(Double.init) {
  let sem = DispatchSemaphore(value: 0)
  gen.generateCGImageAsynchronously(for: CMTime(seconds: t, preferredTimescale: 600)) { img, _, _ in
    if let img = img, let d = NSBitmapImageRep(cgImage: img).representation(using: .jpeg, properties: [:]) { try? d.write(to: URL(fileURLWithPath: "\(out)/f\(Int(t)).jpg")) }
    sem.signal() }
  sem.wait()
}
