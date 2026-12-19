var c = app.project.item(1);
writeLn(c.name + " " + c.width + "x" + c.height + " dur " + c.duration);
for (var i = 1; i <= c.numLayers; i++) {
  var L = c.layer(i);
  var s = i + " " + L.name + " pos=" + L.property("Transform").property("Position").value + " scale=" + L.property("Transform").property("Scale").value;
  var fx = L.property("Effects");
  if (fx) { for (var j = 1; j <= fx.numProperties; j++) s += " | fx:" + fx.property(j).name + "(" + fx.property(j).matchName + ")"; }
  if (L.property("Source Text")) s += " TEXT=" + L.property("Source Text").value.text + " font=" + L.property("Source Text").value.font + " size=" + L.property("Source Text").value.fontSize;
  writeLn(s);
}
