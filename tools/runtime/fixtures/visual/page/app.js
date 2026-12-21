// The visual.capture fixture page's version marker, written into the body and the console. The fixture's second
// commit rewrites MARK, so a capture names the commit it served.
var MARK = "marker-1";

function writeMarker() {
  document.getElementById("marker").textContent = "version " + MARK;
  console.log("gov-visual " + MARK);
}

writeMarker();
