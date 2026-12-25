// Read the selected comp and its selected layers. No project mutation.
(function () {
    var comp = app.project && app.project.activeItem;
    if (!(comp instanceof CompItem)) {
        alert("Select a composition first.");
        return;
    }
    var rows = [comp.name, comp.width + " x " + comp.height,
        comp.frameRate + " fps", "Frames " + (comp.duration / comp.frameDuration).toFixed(3),
        "Work area start " + (comp.workAreaStart / comp.frameDuration).toFixed(3),
        "Work area length " + (comp.workAreaDuration / comp.frameDuration).toFixed(3)];
    var layers = comp.selectedLayers;
    for (var i = 0; i < layers.length; i++) {
        var layer = layers[i];
        rows.push(layer.name + "   stretch " + layer.stretch + "%");
        var effects = layer.property("ADBE Effect Parade");
        if (!effects) continue;
        for (var k = 1; k <= effects.numProperties; k++) {
            var effect = effects.property(k);
            rows.push("   " + effect.name + "   [" + effect.matchName + "]");
        }
    }
    alert(rows.join("\n"));
}());
