// logo3d.js: extrude an official SVG logo into a 3D metal logo with three.js. Seekable (deterministic).
// Usage inside a film (ES module, needs the importmap from templates/three-importmap.html):
//   import { logo3d } from './logo3d.js';
//   const L = await logo3d({ svgUrl: 'assets/logo.svg', canvas: document.querySelector('#gl'),
//                            depth: 18, metal: 'chrome' /* 'gold' | 'chrome' | hex */ });
//   L.render({ rotY: 0.3, rotX: 0, scale: 1, z: 0, light: 0.5 });   // call from __seek(t)
//   env: 'studio' (default, high-contrast chrome bands) or 'room' (soft, even).
//   svgText: pass the SVG markup instead of svgUrl when rendering from file:// (fetch is blocked there).
//   L.parts  -> one THREE.Group per SVG shape (index = SVG order), so letters can animate separately.
import * as THREE from 'three';
import { SVGLoader } from 'three/addons/loaders/SVGLoader.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';

// Dark studio with bright soft-box strips: gives real chrome its hard light/dark bands.
function studioEnv() {
  const s = new THREE.Scene(); s.background = new THREE.Color(0x050505);
  const strip = (w, h, x, y, z, ry, rx, k) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color: new THREE.Color(k, k, k), side: THREE.DoubleSide }));
    m.position.set(x, y, z); m.rotation.set(rx, ry, 0); s.add(m); };
  strip(14, 1.2, 0, 5, -2, 0, Math.PI / 2.4, 6);      // overhead bar
  strip(1.4, 10, -7, 0, 2, Math.PI / 2.2, 0, 3.5);    // left tall soft-box
  strip(1.0, 10, 7, 0, 1, -Math.PI / 2.2, 0, 2.2);    // right rim
  strip(12, 0.5, 0, -3, 6, 0, -Math.PI / 3, 1.6);     // floor bounce line
  strip(16, 4.5, 0, 2.6, 8, Math.PI, 0, 4.0);        // big soft-box behind camera (upper half) -> bright top of faces
  strip(16, 1.2, 0, -1.6, 8, Math.PI, 0, 1.1);       // dimmer lower band -> chrome 'horizon' line
  strip(16, 2, 0, -4, 8, Math.PI, 0, 2.4);           // bright floor reflection -> light bottom edge
  return s;
}
const METALS = { chrome: [0xf2f2f2, 0.06], gold: [0xd4af37, 0.22], silver: [0xc0c0c0, 0.2] };

export async function logo3d({ svgUrl, svgText, canvas, width = 1080, height = 1920, depth = 16, bevel = 2.2, metal = 'chrome', fov = 30, env = 'studio' }) {
  const r = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, preserveDrawingBuffer: true });
  r.setSize(width, height, false); r.setPixelRatio(1);
  r.toneMapping = THREE.ACESFilmicToneMapping; r.toneMappingExposure = 1.2;
  const scene = new THREE.Scene();
  const pm = new THREE.PMREMGenerator(r);
  scene.environment = pm.fromScene(env === 'room' ? new RoomEnvironment() : studioEnv(), 0.02).texture;
  const cam = new THREE.PerspectiveCamera(fov, width / height, 1, 20000);

  const [col, rough] = METALS[metal] || [new THREE.Color(metal).getHex(), 0.15];
  const mat = new THREE.MeshStandardMaterial({ color: col, metalness: 1, roughness: rough, envMapIntensity: 1.6 });
  const key = new THREE.DirectionalLight(0xffffff, 1.2); key.position.set(-300, 400, 600); scene.add(key);

  const data = new SVGLoader().parse(svgText || await (await fetch(svgUrl)).text());
  const root = new THREE.Group(); const parts = [];
  data.paths.forEach(p => {
    const fill = p.userData.style.fill;
    if (!fill || fill === 'none') return;           // skip hairline strokes
    const g = new THREE.Group();
    SVGLoader.createShapes(p).forEach(sh => {
      const geo = new THREE.ExtrudeGeometry(sh, { depth, bevelEnabled: true, bevelThickness: bevel, bevelSize: bevel * .7, bevelSegments: 4, curveSegments: 24 });
      g.add(new THREE.Mesh(geo, mat));
    });
    root.add(g); parts.push(g);
  });
  // centre, flip Y (SVG is y-down)
  const box = new THREE.Box3().setFromObject(root), c = box.getCenter(new THREE.Vector3()), size = box.getSize(new THREE.Vector3());
  root.children.forEach(g => g.children.forEach(m => m.geometry.translate(-c.x, -c.y, -depth / 2)));
  // re-centre each part on its own pivot so letters can rotate/scale in place
  parts.forEach(g => { const b = new THREE.Box3().setFromObject(g).getCenter(new THREE.Vector3()); g.children.forEach(m => m.geometry.translate(-b.x, -b.y, 0)); g.position.copy(b); g.userData.home = b.clone(); });
  const pivot = new THREE.Group(); pivot.add(root); root.scale.set(1, -1, 1); scene.add(pivot);
  const dist = (size.x * 1.25) / (2 * Math.tan(THREE.MathUtils.degToRad(fov) / 2) * (width / height));
  cam.position.set(0, 0, dist); cam.lookAt(0, 0, 0);

  function render({ rotY = 0, rotX = 0, rotZ = 0, scale = 1, z = 0, light = 0.5 } = {}) {
    pivot.rotation.set(rotX, rotY, rotZ); pivot.scale.setScalar(scale); pivot.position.z = z;
    key.position.set(-600 + 1200 * light, 400, 600);   // sweep the key light for a moving highlight
    r.render(scene, cam);
  }
  return { render, parts, scene, camera: cam, renderer: r, size, THREE };
}
