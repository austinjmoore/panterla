# Colours

Pick a filament colour for each group of printed parts and see the machine before you print. Drag to turn, scroll or pinch
to zoom. The bought parts keep their own colours; boxes stand in for parts whose maker models are not ours to publish.

<model-viewer id="pl-colours" src="../models/panterla-colours.glb" camera-controls touch-action="pan-y"
  shadow-intensity="0.6" camera-orbit="-135deg 60deg auto" alt="PanterLA in the chosen filament colours"></model-viewer>

<div class="pl-pickers" markdown="0">
  <div class="pl-group" data-material="printed-main"><b>PETG body parts</b> <span>frames, drive box, brackets, hanger</span><div class="pl-swatches"></div></div>
  <div class="pl-group" data-material="printed-accent"><b>PETG accent parts</b> <span>controller lids, star, logo</span><div class="pl-swatches"></div></div>
  <div class="pl-group" data-material="printed-tpu"><b>TPU parts</b> <span>gaskets, tyres, pump holder, star socket, plugs</span><div class="pl-swatches"></div></div>
</div>

The model opens in black with red accents. The [parts list](bom.md) counts one colour, black, so that one PETG spool is enough;
a second colour needs a second spool.

<script>
(function () {
  const palette = [
    ['Black', '#1a1a1a'], ['White', '#efefea'], ['Grey', '#8a8d91'], ['Lipstick red', '#cc0000'], ['Tiger red', '#ff0015'],
    ['Orange', '#ff7a00'], ['Yellow', '#ffd400'], ['Purple', '#7b3fb0'], ['Blue', '#1f5fbf'], ['Green', '#2e8b3e']
  ];
  const defaults = { 'printed-main': '#1a1a1a', 'printed-accent': '#cc0000', 'printed-tpu': '#1a1a1a' };
  const mv = document.getElementById('pl-colours');
  function apply(name, hex) {
    if (!mv.model) return;
    const m = mv.model.getMaterialByName(name);
    if (m) m.pbrMetallicRoughness.setBaseColorFactor(hex);
  }
  document.querySelectorAll('.pl-group').forEach(function (g) {
    const name = g.dataset.material, box = g.querySelector('.pl-swatches');
    palette.forEach(function (p) {
      const b = document.createElement('button');
      b.type = 'button'; b.title = p[0]; b.style.background = p[1];
      if (p[1] === defaults[name]) b.classList.add('on');
      b.addEventListener('click', function () {
        box.querySelectorAll('button').forEach(function (x) { x.classList.remove('on'); });
        b.classList.add('on'); apply(name, p[1]);
      });
      box.appendChild(b);
    });
  });
})();
</script>
