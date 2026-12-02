// Re-encode a phone clip for the web: H.264, fixed width, fixed bitrate, no audio, no metadata.
// Build: swiftc -O tools/clip.swift -o tools/.clip
// Use:   tools/.clip <in.mp4> <out.mp4> [width=360] [kbps=700] [maxSeconds=8] [startSeconds=0]
import AVFoundation
import Foundation

let args = CommandLine.arguments
guard args.count >= 3 else { print("usage: clip in out [width] [kbps] [maxSeconds]"); exit(2) }
let src = URL(fileURLWithPath: args[1]), dst = URL(fileURLWithPath: args[2])
let width = args.count > 3 ? Int(args[3])! : 360
let kbps = args.count > 4 ? Int(args[4])! : 700
let maxSeconds = args.count > 5 ? Double(args[5])! : 8
let startSeconds = args.count > 6 ? Double(args[6])! : 0

let asset = AVURLAsset(url: src)
let sem = DispatchSemaphore(value: 0)
var failure: String?
Task {
    do {
        guard let track = try await asset.loadTracks(withMediaType: .video).first else { failure = "no video track"; sem.signal(); return }
        let natural = try await track.load(.naturalSize)
        let transform = try await track.load(.preferredTransform)
        let shown = natural.applying(transform)
        let (w0, h0) = (abs(shown.width), abs(shown.height))
        let outW = min(width, Int(w0)) / 2 * 2
        let outH = Int((Double(outW) * Double(h0) / Double(w0)).rounded()) / 2 * 2
        let duration = try await asset.load(.duration)
        let end = min(CMTimeGetSeconds(duration) - startSeconds, maxSeconds)
        let start = CMTime(seconds: startSeconds, preferredTimescale: 600)

        let reader = try AVAssetReader(asset: asset)
        reader.timeRange = CMTimeRange(start: start, duration: CMTime(seconds: end, preferredTimescale: 600))
        let out = AVAssetReaderTrackOutput(track: track, outputSettings: [kCVPixelBufferPixelFormatTypeKey as String: kCVPixelFormatType_420YpCbCr8BiPlanarVideoRange])
        reader.add(out)

        try? FileManager.default.removeItem(at: dst)
        let writer = try AVAssetWriter(outputURL: dst, fileType: .mp4)
        writer.shouldOptimizeForNetworkUse = true
        // Natural (unrotated) frame dimensions; the transform rotates them for display.
        let rotated = abs(transform.b) == 1
        let encW = rotated ? outH : outW, encH = rotated ? outW : outH
        let input = AVAssetWriterInput(mediaType: .video, outputSettings: [
            AVVideoCodecKey: AVVideoCodecType.h264,
            AVVideoWidthKey: encW, AVVideoHeightKey: encH,
            AVVideoScalingModeKey: AVVideoScalingModeResizeAspectFill,
            AVVideoCompressionPropertiesKey: [
                AVVideoAverageBitRateKey: kbps * 1000,
                AVVideoProfileLevelKey: AVVideoProfileLevelH264MainAutoLevel,
                AVVideoMaxKeyFrameIntervalDurationKey: 2,
            ],
        ])
        input.transform = transform
        input.expectsMediaDataInRealTime = false
        writer.add(input)
        reader.startReading()
        writer.startWriting()
        writer.startSession(atSourceTime: start)
        while reader.status == .reading {
            if input.isReadyForMoreMediaData {
                if let buf = out.copyNextSampleBuffer() { input.append(buf) } else { break }
            } else { try await Task.sleep(nanoseconds: 2_000_000) }
        }
        input.markAsFinished()
        await writer.finishWriting()
        if writer.status != .completed { failure = writer.error?.localizedDescription ?? "write failed" }
        else { print("\(dst.lastPathComponent) \(outW)x\(outH) \(String(format: "%.1f", end))s") }
    } catch { failure = "\(error)" }
    sem.signal()
}
sem.wait()
if let f = failure { print("error: \(f)"); exit(1) }
