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
const parts = [];   // { module, group, mesh, lines }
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
  row.appendChild(name);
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

  render = () => renderer.render(scene, camera);
  controls.addEventListener('change', render);

  const centre = new THREE.Vector3();
  const home = new THREE.Vector3(-1, 1, 1).normalize();   // isometric, bottle side
  let half = [0.3, 0.3];
  function resize() {
    const w = holder.clientWidth, h = holder.clientHeight;
    renderer.setSize(w, h);
    const k = Math.max(half[0] / w, half[1] / h) * 1.06;
    camera.left = -w * k; camera.right = w * k; camera.top = h * k; camera.bottom = -h * k;
    camera.updateProjectionMatrix();
    render();
  }
  function reset() {
    controls.target.copy(centre);
    camera.position.copy(centre).addScaledVector(home, 3);
    camera.zoom = 1;
    camera.updateProjectionMatrix();
    controls.update();
    render();
  }

  new GLTFLoader().load(new URL('../models/panterla-colours.glb', import.meta.url).href, (gltf) => {
    gltf.scene.traverse((o) => {
      if (!o.isMesh) return;
      // GLTFLoader drops '/' from node names; the material keeps the full name.
      const [module, group] = o.material.name.split('/');
      const mesh = new THREE.Mesh(toCreasedNormals(o.geometry, 0.55),
        new THREE.MeshLambertMaterial({ color: o.material.color, side: THREE.DoubleSide, polygonOffset: true, polygonOffsetFactor: 1, polygonOffsetUnits: 1 }));
      const lines = new LineSegments2(new LineSegmentsGeometry().fromEdgesGeometry(new THREE.EdgesGeometry(o.geometry, 32)),
        new LineMaterial({ linewidth: 1.1 }));
      const p = { module, group, mesh, lines };
      paint(p, colours[group] || '#' + o.material.color.getHexString());
      parts.push(p);
      scene.add(mesh, lines);
    });
    const box = new THREE.Box3();
    parts.forEach((p) => box.expandByObject(p.mesh));
    // Turn about the middle of the box; size and height so that no side is cut off at any turn.
    box.getCenter(centre);
    const sin = home.y, cos = Math.sqrt(1 - sin * sin);
    let wide = 0, top = -Infinity, bottom = Infinity;
    parts.forEach(({ mesh }) => {
      const a = mesh.geometry.attributes.position;
      for (let i = 0; i < a.count; i++) {
        const r = Math.hypot(a.getX(i) - centre.x, a.getZ(i) - centre.z), y = (a.getY(i) - centre.y) * cos;
        wide = Math.max(wide, r); top = Math.max(top, y + r * sin); bottom = Math.min(bottom, y - r * sin);
      }
    });
    centre.y += (top + bottom) / 2 / cos;
    half = [wide, (top - bottom) / 2];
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
