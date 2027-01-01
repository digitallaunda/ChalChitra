// Subject cut-out with macOS Vision (free, on-device, no third-party code).   swift cutout.swift <in image> <out.png>
import Foundation
import Vision
import CoreImage
import AppKit
let a = CommandLine.arguments
guard a.count == 3, let img = CIImage(contentsOf: URL(fileURLWithPath: a[1])) else { print("usage: cutout.swift <in> <out.png>"); exit(1) }
let req = VNGenerateForegroundInstanceMaskRequest()
let h = VNImageRequestHandler(ciImage: img)
do { try h.perform([req]) } catch { print("vision failed: \(error)"); exit(1) }
guard let r = req.results?.first else { print("no subject found in the image"); exit(2) }
do {
  let buf = try r.generateMaskedImage(ofInstances: r.allInstances, from: h, croppedToInstancesExtent: false)
  let out = CIImage(cvPixelBuffer: buf)
  let ctx = CIContext()
  try ctx.writePNGRepresentation(of: out, to: URL(fileURLWithPath: a[2]), format: .RGBA8, colorSpace: CGColorSpace(name: CGColorSpace.sRGB)!)
  print("cut-out written: \(a[2])")
} catch { print("could not write: \(error)"); exit(1) }
