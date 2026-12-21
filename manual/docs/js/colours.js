// Colours page: the machine in an orthographic view with drawn edges.
// The model (tools/export_colours_glb.py) has one node per '<module>/<colour group>'.
import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { toCreasedNormals } from 'three/addons/utils/BufferGeometryUtils.js';
import { LineSegments2 } from 'three/addons/lines/LineSegments2.js';
import { LineSegmentsGeometry } from 'three/addons/lines/LineSegmentsGeometry.js';
import { LineMaterial } from 'three/addons/lines/LineMaterial.js';

const FILAMENT = [
  ['Black', '#1a1a1a'], ['White', '#efefea'], ['Grey', '#8a8d91'], ['Lipstick red', '#cc0000'], ['Tiger red', '#ff0015'],
  ['Orange', '#ff7a00'], ['Yellow', '#ffd400'], ['Purple', '#7b3fb0'], ['Blue', '#1f5fbf'], ['Green', '#2e8b3e']
];
const BOX = [['Yellow', '#e0b040'], ['Blue', '#26409a'], ['Grey', '#5f5c63'], ['Red', '#c23a38'], ['Green', '#1f6b4a']];
const colours = { box: '#e0b040', 'printed-main': '#1a1a1a', 'printed-accent': '#cc0000', 'printed-tpu': '#1a1a1a' };

const holder = document.getElementById('pl-viewer');
const parts = [];   // { module, group, mesh, lines, outline }
let render = () => {};

function paint(p, colour) {
  const c = p.mesh.material.color.set(colour);
  const s = c.getHSL({}, THREE.SRGBColorSpace);
  // Edges stay visible on every colour: dark lines on light parts, light lines on dark ones.
  p.lines.material.color.set(s.l < 0.22 ? '#77777c' : '#1c1c1e');
}

function setColour(group, colour) {
  colours[group] = colour;
  parts.filter((p) => p.group === group).forEach((p) => paint(p, colour));
  render();
}

document.querySelectorAll('.pl-group').forEach((g) => {
  const group = g.dataset.material, row = g.querySelector('.pl-swatches');
  const name = document.createElement('output');
  const choose = (el, label, colour) => {
    row.querySelectorAll('.on').forEach((x) => x.classList.remove('on'));
    el.classList.add('on');
    name.textContent = label;
    setColour(group, colour);
  };
  (group === 'box' ? BOX : FILAMENT).forEach(([label, colour]) => {
    const b = document.createElement('button');
    b.type = 'button';
    b.title = label;
    b.setAttribute('aria-label', label);
    b.style.background = colour;
    b.addEventListener('click', () => choose(b, label, colour));
    row.appendChild(b);
    if (colour === colours[group]) { b.classList.add('on'); name.textContent = label; }
  });
  if (group !== 'box') {
    const own = document.createElement('label');
    own.className = 'pl-own';
    own.title = 'Your own colour';
    const input = document.createElement('input');
    input.type = 'color';
    input.value = colours[group];
    input.setAttribute('aria-label', 'Your own colour');
    const pick = () => { own.style.background = input.value; choose(own, input.value, input.value); };
    input.addEventListener('input', pick);
    own.appendChild(input);
    row.appendChild(own);
  }
  g.querySelector('b').after(name);
});

