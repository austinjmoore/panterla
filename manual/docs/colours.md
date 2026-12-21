# Colours

Pick the colour of the box and of each filament and see the machine before you print. Drag to turn, scroll or pinch to zoom.

<div id="pl-viewer" markdown="0" role="img" aria-label="3D model of PanterLA in the chosen colours"><p>Loading the 3D model…</p></div>

<div class="pl-show" markdown="0">
  <b>Show</b>
  <label><input type="checkbox" data-module="bottles" checked> Bottles</label>
  <label><input type="checkbox" data-module="heater" checked> Heater</label>
  <label><input type="checkbox" data-module="drum" checked> Tank</label>
  <button type="button" id="pl-reset">Reset view</button>
</div>

<div class="pl-pickers" markdown="0">
  <div class="pl-group" data-material="box"><b>Box</b> <span>the five colours the shop sells</span><div class="pl-swatches"></div></div>
  <div class="pl-group" data-material="printed-main"><b>PETG body parts</b> <span>frames, drive box, brackets, pump hanger</span><div class="pl-swatches"></div></div>
  <div class="pl-group" data-material="printed-accent"><b>Accent parts</b> <span>controller lid and cover (PETG), star (ABS)</span><div class="pl-swatches"></div></div>
  <div class="pl-group" data-material="printed-tpu"><b>TPU parts</b> <span>gaskets, tyres, pump holder, star socket, plugs</span><div class="pl-swatches"></div></div>
</div>

Filament colours differ from maker to maker: the last, rainbow circle opens a palette where you set exactly the colour of your
spool. Colours on a screen are only a guide.

The model opens in black with red accents. The [parts list](bom.md) counts one colour, black, so that one PETG spool is enough;
a second colour needs a second spool.

<script type="importmap">
{ "imports": { "three": "https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.min.js",
  "three/addons/": "https://cdn.jsdelivr.net/npm/three@0.170.0/examples/jsm/" } }
</script>
<script type="module" src="../js/colours.js"></script>
