import AVFoundation
import AppKit
let a = CommandLine.arguments, dir = a[1], wav = a[2], out = URL(fileURLWithPath: a[3]), fps = Int32(a[4])!, rate = Int(a[5])!
let tmp = URL(fileURLWithPath: a[1] + "/../v.mov"); for u in [tmp, out] { try? FileManager.default.removeItem(at: u) }
let fs = try FileManager.default.contentsOfDirectory(atPath: dir).filter { $0.hasSuffix(".jpg") }.sorted()
let w = try AVAssetWriter(outputURL: tmp, fileType: .mov)
let vi = AVAssetWriterInput(mediaType: .video, outputSettings: [AVVideoCodecKey: AVVideoCodecType.h264, AVVideoWidthKey: 1920, AVVideoHeightKey: 1080, AVVideoCompressionPropertiesKey: [AVVideoAverageBitRateKey: rate, AVVideoProfileLevelKey: AVVideoProfileLevelH264HighAutoLevel, AVVideoMaxKeyFrameIntervalKey: 60]])
let ad = AVAssetWriterInputPixelBufferAdaptor(assetWriterInput: vi, sourcePixelBufferAttributes: [kCVPixelBufferPixelFormatTypeKey as String: kCVPixelFormatType_32ARGB, kCVPixelBufferWidthKey as String: 1920, kCVPixelBufferHeightKey as String: 1080])
w.add(vi); w.startWriting(); w.startSession(atSourceTime: .zero)
for (i, f) in fs.enumerated() { autoreleasepool {
  while !vi.isReadyForMoreMediaData { usleep(1500) }
  let im = NSBitmapImageRep(data: try! Data(contentsOf: URL(fileURLWithPath: dir + "/" + f)))!.cgImage!
  var pb: CVPixelBuffer?; CVPixelBufferPoolCreatePixelBuffer(nil, ad.pixelBufferPool!, &pb); CVPixelBufferLockBaseAddress(pb!, [])
  let c = CGContext(data: CVPixelBufferGetBaseAddress(pb!), width: 1920, height: 1080, bitsPerComponent: 8, bytesPerRow: CVPixelBufferGetBytesPerRow(pb!), space: CGColorSpace(name: CGColorSpace.sRGB)!, bitmapInfo: CGImageAlphaInfo.noneSkipFirst.rawValue)!
  c.draw(im, in: CGRect(x: 0, y: 0, width: 1920, height: 1080)); CVPixelBufferUnlockBaseAddress(pb!, [])
  ad.append(pb!, withPresentationTime: CMTime(value: Int64(i), timescale: fps)) } }
vi.markAsFinished(); let s = DispatchSemaphore(value: 0); w.finishWriting { s.signal() }; s.wait()
let comp = AVMutableComposition(), v = AVURLAsset(url: tmp), au = AVURLAsset(url: URL(fileURLWithPath: wav)), len = CMTime(value: Int64(fs.count), timescale: fps)
try comp.addMutableTrack(withMediaType: .video, preferredTrackID: 1)!.insertTimeRange(CMTimeRange(start: .zero, duration: len), of: v.tracks(withMediaType: .video)[0], at: .zero)
try comp.addMutableTrack(withMediaType: .audio, preferredTrackID: 2)!.insertTimeRange(CMTimeRange(start: .zero, duration: min(len, au.duration)), of: au.tracks(withMediaType: .audio)[0], at: .zero)
let e = AVAssetExportSession(asset: comp, presetName: AVAssetExportPresetPassthrough)!; e.outputURL = out; e.outputFileType = .mp4; e.shouldOptimizeForNetworkUse = true
e.exportAsynchronously { s.signal() }; s.wait(); print(e.status == .completed ? "ok" : "FAILED \(String(describing: e.error))")
let r = AVURLAsset(url: out); print(r.duration.seconds, r.tracks.map { "\($0.mediaType.rawValue) \($0.estimatedDataRate)" })
let g = AVAssetImageGenerator(asset: r); g.requestedTimeToleranceBefore = .zero; g.requestedTimeToleranceAfter = .zero
for (k, t) in [4.6, 14.35, 30.9, 41.0].enumerated() { try NSBitmapImageRep(cgImage: g.copyCGImage(at: CMTime(seconds: t, preferredTimescale: 600), actualTime: nil)).representation(using: .jpeg, properties: [:])!.write(to: URL(fileURLWithPath: dir + "/../still\(k).jpg")) }