function start() {
  const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true });
  renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
  const scene = new THREE.Scene();
  const camera = new THREE.OrthographicCamera(-1, 1, 1, -1, 0.01, 10);
  const controls = new OrbitControls(camera, renderer.domElement);
  controls.enablePan = false;
  renderer.domElement.style.touchAction = 'pan-y';   // on a phone a vertical swipe scrolls the page
  controls.minZoom = 0.6;
  controls.maxZoom = 8;
  scene.add(new THREE.AmbientLight('#ffffff', 1.9));
  const sun = new THREE.DirectionalLight('#ffffff', 1.9);
  camera.add(sun, sun.target);   // the light turns with the view, so no side is ever black
  sun.position.set(-0.5, 1.2, 1);
  sun.target.position.set(0, 0, -1);
  scene.add(camera);

  const centre = new THREE.Vector3();
  const home = new THREE.Vector3(-1, 1, 1).normalize();   // isometric, bottle side
  const worldUp = new THREE.Vector3(0, 1, 0);

  // Extent of the visible parts seen from direction d: [middle right, middle up, half width, half height].
  function extent(d) {
    const right = new THREE.Vector3().crossVectors(worldUp, d);
    if (right.lengthSq() < 1e-6) right.setFromMatrixColumn(camera.matrixWorld, 0);
    right.normalize();
    const up = new THREE.Vector3().crossVectors(d, right);
    let l = Infinity, r = -Infinity, b = Infinity, t = -Infinity;
    parts.forEach((p) => {
      if (!p.mesh.visible) return;
      p.outline.forEach((q) => {
        const x = q.dot(right), y = q.dot(up);
        l = Math.min(l, x); r = Math.max(r, x); b = Math.min(b, y); t = Math.max(t, y);
      });
    });
    return [(l + r) / 2 - centre.dot(right), (b + t) / 2 - centre.dot(up), (r - l) / 2, (t - b) / 2];
  }

  // The machine stays in the middle and fills the window; it only gets smaller where a turned view needs more room.
  render = () => {
    if (!parts.length) return;
    const w = holder.clientWidth, h = holder.clientHeight;
    const now = extent(camera.position.clone().sub(controls.target).normalize());
    const k = Math.max(...[now, extent(home)].map((e) => Math.max(e[2] / w, e[3] / h))) * 1.05;
    camera.left = now[0] - w * k; camera.right = now[0] + w * k;
    camera.top = now[1] + h * k; camera.bottom = now[1] - h * k;
    camera.updateProjectionMatrix();
    renderer.render(scene, camera);
  };
  controls.addEventListener('change', render);

  function resize() {
    renderer.setSize(holder.clientWidth, holder.clientHeight);
    render();
  }
  function reset() {
    controls.target.copy(centre);
    camera.position.copy(centre).addScaledVector(home, 3);
    camera.zoom = 1;
    controls.update();
    render();
  }

  // The outermost points of a mesh: enough to measure its extent from any side.
  function outline(geometry) {
    const a = geometry.attributes.position, found = new Set(), n = 240;
    for (let i = 0; i < n; i++) {   // directions spread evenly over a sphere
      const y = 1 - 2 * (i + 0.5) / n, r = Math.sqrt(1 - y * y), f = i * 2.39996;
      const x = r * Math.cos(f), z = r * Math.sin(f);
      let best = -Infinity, at = 0;
      for (let j = 0; j < a.count; j++) {
        const d = a.array[3 * j] * x + a.array[3 * j + 1] * y + a.array[3 * j + 2] * z;
        if (d > best) { best = d; at = j; }
      }
      found.add(at);
    }
    return [...found].map((i) => new THREE.Vector3().fromBufferAttribute(a, i));
  }

  new GLTFLoader().load(new URL('../models/panterla-colours.glb?v=d3b763cb75', import.meta.url).href, (gltf) => {
    gltf.scene.traverse((o) => {
      if (!o.isMesh) return;
      // GLTFLoader drops '/' from node names; the material keeps the full name.
      const [module, group] = o.material.name.split('/');
      const mesh = new THREE.Mesh(toCreasedNormals(o.geometry, 0.55),
        new THREE.MeshLambertMaterial({ color: o.material.color, side: THREE.DoubleSide, polygonOffset: true, polygonOffsetFactor: 1, polygonOffsetUnits: 1 }));
      const lines = new LineSegments2(new LineSegmentsGeometry().fromEdgesGeometry(new THREE.EdgesGeometry(o.geometry, 32)),
        new LineMaterial({ linewidth: 1.1 }));
      const p = { module, group, mesh, lines, outline: outline(o.geometry) };
      paint(p, colours[group] || '#' + o.material.color.getHexString());
      parts.push(p);
      scene.add(mesh, lines);
    });
    const box = new THREE.Box3();
    parts.forEach((p) => box.expandByObject(p.mesh));
    box.getCenter(centre);
    holder.replaceChildren(renderer.domElement);
    resize();
    reset();
    new ResizeObserver(resize).observe(holder);
  }, undefined, () => { holder.textContent = 'The 3D model did not load. Please reload the page.'; });

  document.getElementById('pl-reset').addEventListener('click', reset);
  document.querySelectorAll('.pl-show input').forEach((c) => c.addEventListener('change', () => {
    parts.filter((p) => p.module === c.dataset.module).forEach((p) => { p.mesh.visible = p.lines.visible = c.checked; });
    render();
  }));
}

try { start(); } catch (e) { holder.textContent = 'This browser cannot show the 3D model (WebGL is off).'; }
