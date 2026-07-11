#

Class JXG.JSXGraph

****
↳ **JXG.JSXGraph**

The JXG.JSXGraph singleton stores all properties required
to load, save, create and free a board.

*Defined in: * [../symbols/src/src_jsxgraph.js.html](../symbols/src/src_jsxgraph.js.html)jsxgraph.js.

Class Summary

Constructor Attributes
Constructor Name and Description

**[../symbols/JXG.JSXGraph.html#constructor](../symbols/JXG.JSXGraph.html#constructor)JXG.JSXGraph**()

Constructs a new JSXGraph singleton object.

Field Summary

Field Attributes
Field Name and Description

<static>

JXG.JSXGraph.**[../symbols/JXG.JSXGraph.html#.rendererType](../symbols/JXG.JSXGraph.html#.rendererType)rendererType**

Stores the renderer that is used to draw the boards.

Method Summary

Method Attributes
Method Name and Description

<private> <static>

JXG.JSXGraph.**[../symbols/JXG.JSXGraph.html#._fillBoard](../symbols/JXG.JSXGraph.html#._fillBoard)_fillBoard**(board, attr, dimensions)

Further initialization of the board.

<private> <static>

JXG.JSXGraph.**[../symbols/JXG.JSXGraph.html#._removeARIANodes](../symbols/JXG.JSXGraph.html#._removeARIANodes)_removeARIANodes**(board)

Remove the two corresponding ARIA divs when freeing a board

<private> <static>

JXG.JSXGraph.**[../symbols/JXG.JSXGraph.html#._setARIA](../symbols/JXG.JSXGraph.html#._setARIA)_setARIA**(container, attr)

<private> <static>

JXG.JSXGraph.**[../symbols/JXG.JSXGraph.html#._setAttributes](../symbols/JXG.JSXGraph.html#._setAttributes)_setAttributes**(attributes, options)

Merge the user supplied attributes with the attributes in options.js

<static>

JXG.JSXGraph.**[../symbols/JXG.JSXGraph.html#.freeBoard](../symbols/JXG.JSXGraph.html#.freeBoard)freeBoard**(board)

Delete a board and all its contents.

<static>

JXG.JSXGraph.**[../symbols/JXG.JSXGraph.html#.initBoard](../symbols/JXG.JSXGraph.html#.initBoard)initBoard**(box, attributes)

Initialize a new board.

<private> <static>

JXG.JSXGraph.**[../symbols/JXG.JSXGraph.html#.initRenderer](../symbols/JXG.JSXGraph.html#.initRenderer)initRenderer**(box, dim, doc, attrRenderer)

Initialize the rendering engine

<static>

JXG.JSXGraph.**[../symbols/JXG.JSXGraph.html#.loadBoardFromFile](../symbols/JXG.JSXGraph.html#.loadBoardFromFile)loadBoardFromFile**(box, file, format, attributes, callback)

Load a board from a file containing a construction made with either GEONExT,
Intergeo, Geogebra, or Cinderella.

<static>

JXG.JSXGraph.**[../symbols/JXG.JSXGraph.html#.loadBoardFromString](../symbols/JXG.JSXGraph.html#.loadBoardFromString)loadBoardFromString**(box, string, format, attributes, callback)

Load a board from a base64 encoded string containing a construction made with either GEONExT,
Intergeo, Geogebra, or Cinderella.

<static> <deprecated>

JXG.JSXGraph.**[../symbols/JXG.JSXGraph.html#.registerElement](../symbols/JXG.JSXGraph.html#.registerElement)registerElement**(element, creator)

Class Detail

**JXG.JSXGraph**()

Constructs a new JSXGraph singleton object.

Field Detail

<static>

{String}
JXG.JSXGraph.**rendererType**

Stores the renderer that is used to draw the boards.

Method Detail

<private> <static>

JXG.JSXGraph.**_fillBoard**(board, attr, dimensions)

Further initialization of the board. Set some properties from attribute values.

Parameters:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board} **board**

{Object} **attr**

attributes object

{Object} **dimensions**

Object containing dimensions of the canvas

<private> <static>

JXG.JSXGraph.**_removeARIANodes**(board)

Remove the two corresponding ARIA divs when freeing a board

Parameters:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board} **board**

<private> <static>

JXG.JSXGraph.**_setARIA**(container, attr)

Parameters:

{String|Object} **container**

id of or reference to the HTML element in which the board is painted.

{Object} **attr**

An object that sets some of the board properties.

<private> <static>

{Object}
JXG.JSXGraph.**_setAttributes**(attributes, options)

Merge the user supplied attributes with the attributes in options.js

Parameters:

{Object} **attributes**

User supplied attributes

**options**

Returns:

{Object} Merged attributes for the board

<static>

JXG.JSXGraph.**freeBoard**(board)

Delete a board and all its contents.

Parameters:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board|String} **board**

id of or reference to the DOM element in which the board is drawn.

<static>

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board}
JXG.JSXGraph.**initBoard**(box, attributes)

Initialize a new board.

Parameters:

{String|Object} **box**

id of or reference to the HTML element in which the board is painted.

{Object} **attributes**

An object that sets some of the board properties.
See [../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board for a list of available attributes of the board.
Most of these attributes can also be set via [../symbols/JXG.Options.html](../symbols/JXG.Options.html)JXG.Options,

Returns:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board} Reference to the created board.

See:

[../symbols/JXG.AbstractRenderer.html#drawNavigationBar](../symbols/JXG.AbstractRenderer.html#drawNavigationBar)JXG.AbstractRenderer#drawNavigationBar

Examples:

var board = JXG.JSXGraph.initBoard('jxgbox', {
boundingbox: [-10, 5, 10, -5],
keepaspectratio: false,
axis: true
});

```

```

const board = JXG.JSXGraph.initBoard('jxgbox', {
boundingbox: [-10, 10, 10, -10],
axis: true,
showCopyright: true,
showFullscreen: true,
showScreenshot: false,
showClearTraces: false,
showInfobox: false,
showNavigation: true,
grid: false,
defaultAxes: {
x: {
withLabel: true,
label: {
position: '95% left',
offset: [-10, 10]
},
lastArrow: {
type: 4,
size: 10
}
},
y: {
withLabel: true,
label: {
position: '0.90fr right',
offset: [6, -6]
},
lastArrow: {
type: 4,
size: 10
}
}
}
});

```

```

const board = JXG.JSXGraph.initBoard('jxgbox', {
boundingbox: [-5, 5, 5, -5],
intl: {
enabled: false,
locale: 'en-EN'
},
keepaspectratio: true,
axis: true,
defaultAxes: {
x: {
ticks: {
intl: {
enabled: true,
options: {
style: 'unit',
unit: 'kilometer-per-hour',
unitDisplay: 'narrow'
}
}
}
},
y: {
ticks: {
}
}
},
infobox: {
fontSize: 20,
intl: {
enabled: true,
options: {
minimumFractionDigits: 4,
maximumFractionDigits: 5
}
}
}
});

```

```

<private> <static>

{Object}
JXG.JSXGraph.**initRenderer**(box, dim, doc, attrRenderer)

Initialize the rendering engine

Parameters:

{String} **box**

id of or reference to the div element which hosts the JSXGraph construction

{Object} **dim**

The dimensions of the board

{Object} **doc**

Usually, this is document object of the browser window.  If false or null, this defaults
to the document object of the browser.

{Object} **attrRenderer**

Attribute 'renderer', specifies the rendering engine. Possible values are 'auto', 'svg',
'canvas', 'no', and 'vml'.

Returns:

{Object} Reference to the rendering engine object.

<static>

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board}
JXG.JSXGraph.**loadBoardFromFile**(box, file, format, attributes, callback)

Load a board from a file containing a construction made with either GEONExT,
Intergeo, Geogebra, or Cinderella.

Parameters:

{String|Object} **box**

id of or reference to the HTML element in which the board is painted.

{String} **file**

base64 encoded string.

{String} **format**

containing the file format: 'Geonext' or 'Intergeo'.

{Object} **attributes**

Attributes for the board and 'encoding'.
Compressed files need encoding 'iso-8859-1'. Otherwise it probably is 'utf-8'.

{Function} **callback**

Returns:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board} Reference to the created board.

See:

[../symbols/JXG.html#.FileReader](../symbols/JXG.html#.FileReader)JXG.FileReader

JXG.GeonextReader

JXG.GeogebraReader

JXG.IntergeoReader

JXG.CinderellaReader

Examples:

// Uncompressed file
var board = JXG.JSXGraph.loadBoardFromFile('jxgbox', 'filename', 'geonext',
{encoding: 'utf-8'},
function (board) { console.log("Done loading"); }
);
// Compressed file
var board = JXG.JSXGraph.loadBoardFromFile('jxgbox', 'filename', 'geonext',
{encoding: 'iso-8859-1'},
function (board) { console.log("Done loading"); }
);
```

// From *
var file = document.getElementById('localfile').files[0];
JXG.JSXGraph.loadBoardFromFile('jxgbox', file, 'geonext',
{encoding: 'utf-8'},
function (board) { console.log("Done loading"); }
);
```

<static>

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board}
JXG.JSXGraph.**loadBoardFromString**(box, string, format, attributes, callback)

Load a board from a base64 encoded string containing a construction made with either GEONExT,
Intergeo, Geogebra, or Cinderella.

Parameters:

{String|Object} **box**

id of or reference to the HTML element in which the board is painted.

{String} **string**

base64 encoded string.

{String} **format**

containing the file format: 'Geonext', 'Intergeo', 'Geogebra'.

{Object} **attributes**

Attributes for the board and 'encoding'.
Compressed files need encoding 'iso-8859-1'. Otherwise it probably is 'utf-8'.

{Function} **callback**

Returns:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board} Reference to the created board.

See:

[../symbols/JXG.html#.FileReader](../symbols/JXG.html#.FileReader)JXG.FileReader

JXG.GeonextReader

JXG.GeogebraReader

JXG.IntergeoReader

JXG.CinderellaReader

<static>

JXG.JSXGraph.**registerElement**(element, creator)

Parameters:

**element**

**creator**

Deprecated:

Use JXG#registerElement

Documentation generated by [https://www.npmjs.com/package/jsdoc-toolkit](https://www.npmjs.com/package/jsdoc-toolkit)JsDoc Toolkit 2.4.0 on Wed Nov 19 2025 13:52:18 GMT+0100 (Mitteleuropäische Normalzeit)