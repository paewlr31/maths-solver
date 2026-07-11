#

Element Ticks

**[../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement**
↳ **[../symbols/JXG.Ticks.html](../symbols/JXG.Ticks.html)JXG.Ticks**
↳ **Ticks**

Ticks are used as distance markers on a line or curve.
They are mainly used for axis elements and slider elements. Ticks may stretch infinitely
or finitely, which can be set with [../symbols/Ticks.html#majorHeight](../symbols/Ticks.html#majorHeight)Ticks#majorHeight and [../symbols/Ticks.html#minorHeight](../symbols/Ticks.html#minorHeight)Ticks#minorHeight.

There are the following ways to position the tick lines:

-  If an array is given as optional second parameter for the constructor
like e.g. board.create('ticks', [line, [1, 4, 5]]), then there will be (fixed) ticks at position
1, 4 and 5 of the line.

-  If there is only one parameter given, like e.g. board.create('ticks', [line]), the ticks will be set
equidistant across the line element. There are two variants:

-  Setting the attribute insertTicks:false: in this case the distance between two major ticks
is determined by the attribute ticksDistance. This distance is given in user units.

-  Setting the attribute insertTicks:true: in this case the distance between two major ticks
is set automatically, depending on

-  the size of the board,

-  the attribute minTicksDistance,  which is the minimum distance between two consecutive minor ticks (in pixel).

The distance between two major ticks is a value of the form
*a 10i*, where *a* is one of *{1, 2, 5}* and
the number *a 10i* is maximized such that there are approximately
6 major ticks and there are at least "minTicksDistance" pixel between minor ticks.

For arbitrary lines (and not axes) a "zero coordinate" is determined
which defines where the first tick is positioned. This zero coordinate
can be altered with the attribute anchor. Possible values are "left", "middle", "right" or a number.
The default value is "left".

*Defined in: * [../symbols/src/src_base_ticks.js.html](../symbols/src/src_base_ticks.js.html)ticks.js.

Extends
[../symbols/JXG.Ticks.html](../symbols/JXG.Ticks.html)JXG.Ticks.

Element Summary

Constructor Attributes
Constructor Name and Description

**[../symbols/Ticks.html#constructor](../symbols/Ticks.html#constructor)Ticks**

Attributes Summary

Field Attributes
Field Name and Description

**[../symbols/Ticks.html#anchor](../symbols/Ticks.html#anchor)anchor**

Determine the position of the tick with value 0.

**[../symbols/Ticks.html#beautifulScientificTickLabels](../symbols/Ticks.html#beautifulScientificTickLabels)beautifulScientificTickLabels**

Format tick labels that were going to have scientific notation
like 5.00e+6 to look like 5•10⁶.

**[../symbols/Ticks.html#digits](../symbols/Ticks.html#digits)digits**

If a label exceeds [../symbols/Ticks.html#maxLabelLength](../symbols/Ticks.html#maxLabelLength)Ticks#maxLabelLength this determines the number of digits used to shorten the tick label.

**[../symbols/Ticks.html#drawLabels](../symbols/Ticks.html#drawLabels)drawLabels**

Draw labels yes/no

**[../symbols/Ticks.html#drawZero](../symbols/Ticks.html#drawZero)drawZero**

Draw the zero tick, that lies at line.point1?

**[../symbols/Ticks.html#face](../symbols/Ticks.html#face)face**

Tick face for major ticks of finite length.

**[../symbols/Ticks.html#generateLabelText](../symbols/Ticks.html#generateLabelText)generateLabelText**

A function that expects two [../symbols/JXG.Coords.html](../symbols/JXG.Coords.html)JXG.Coords, the first one representing the coordinates of the
tick that is to be labeled, the second one the coordinates of the center (the tick with position 0).

<deprecated>

**[../symbols/Ticks.html#generateLabelValue](../symbols/Ticks.html#generateLabelValue)generateLabelValue**

A function that expects two [../symbols/JXG.Coords.html](../symbols/JXG.Coords.html)JXG.Coords, the first one representing the coordinates of the
tick that is to be labeled, the second one the coordinates of the center (the tick with position 0).

**[../symbols/Ticks.html#ignoreInfiniteTickEndings](../symbols/Ticks.html#ignoreInfiniteTickEndings)ignoreInfiniteTickEndings**

If true, ignore the tick endings attribute for infinite (full height) ticks.

**[../symbols/Ticks.html#includeBoundaries](../symbols/Ticks.html#includeBoundaries)includeBoundaries**

Whether line boundaries should be included or not in the lower and upper bounds when
creating ticks.

**[../symbols/Ticks.html#insertTicks](../symbols/Ticks.html#insertTicks)insertTicks**

Let JSXGraph determine the distance between ticks automatically.

**[../symbols/Ticks.html#intl](../symbols/Ticks.html#intl)intl**

Internationalization support for ticks labels.

**[../symbols/Ticks.html#label](../symbols/Ticks.html#label)label**

Attributes for the ticks labels.

**[../symbols/Ticks.html#labels](../symbols/Ticks.html#labels)labels**

User defined labels for special ticks.

**[../symbols/Ticks.html#majorHeight](../symbols/Ticks.html#majorHeight)majorHeight**

Total height of a major tick.

**[../symbols/Ticks.html#majorTickEndings](../symbols/Ticks.html#majorTickEndings)majorTickEndings**

Decides in which direction major ticks are visible.

**[../symbols/Ticks.html#maxLabelLength](../symbols/Ticks.html#maxLabelLength)maxLabelLength**

The maximum number of characters a tick label can use.

**[../symbols/Ticks.html#minorHeight](../symbols/Ticks.html#minorHeight)minorHeight**

Total height of a minor tick.

**[../symbols/Ticks.html#minorTicks](../symbols/Ticks.html#minorTicks)minorTicks**

The number of minor ticks between two major ticks.

**[../symbols/Ticks.html#minTicksDistance](../symbols/Ticks.html#minTicksDistance)minTicksDistance**

Minimum distance in pixel of equidistant ticks in case insertTicks==true.

**[../symbols/Ticks.html#precision](../symbols/Ticks.html#precision)precision**

If a label exceeds [../symbols/Ticks.html#maxLabelLength](../symbols/Ticks.html#maxLabelLength)Ticks#maxLabelLength this determines the precision used to shorten the tick label.

**[../symbols/Ticks.html#scale](../symbols/Ticks.html#scale)scale**

Scale the ticks but not the tick labels.

**[../symbols/Ticks.html#scaleSymbol](../symbols/Ticks.html#scaleSymbol)scaleSymbol**

A string that is appended to every tick, used to represent the scale
factor given in [../symbols/Ticks.html#scale](../symbols/Ticks.html#scale)Ticks#scale.

**[../symbols/Ticks.html#tickEndings](../symbols/Ticks.html#tickEndings)tickEndings**

Decides in which direction minor ticks are visible.

**[../symbols/Ticks.html#ticksDistance](../symbols/Ticks.html#ticksDistance)ticksDistance**

The default distance (in user coordinates, not  pixels) between two ticks.

**[../symbols/Ticks.html#ticksPerLabel](../symbols/Ticks.html#ticksPerLabel)ticksPerLabel**

By default, i.e.

**[../symbols/Ticks.html#type](../symbols/Ticks.html#type)type**

Set the ticks type.

**[../symbols/Ticks.html#useUnicodeMinus](../symbols/Ticks.html#useUnicodeMinus)useUnicodeMinus**

Use the unicode character 0x2212, i.e.

Methods borrowed from class [../symbols/JXG.Ticks.html](../symbols/JXG.Ticks.html)JXG.Ticks: [../symbols/JXG.Ticks.html#_isInsideCanvas](../symbols/JXG.Ticks.html#_isInsideCanvas)_isInsideCanvas, [../symbols/JXG.Ticks.html#beautifyScientificNotationLabel](../symbols/JXG.Ticks.html#beautifyScientificNotationLabel)beautifyScientificNotationLabel, [../symbols/JXG.Ticks.html#calculateTicksCoordinates](../symbols/JXG.Ticks.html#calculateTicksCoordinates)calculateTicksCoordinates, [../symbols/JXG.Ticks.html#createTickPath](../symbols/JXG.Ticks.html#createTickPath)createTickPath, [../symbols/JXG.Ticks.html#formatLabelText](../symbols/JXG.Ticks.html#formatLabelText)formatLabelText, [../symbols/JXG.Ticks.html#generateEquidistantTicks](../symbols/JXG.Ticks.html#generateEquidistantTicks)generateEquidistantTicks, [../symbols/JXG.Ticks.html#generateFixedTicks](../symbols/JXG.Ticks.html#generateFixedTicks)generateFixedTicks, [../symbols/JXG.Ticks.html#generateLabelData](../symbols/JXG.Ticks.html#generateLabelData)generateLabelData, [../symbols/JXG.Ticks.html#getDistanceFromZero](../symbols/JXG.Ticks.html#getDistanceFromZero)getDistanceFromZero, [../symbols/JXG.Ticks.html#getDistanceMajorTicks](../symbols/JXG.Ticks.html#getDistanceMajorTicks)getDistanceMajorTicks, [../symbols/JXG.Ticks.html#getLowerAndUpperBounds](../symbols/JXG.Ticks.html#getLowerAndUpperBounds)getLowerAndUpperBounds, [../symbols/JXG.Ticks.html#getXandYdeltas](../symbols/JXG.Ticks.html#getXandYdeltas)getXandYdeltas, [../symbols/JXG.Ticks.html#getZeroCoordinates](../symbols/JXG.Ticks.html#getZeroCoordinates)getZeroCoordinates, [../symbols/JXG.Ticks.html#hasPoint](../symbols/JXG.Ticks.html#hasPoint)hasPoint, [../symbols/JXG.Ticks.html#processTickPosition](../symbols/JXG.Ticks.html#processTickPosition)processTickPosition, [../symbols/JXG.Ticks.html#setPositionDirectly](../symbols/JXG.Ticks.html#setPositionDirectly)setPositionDirectly, [../symbols/JXG.Ticks.html#setTicksSizeVariables](../symbols/JXG.Ticks.html#setTicksSizeVariables)setTicksSizeVariables, [../symbols/JXG.Ticks.html#update](../symbols/JXG.Ticks.html#update)update, [../symbols/JXG.Ticks.html#updateRenderer](../symbols/JXG.Ticks.html#updateRenderer)updateRenderer, [../symbols/JXG.Ticks.html#updateRendererLabels](../symbols/JXG.Ticks.html#updateRendererLabels)updateRendererLabels
Methods borrowed from class [../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement: [../symbols/JXG.GeometryElement.html#_set](../symbols/JXG.GeometryElement.html#_set)_set, [../symbols/JXG.GeometryElement.html#addChild](../symbols/JXG.GeometryElement.html#addChild)addChild, [../symbols/JXG.GeometryElement.html#addDescendants](../symbols/JXG.GeometryElement.html#addDescendants)addDescendants, [../symbols/JXG.GeometryElement.html#addParents](../symbols/JXG.GeometryElement.html#addParents)addParents, [../symbols/JXG.GeometryElement.html#addParentsFromJCFunctions](../symbols/JXG.GeometryElement.html#addParentsFromJCFunctions)addParentsFromJCFunctions, [../symbols/JXG.GeometryElement.html#addRotation](../symbols/JXG.GeometryElement.html#addRotation)addRotation, [../symbols/JXG.GeometryElement.html#addTicks](../symbols/JXG.GeometryElement.html#addTicks)addTicks, [../symbols/JXG.GeometryElement.html#addTransform](../symbols/JXG.GeometryElement.html#addTransform)addTransform, [../symbols/JXG.GeometryElement.html#animate](../symbols/JXG.GeometryElement.html#animate)animate, [../symbols/JXG.GeometryElement.html#bounds](../symbols/JXG.GeometryElement.html#bounds)bounds, [../symbols/JXG.GeometryElement.html#clearTrace](../symbols/JXG.GeometryElement.html#clearTrace)clearTrace, [../symbols/JXG.GeometryElement.html#cloneToBackground](../symbols/JXG.GeometryElement.html#cloneToBackground)cloneToBackground, [../symbols/JXG.GeometryElement.html#countChildren](../symbols/JXG.GeometryElement.html#countChildren)countChildren, [../symbols/JXG.GeometryElement.html#createGradient](../symbols/JXG.GeometryElement.html#createGradient)createGradient, [../symbols/JXG.GeometryElement.html#createLabel](../symbols/JXG.GeometryElement.html#createLabel)createLabel, [../symbols/JXG.GeometryElement.html#draggable](../symbols/JXG.GeometryElement.html#draggable)draggable, [../symbols/JXG.GeometryElement.html#eval](../symbols/JXG.GeometryElement.html#eval)eval, [../symbols/JXG.GeometryElement.html#evalVisProp](../symbols/JXG.GeometryElement.html#evalVisProp)evalVisProp, [../symbols/JXG.GeometryElement.html#formatNumberLocale](../symbols/JXG.GeometryElement.html#formatNumberLocale)formatNumberLocale, [../symbols/JXG.GeometryElement.html#fullUpdate](../symbols/JXG.GeometryElement.html#fullUpdate)fullUpdate, [../symbols/JXG.GeometryElement.html#generatePolynomial](../symbols/JXG.GeometryElement.html#generatePolynomial)generatePolynomial, [../symbols/JXG.GeometryElement.html#getAttribute](../symbols/JXG.GeometryElement.html#getAttribute)getAttribute, [../symbols/JXG.GeometryElement.html#getAttributes](../symbols/JXG.GeometryElement.html#getAttributes)getAttributes, [../symbols/JXG.GeometryElement.html#getLabelAnchor](../symbols/JXG.GeometryElement.html#getLabelAnchor)getLabelAnchor, [../symbols/JXG.GeometryElement.html#getName](../symbols/JXG.GeometryElement.html#getName)getName, [../symbols/JXG.GeometryElement.html#getParents](../symbols/JXG.GeometryElement.html#getParents)getParents, [../symbols/JXG.GeometryElement.html#getProperty](../symbols/JXG.GeometryElement.html#getProperty)getProperty, [../symbols/JXG.GeometryElement.html#getSnapSizes](../symbols/JXG.GeometryElement.html#getSnapSizes)getSnapSizes, [../symbols/JXG.GeometryElement.html#getTextAnchor](../symbols/JXG.GeometryElement.html#getTextAnchor)getTextAnchor, [../symbols/JXG.GeometryElement.html#getType](../symbols/JXG.GeometryElement.html#getType)getType, [../symbols/JXG.GeometryElement.html#handleSnapToGrid](../symbols/JXG.GeometryElement.html#handleSnapToGrid)handleSnapToGrid, [../symbols/JXG.GeometryElement.html#hide](../symbols/JXG.GeometryElement.html#hide)hide, [../symbols/JXG.GeometryElement.html#hideElement](../symbols/JXG.GeometryElement.html#hideElement)hideElement, [../symbols/JXG.GeometryElement.html#noHighlight](../symbols/JXG.GeometryElement.html#noHighlight)noHighlight, [../symbols/JXG.GeometryElement.html#normalize](../symbols/JXG.GeometryElement.html#normalize)normalize, [../symbols/JXG.GeometryElement.html#prepareUpdate](../symbols/JXG.GeometryElement.html#prepareUpdate)prepareUpdate, [../symbols/JXG.GeometryElement.html#remove](../symbols/JXG.GeometryElement.html#remove)remove, [../symbols/JXG.GeometryElement.html#removeAllTicks](../symbols/JXG.GeometryElement.html#removeAllTicks)removeAllTicks, [../symbols/JXG.GeometryElement.html#removeChild](../symbols/JXG.GeometryElement.html#removeChild)removeChild, [../symbols/JXG.GeometryElement.html#removeDescendants](../symbols/JXG.GeometryElement.html#removeDescendants)removeDescendants, [../symbols/JXG.GeometryElement.html#removeTicks](../symbols/JXG.GeometryElement.html#removeTicks)removeTicks, [../symbols/JXG.GeometryElement.html#resolveShortcuts](../symbols/JXG.GeometryElement.html#resolveShortcuts)resolveShortcuts, [../symbols/JXG.GeometryElement.html#setArrow](../symbols/JXG.GeometryElement.html#setArrow)setArrow, [../symbols/JXG.GeometryElement.html#setAttribute](../symbols/JXG.GeometryElement.html#setAttribute)setAttribute, [../symbols/JXG.GeometryElement.html#setDash](../symbols/JXG.GeometryElement.html#setDash)setDash, [../symbols/JXG.GeometryElement.html#setDisplayRendNode](../symbols/JXG.GeometryElement.html#setDisplayRendNode)setDisplayRendNode, [../symbols/JXG.GeometryElement.html#setLabel](../symbols/JXG.GeometryElement.html#setLabel)setLabel, [../symbols/JXG.GeometryElement.html#setLabelText](../symbols/JXG.GeometryElement.html#setLabelText)setLabelText, [../symbols/JXG.GeometryElement.html#setName](../symbols/JXG.GeometryElement.html#setName)setName, [../symbols/JXG.GeometryElement.html#setParents](../symbols/JXG.GeometryElement.html#setParents)setParents, [../symbols/JXG.GeometryElement.html#setPosition](../symbols/JXG.GeometryElement.html#setPosition)setPosition, [../symbols/JXG.GeometryElement.html#setProperty](../symbols/JXG.GeometryElement.html#setProperty)setProperty, [../symbols/JXG.GeometryElement.html#show](../symbols/JXG.GeometryElement.html#show)show, [../symbols/JXG.GeometryElement.html#showElement](../symbols/JXG.GeometryElement.html#showElement)showElement, [../symbols/JXG.GeometryElement.html#snapToPoints](../symbols/JXG.GeometryElement.html#snapToPoints)snapToPoints, [../symbols/JXG.GeometryElement.html#updateVisibility](../symbols/JXG.GeometryElement.html#updateVisibility)updateVisibility, [../symbols/JXG.GeometryElement.html#useLocale](../symbols/JXG.GeometryElement.html#useLocale)useLocale

Events borrowed from class [../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement: [../symbols/JXG.GeometryElement.html#event:attribute](../symbols/JXG.GeometryElement.html#event:attribute)attribute, [../symbols/JXG.GeometryElement.html#event:attribute:key](../symbols/JXG.GeometryElement.html#event:attribute:key)attribute:key, [../symbols/JXG.GeometryElement.html#event:down](../symbols/JXG.GeometryElement.html#event:down)down, [../symbols/JXG.GeometryElement.html#event:drag](../symbols/JXG.GeometryElement.html#event:drag)drag, [../symbols/JXG.GeometryElement.html#event:keydrag](../symbols/JXG.GeometryElement.html#event:keydrag)keydrag, [../symbols/JXG.GeometryElement.html#event:mousedown](../symbols/JXG.GeometryElement.html#event:mousedown)mousedown, [../symbols/JXG.GeometryElement.html#event:mousedrag](../symbols/JXG.GeometryElement.html#event:mousedrag)mousedrag, [../symbols/JXG.GeometryElement.html#event:mousemove](../symbols/JXG.GeometryElement.html#event:mousemove)mousemove, [../symbols/JXG.GeometryElement.html#event:mouseout](../symbols/JXG.GeometryElement.html#event:mouseout)mouseout, [../symbols/JXG.GeometryElement.html#event:mouseover](../symbols/JXG.GeometryElement.html#event:mouseover)mouseover, [../symbols/JXG.GeometryElement.html#event:mouseup](../symbols/JXG.GeometryElement.html#event:mouseup)mouseup, [../symbols/JXG.GeometryElement.html#event:move](../symbols/JXG.GeometryElement.html#event:move)move, [../symbols/JXG.GeometryElement.html#event:out](../symbols/JXG.GeometryElement.html#event:out)out, [../symbols/JXG.GeometryElement.html#event:over](../symbols/JXG.GeometryElement.html#event:over)over, [../symbols/JXG.GeometryElement.html#event:pendown](../symbols/JXG.GeometryElement.html#event:pendown)pendown, [../symbols/JXG.GeometryElement.html#event:pendrag](../symbols/JXG.GeometryElement.html#event:pendrag)pendrag, [../symbols/JXG.GeometryElement.html#event:penup](../symbols/JXG.GeometryElement.html#event:penup)penup, [../symbols/JXG.GeometryElement.html#event:touchdown](../symbols/JXG.GeometryElement.html#event:touchdown)touchdown, [../symbols/JXG.GeometryElement.html#event:touchdrag](../symbols/JXG.GeometryElement.html#event:touchdrag)touchdrag, [../symbols/JXG.GeometryElement.html#event:touchup](../symbols/JXG.GeometryElement.html#event:touchup)touchup, [../symbols/JXG.GeometryElement.html#event:up](../symbols/JXG.GeometryElement.html#event:up)up

Element Detail

**Ticks**

This element has no direct constructor. To create an instance of this element you have to call [../symbols/JXG.Board.html#create](../symbols/JXG.Board.html#create)JXG.Board#create
with type "ticks".

Possible parent array combinations are:

{[../symbols/JXG.Line.html](../symbols/JXG.Line.html)JXG.Line|[../symbols/JXG.Curve.html](../symbols/JXG.Curve.html)JXG.Curve} **line**

The parents consist of the line or curve the ticks are going to be attached to.

{Array} **ticks**

Optional array of numbers. If given, a fixed number of static ticks is created
at these user-supplied positions.

Deprecated: Alternatively, a number defining the distance between two major ticks
can be specified. However, this is meanwhile ignored. Use attribute ticksDistance instead.

Throws:

{Exception}  ****

If the element cannot be constructed with the given parent objects an exception is thrown.

Examples:

// Add ticks to line 'l1' through 'p1' and 'p2'. The major ticks are
// two units apart and 40 px long.
var p1 = board.create('point', [0, 3]);
var p2 = board.create('point', [1, 3]);
var l1 = board.create('line', [p1, p2]);
var t = board.create('ticks', [l1], {
ticksDistance: 2,
majorHeight: 40
});

```

```

// Create ticks labels as fractions
board.create('axis', [[0,1], [1,1]], {
ticks: {
label: {
toFraction: true,
useMathjax: true,
display: 'html',
anchorX: 'middle',
offset: [0, -10]
}
}
});

```

```

```

Attribute Detail

{String}
**anchor**

Determine the position of the tick with value 0. 'left' means point1 of the line, 'right' means point2,
and 'middle' is equivalent to the midpoint of the defining points. This attribute is ignored if the parent
line is of type axis.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

var li = board.create('segment', [[-4, -3], [4, 2]]);
var t = board.create('ticks', [li], {
// drawZero: true,
anchor: 'left',
drawLabels: true,
minorTicks: 0,
label: {
anchorX: 'middle',
anchorY: 'top',
offset: [0, -5]
}
});

```

```

var li = board.create('segment', [[-4, -3], [4, 2]]);
var t = board.create('ticks', [li], {
drawZero: true,
anchor: 'middle',
drawLabels: true,
minorTicks: 0,
label: {
anchorX: 'middle',
anchorY: 'top',
offset: [0, -5]
}
});

```

```

Default Value:

'left'

{Boolean}
**beautifulScientificTickLabels**

Format tick labels that were going to have scientific notation
like 5.00e+6 to look like 5•10⁶.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

var board = JXG.JSXGraph.initBoard("jxgbox", {
boundingbox: [-500000, 500000, 500000, -500000],
axis: true,
defaultAxes: {
x: {
scalable: true,
ticks: {
beautifulScientificTickLabels: true
},
},
y: {
scalable: true,
ticks: {
beautifulScientificTickLabels: true
},
}
},
});

```

```

Default Value:

false

{Number}
**digits**

If a label exceeds [../symbols/Ticks.html#maxLabelLength](../symbols/Ticks.html#maxLabelLength)Ticks#maxLabelLength this determines the number of digits used to shorten the tick label.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/Ticks.html#maxLabelLength](../symbols/Ticks.html#maxLabelLength)Ticks#maxLabelLength

Default Value:

3

{Boolean}
**drawLabels**

Draw labels yes/no

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

Default Value:

false

{Boolean}
**drawZero**

Draw the zero tick, that lies at line.point1?

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

var li = board.create('segment', [[-4, 2], [4, 2]]);
var t = board.create('ticks', [li], {
drawZero: false,
anchor: 'middle',
drawLabels: true,
minorTicks: 0,
label: {
anchorX: 'middle',
anchorY: 'top',
offset: [0, -5]
}
});

var li2 = board.create('segment', [[-4, -2], [4, -2]]);
var t2 = board.create('ticks', [li2], {
drawZero: true,
anchor: 'middle',
drawLabels: true,
minorTicks: 0,
label: {
anchorX: 'middle',
anchorY: 'top',
offset: [0, -5]
}
});

```

```

Default Value:

false

{String}
**face**

Tick face for major ticks of finite length.  By default (face: '|') this is a straight line.
Possible other values are ''. These faces are used in
JXG.Hatch for hatch marking parallel lines.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

var p1 = board.create('point', [0, 3]);
var p2 = board.create('point', [1, 3]);
var l1 = board.create('line', [p1, p2]);
var t = board.create('ticks', [l1], {ticksDistance: 2, face: '>', minorTicks: 0});

```

```

See:

hatch

Default Value:

'|'

{function}
**generateLabelText**

A function that expects two [../symbols/JXG.Coords.html](../symbols/JXG.Coords.html)JXG.Coords, the first one representing the coordinates of the
tick that is to be labeled, the second one the coordinates of the center (the tick with position 0).
The third parameter is a null, number or a string. In the latter two cases, this value is taken.
Returns a string.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

const board = JXG.JSXGraph.initBoard('jxgbox', { boundingBox: [-10, 10, 10, -10], axis: true,
defaultAxes: {
x: {
margin: -4,
ticks: {
minTicksDistance: 0,
minorTicks:4,
ticksDistance: 3,
scale: Math.PI,
scaleSymbol: 'π',
insertTicks: true
}
},
y: {}
}
});

// Generate a logarithmic labelling of the vertical axis by defining the function generateLabelText directly.
board.defaultAxes.y.ticks[0].generateLabelText = function (tick, zero) {
var value = Math.pow(10, Math.round(tick.usrCoords[2] - zero.usrCoords[2]));
return this.formatLabelText(value);
};

```

```

// Generate a logarithmic labelling of the vertical axis by setting the attribute generateLabelText.
const board = JXG.JSXGraph.initBoard('jxgbox', {
boundingBox: [-10, 10, 10, -10], axis: true,
defaultAxes: {
x: {
margin: -4,
ticks: {
minTicksDistance: 0,
minorTicks: 4,
ticksDistance: 3,
scale: Math.PI,
scaleSymbol: 'π',
insertTicks: true
}
},
y: {
ticks: {
// Generate a logarithmic labelling of the vertical axis.
generateLabelText: function (tick, zero) {
var value = Math.pow(10, Math.round(tick.usrCoords[2] - zero.usrCoords[2]));
return this.formatLabelText(value);
}
}
}
}
});

```

```

{function}
**generateLabelValue**

A function that expects two [../symbols/JXG.Coords.html](../symbols/JXG.Coords.html)JXG.Coords, the first one representing the coordinates of the
tick that is to be labeled, the second one the coordinates of the center (the tick with position 0).

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

Deprecated:

Use JGX.Options@generateLabelText

{Boolean}
**ignoreInfiniteTickEndings**

If true, ignore the tick endings attribute for infinite (full height) ticks.
This affects major and minor ticks.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/Ticks.html#tickEndings](../symbols/Ticks.html#tickEndings)Ticks#tickEndings

[../symbols/Ticks.html#majorTickEndings](../symbols/Ticks.html#majorTickEndings)Ticks#majorTickEndings

Default Value:

true

{Boolean}
**includeBoundaries**

Whether line boundaries should be included or not in the lower and upper bounds when
creating ticks. In mathematical terms: if a segment considered as interval is open (includeBoundaries:false)
or closed (includeBoundaries:true). In case of open interval, the interval is shortened by a small
&epsilon;.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

var li = board.create('segment', [[-4, 2], [4, 2]]);
var t = board.create('ticks', [li], {
includeBoundaries: true,
drawZero: true,
anchor: 'middle',
drawLabels: true,
minorTicks: 0,
label: {
anchorX: 'middle',
anchorY: 'top',
offset: [0, -5]
}
});

var li2 = board.create('segment', [[-4, -2], [4, -2]]);
var t2 = board.create('ticks', [li2], {
includeBoundaries: false,
drawZero: true,
anchor: 'middle',
drawLabels: true,
minorTicks: 0,
label: {
anchorX: 'middle',
anchorY: 'top',
offset: [0, -5]
}
});

```

```

Default Value:

false

{Boolean}
**insertTicks**

Let JSXGraph determine the distance between ticks automatically.
If true, the attribute ticksDistance is ignored.
The distance between ticks is affected by the size of the board and
the attribute minTicksDistance (in pixel).

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

// Create an axis providing two coord pairs.
var p1 = board.create('point', [0, 0]);
var p2 = board.create('point', [50, 25]);
var l1 = board.create('line', [p1, p2]);
var t = board.create('ticks', [l1], {
insertTicks: true,
majorHeight: -1,
label: {
offset: [4, -9]
},
drawLabels: true
});

```

```

See:

[../symbols/Ticks.html#ticksDistance](../symbols/Ticks.html#ticksDistance)Ticks#ticksDistance

[../symbols/Ticks.html#minTicksDistance](../symbols/Ticks.html#minTicksDistance)Ticks#minTicksDistance

Default Value:

false

**intl**

Internationalization support for ticks labels.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

// Here, locale is disabled in general, but enabled for the horizontal
// axis and the infobox.
const board = JXG.JSXGraph.initBoard(BOARDID, {
boundingbox: [-0.5, 0.5, 0.5, -0.5],
intl: {
enabled: false,
locale: 'de-DE'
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
fontSize: 12,
intl: {
enabled: true,
options: {
minimumFractionDigits: 4,
maximumFractionDigits: 5
}
}
}
});

var p = board.create('point', [0.1, 0.1], {});

```

```

See:

[../symbols/JXG.Board.html#intl](../symbols/JXG.Board.html#intl)JXG.Board#intl

[../symbols/Text.html#intl](../symbols/Text.html#intl)Text#intl

Default Value:

{
enabled: 'inherit',
options: {}
}
```

{Object}
**label**

Attributes for the ticks labels.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

Default Value:

{
tabindex: null,
layer: 7, // line
highlight: false
}
```

{Array}
**labels**

User defined labels for special ticks. Instead of the i-th tick's position, the i-th string stored in this array
is shown. If the number of strings in this array is less than the number of special ticks, the tick's position is
shown as a fallback.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

Default Value:

[]

{Number}
**majorHeight**

Total height of a major tick. If negative the full height of the board is taken.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

Default Value:

10

{Array}
**majorTickEndings**

Decides in which direction major ticks are visible. Possible values are either the constants
0=false or 1=true or a function returning 0 or 1.

In case of [0,1] the tick is only visible to the right of the line. In case of
[1,0] the tick is only visible to the left of the line.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

var board = JXG.JSXGraph.initBoard("jxgbox", {
boundingbox: [-5, 5, 5, -5],
axis: true,
defaultAxes: {
x: {
ticks: {
majorTickEndings: [1, 0],
ignoreInfiniteTickEndings: false
}
},
y: {
ticks: {
majorTickEndings: [0, 1],
ignoreInfiniteTickEndings: false
}
}
}
});

var p = board.create('point', [1, 1]);
var l = board.create('line', [1, -1, 1]);

```

```

See:

[../symbols/Ticks.html#tickEndings](../symbols/Ticks.html#tickEndings)Ticks#tickEndings

[../symbols/Ticks.html#ignoreInfiniteTickEndings](../symbols/Ticks.html#ignoreInfiniteTickEndings)Ticks#ignoreInfiniteTickEndings

Default Value:

[1, 1]

{Number}
**maxLabelLength**

The maximum number of characters a tick label can use.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/Ticks.html#digits](../symbols/Ticks.html#digits)Ticks#digits

Default Value:

5

{Number}
**minorHeight**

Total height of a minor tick. If negative the full height of the board is taken.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

Default Value:

4

{Number}
**minorTicks**

The number of minor ticks between two major ticks.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

Default Value:

4

{Number}
**minTicksDistance**

Minimum distance in pixel of equidistant ticks in case insertTicks==true.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/Ticks.html#insertTicks](../symbols/Ticks.html#insertTicks)Ticks#insertTicks

Default Value:

10

{Number}
**precision**

If a label exceeds [../symbols/Ticks.html#maxLabelLength](../symbols/Ticks.html#maxLabelLength)Ticks#maxLabelLength this determines the precision used to shorten the tick label.
Deprecated! Replaced by the attribute digits.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/Ticks.html#maxLabelLength](../symbols/Ticks.html#maxLabelLength)Ticks#maxLabelLength

[../symbols/Ticks.html#digits](../symbols/Ticks.html#digits)Ticks#digits

Default Value:

3

{Number}
**scale**

Scale the ticks but not the tick labels.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

const board = JXG.JSXGraph.initBoard('jxgbox', { boundingBox: [-10, 10, 10, -10], axis: true,
defaultAxes: {
x : {
margin: -4,
ticks: {
minTicksDistance: 0,
minorTicks:4,
ticksDistance: 3,
scale: Math.PI,
scaleSymbol: 'π',
insertTicks: true
}
},
y : {}
}
});

```

```

See:

[../symbols/Ticks.html#scaleSymbol](../symbols/Ticks.html#scaleSymbol)Ticks#scaleSymbol

Default Value:

1

{String}
**scaleSymbol**

A string that is appended to every tick, used to represent the scale
factor given in [../symbols/Ticks.html#scale](../symbols/Ticks.html#scale)Ticks#scale.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/Ticks.html#scale](../symbols/Ticks.html#scale)Ticks#scale

Default Value:

''

{Array}
**tickEndings**

Decides in which direction minor ticks are visible. Possible values are either the constants
0=false or 1=true or a function returning 0 or 1.

In case of [0,1] the tick is only visible to the right of the line. In case of
[1,0] the tick is only visible to the left of the line.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/Ticks.html#majorTickEndings](../symbols/Ticks.html#majorTickEndings)Ticks#majorTickEndings

Default Value:

[1, 1]

{Number}
**ticksDistance**

The default distance (in user coordinates, not  pixels) between two ticks. Please be aware that this value is overruled
if [../symbols/Ticks.html#insertTicks](../symbols/Ticks.html#insertTicks)Ticks#insertTicks is set to true. In case, [../symbols/Ticks.html#insertTicks](../symbols/Ticks.html#insertTicks)Ticks#insertTicks is false, the maximum number of ticks
is hard coded to be less than 2048.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/Ticks.html#insertTicks](../symbols/Ticks.html#insertTicks)Ticks#insertTicks

Default Value:

1

**ticksPerLabel**

By default, i.e. if ticksPerLabel==false, labels are generated for major ticks, only.
If ticksPerLabel is set to a(n integer) number, this denotes the number of minor ticks
between two labels.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

const board = JXG.JSXGraph.initBoard('jxgbox', {
boundingbox: [-4, 4, 4, -4],
axis: true,
defaultAxes: {
x: {
ticks: {
minorTicks: 7,
ticksPerLabel: 4,
minorHeight: 20,
}
},
y: {
ticks: {
minorTicks: 3,
ticksPerLabel: 2,
minorHeight: 20
}
}
}
});

```

```

Default Value:

false

{String}
**type**

Set the ticks type.
Possible values are 'linear' or 'polar'.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

var ax = board.create('axis', [[0,0], [1,0]], {
needsRegularUpdate: false,
ticks: {
type: 'linear',
majorHeight: 0
}
});
var ay = board.create('axis', [[0,0], [0,1]], {
ticks: {
type: 'polar'
}
});

var p = board.create('point', [3, 2]);

```

```

Default Value:

'linear'

{Boolean}
**useUnicodeMinus**

Use the unicode character 0x2212, i.e. the HTML entity &minus; as minus sign.
That is &minus;1 instead of -1.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

Default Value:

true

Attributes borrowed from other Elements

Attributes borrowed from class [../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement: [../symbols/JXG.GeometryElement.html#aria](../symbols/JXG.GeometryElement.html#aria)aria, [../symbols/JXG.GeometryElement.html#cssClass](../symbols/JXG.GeometryElement.html#cssClass)cssClass, [../symbols/JXG.GeometryElement.html#dash](../symbols/JXG.GeometryElement.html#dash)dash, [../symbols/JXG.GeometryElement.html#dashScale](../symbols/JXG.GeometryElement.html#dashScale)dashScale, [../symbols/JXG.GeometryElement.html#draft](../symbols/JXG.GeometryElement.html#draft)draft, [../symbols/JXG.GeometryElement.html#dragToTopOfLayer](../symbols/JXG.GeometryElement.html#dragToTopOfLayer)dragToTopOfLayer, [../symbols/JXG.GeometryElement.html#element3D](../symbols/JXG.GeometryElement.html#element3D)element3D, [../symbols/JXG.GeometryElement.html#fillColor](../symbols/JXG.GeometryElement.html#fillColor)fillColor, [../symbols/JXG.GeometryElement.html#fillOpacity](../symbols/JXG.GeometryElement.html#fillOpacity)fillOpacity, [../symbols/JXG.GeometryElement.html#fixed](../symbols/JXG.GeometryElement.html#fixed)fixed, [../symbols/JXG.GeometryElement.html#frozen](../symbols/JXG.GeometryElement.html#frozen)frozen, [../symbols/JXG.GeometryElement.html#gradient](../symbols/JXG.GeometryElement.html#gradient)gradient, [../symbols/JXG.GeometryElement.html#gradientAngle](../symbols/JXG.GeometryElement.html#gradientAngle)gradientAngle, [../symbols/JXG.GeometryElement.html#gradientCX](../symbols/JXG.GeometryElement.html#gradientCX)gradientCX, [../symbols/JXG.GeometryElement.html#gradientCY](../symbols/JXG.GeometryElement.html#gradientCY)gradientCY, [../symbols/JXG.GeometryElement.html#gradientEndOffset](../symbols/JXG.GeometryElement.html#gradientEndOffset)gradientEndOffset, [../symbols/JXG.GeometryElement.html#gradientFR](../symbols/JXG.GeometryElement.html#gradientFR)gradientFR, [../symbols/JXG.GeometryElement.html#gradientFX](../symbols/JXG.GeometryElement.html#gradientFX)gradientFX, [../symbols/JXG.GeometryElement.html#gradientFY](../symbols/JXG.GeometryElement.html#gradientFY)gradientFY, [../symbols/JXG.GeometryElement.html#gradientR](../symbols/JXG.GeometryElement.html#gradientR)gradientR, [../symbols/JXG.GeometryElement.html#gradientSecondColor](../symbols/JXG.GeometryElement.html#gradientSecondColor)gradientSecondColor, [../symbols/JXG.GeometryElement.html#gradientSecondOpacity](../symbols/JXG.GeometryElement.html#gradientSecondOpacity)gradientSecondOpacity, [../symbols/JXG.GeometryElement.html#gradientStartOffset](../symbols/JXG.GeometryElement.html#gradientStartOffset)gradientStartOffset, [../symbols/JXG.GeometryElement.html#highlight](../symbols/JXG.GeometryElement.html#highlight)highlight, [../symbols/JXG.GeometryElement.html#highlightCssClass](../symbols/JXG.GeometryElement.html#highlightCssClass)highlightCssClass, [../symbols/JXG.GeometryElement.html#highlightFillColor](../symbols/JXG.GeometryElement.html#highlightFillColor)highlightFillColor, [../symbols/JXG.GeometryElement.html#highlightFillOpacity](../symbols/JXG.GeometryElement.html#highlightFillOpacity)highlightFillOpacity, [../symbols/JXG.GeometryElement.html#highlightStrokeColor](../symbols/JXG.GeometryElement.html#highlightStrokeColor)highlightStrokeColor, [../symbols/JXG.GeometryElement.html#highlightStrokeOpacity](../symbols/JXG.GeometryElement.html#highlightStrokeOpacity)highlightStrokeOpacity, [../symbols/JXG.GeometryElement.html#highlightStrokeWidth](../symbols/JXG.GeometryElement.html#highlightStrokeWidth)highlightStrokeWidth, [../symbols/JXG.GeometryElement.html#ignoreForLabelAutoposition](../symbols/JXG.GeometryElement.html#ignoreForLabelAutoposition)ignoreForLabelAutoposition, [../symbols/JXG.GeometryElement.html#isLabel](../symbols/JXG.GeometryElement.html#isLabel)isLabel, [../symbols/JXG.GeometryElement.html#layer](../symbols/JXG.GeometryElement.html#layer)layer, [../symbols/JXG.GeometryElement.html#lineCap](../symbols/JXG.GeometryElement.html#lineCap)lineCap, [../symbols/JXG.GeometryElement.html#needsRegularUpdate](../symbols/JXG.GeometryElement.html#needsRegularUpdate)needsRegularUpdate, [../symbols/JXG.GeometryElement.html#nonnegativeOnly](../symbols/JXG.GeometryElement.html#nonnegativeOnly)nonnegativeOnly, [../symbols/JXG.GeometryElement.html#priv](../symbols/JXG.GeometryElement.html#priv)priv, [../symbols/JXG.GeometryElement.html#rotatable](../symbols/JXG.GeometryElement.html#rotatable)rotatable, [../symbols/JXG.GeometryElement.html#scalable](../symbols/JXG.GeometryElement.html#scalable)scalable, [../symbols/JXG.GeometryElement.html#shadow](../symbols/JXG.GeometryElement.html#shadow)shadow, [../symbols/JXG.GeometryElement.html#snapToGrid](../symbols/JXG.GeometryElement.html#snapToGrid)snapToGrid, [../symbols/JXG.GeometryElement.html#strokeColor](../symbols/JXG.GeometryElement.html#strokeColor)strokeColor, [../symbols/JXG.GeometryElement.html#strokeOpacity](../symbols/JXG.GeometryElement.html#strokeOpacity)strokeOpacity, [../symbols/JXG.GeometryElement.html#strokeWidth](../symbols/JXG.GeometryElement.html#strokeWidth)strokeWidth, [../symbols/JXG.GeometryElement.html#tabindex](../symbols/JXG.GeometryElement.html#tabindex)tabindex, [../symbols/JXG.GeometryElement.html#trace](../symbols/JXG.GeometryElement.html#trace)trace, [../symbols/JXG.GeometryElement.html#traceAttributes](../symbols/JXG.GeometryElement.html#traceAttributes)traceAttributes, [../symbols/JXG.GeometryElement.html#transitionDuration](../symbols/JXG.GeometryElement.html#transitionDuration)transitionDuration, [../symbols/JXG.GeometryElement.html#transitionProperties](../symbols/JXG.GeometryElement.html#transitionProperties)transitionProperties, [../symbols/JXG.GeometryElement.html#visible](../symbols/JXG.GeometryElement.html#visible)visible, [../symbols/JXG.GeometryElement.html#withLabel](../symbols/JXG.GeometryElement.html#withLabel)withLabel

Fields borrowed from other Elements

Fields borrowed from class [../symbols/JXG.Ticks.html](../symbols/JXG.Ticks.html)JXG.Ticks: [../symbols/JXG.Ticks.html#board](../symbols/JXG.Ticks.html#board)board, [../symbols/JXG.Ticks.html#equidistant](../symbols/JXG.Ticks.html#equidistant)equidistant, [../symbols/JXG.Ticks.html#fixedTicks](../symbols/JXG.Ticks.html#fixedTicks)fixedTicks, [../symbols/JXG.Ticks.html#labelCounter](../symbols/JXG.Ticks.html#labelCounter)labelCounter, [../symbols/JXG.Ticks.html#labelsData](../symbols/JXG.Ticks.html#labelsData)labelsData, [../symbols/JXG.Ticks.html#line](../symbols/JXG.Ticks.html#line)line, [../symbols/JXG.Ticks.html#ticks](../symbols/JXG.Ticks.html#ticks)ticks
Fields borrowed from class [../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement: [../symbols/JXG.GeometryElement.html#_org_type](../symbols/JXG.GeometryElement.html#_org_type)_org_type, [../symbols/JXG.GeometryElement.html#_pos](../symbols/JXG.GeometryElement.html#_pos)_pos, [../symbols/JXG.GeometryElement.html#ancestors](../symbols/JXG.GeometryElement.html#ancestors)ancestors, [../symbols/JXG.GeometryElement.html#baseElement](../symbols/JXG.GeometryElement.html#baseElement)baseElement, [../symbols/JXG.GeometryElement.html#childElements](../symbols/JXG.GeometryElement.html#childElements)childElements, [../symbols/JXG.GeometryElement.html#descendants](../symbols/JXG.GeometryElement.html#descendants)descendants, [../symbols/JXG.GeometryElement.html#dump](../symbols/JXG.GeometryElement.html#dump)dump, [../symbols/JXG.GeometryElement.html#elementClass](../symbols/JXG.GeometryElement.html#elementClass)elementClass, [../symbols/JXG.GeometryElement.html#elType](../symbols/JXG.GeometryElement.html#elType)elType, [../symbols/JXG.GeometryElement.html#hasLabel](../symbols/JXG.GeometryElement.html#hasLabel)hasLabel, [../symbols/JXG.GeometryElement.html#highlighted](../symbols/JXG.GeometryElement.html#highlighted)highlighted, [../symbols/JXG.GeometryElement.html#id](../symbols/JXG.GeometryElement.html#id)id, [../symbols/JXG.GeometryElement.html#inherits](../symbols/JXG.GeometryElement.html#inherits)inherits, [../symbols/JXG.GeometryElement.html#isDraggable](../symbols/JXG.GeometryElement.html#isDraggable)isDraggable, [../symbols/JXG.GeometryElement.html#isReal](../symbols/JXG.GeometryElement.html#isReal)isReal, [../symbols/JXG.GeometryElement.html#lastDragTime](../symbols/JXG.GeometryElement.html#lastDragTime)lastDragTime, [../symbols/JXG.GeometryElement.html#methodMap](../symbols/JXG.GeometryElement.html#methodMap)methodMap, [../symbols/JXG.GeometryElement.html#mouseover](../symbols/JXG.GeometryElement.html#mouseover)mouseover, [../symbols/JXG.GeometryElement.html#name](../symbols/JXG.GeometryElement.html#name)name, [../symbols/JXG.GeometryElement.html#needsUpdate](../symbols/JXG.GeometryElement.html#needsUpdate)needsUpdate, [../symbols/JXG.GeometryElement.html#notExistingParents](../symbols/JXG.GeometryElement.html#notExistingParents)notExistingParents, [../symbols/JXG.GeometryElement.html#numTraces](../symbols/JXG.GeometryElement.html#numTraces)numTraces, [../symbols/JXG.GeometryElement.html#parents](../symbols/JXG.GeometryElement.html#parents)parents, [../symbols/JXG.GeometryElement.html#quadraticform](../symbols/JXG.GeometryElement.html#quadraticform)quadraticform, [../symbols/JXG.GeometryElement.html#rendNode](../symbols/JXG.GeometryElement.html#rendNode)rendNode, [../symbols/JXG.GeometryElement.html#stdform](../symbols/JXG.GeometryElement.html#stdform)stdform, [../symbols/JXG.GeometryElement.html#subs](../symbols/JXG.GeometryElement.html#subs)subs, [../symbols/JXG.GeometryElement.html#symbolic](../symbols/JXG.GeometryElement.html#symbolic)symbolic, [../symbols/JXG.GeometryElement.html#traces](../symbols/JXG.GeometryElement.html#traces)traces, [../symbols/JXG.GeometryElement.html#transformations](../symbols/JXG.GeometryElement.html#transformations)transformations, [../symbols/JXG.GeometryElement.html#visProp](../symbols/JXG.GeometryElement.html#visProp)visProp, [../symbols/JXG.GeometryElement.html#visPropCalc](../symbols/JXG.GeometryElement.html#visPropCalc)visPropCalc

Methods borrowed from other Elements

Methods borrowed from class [../symbols/JXG.Ticks.html](../symbols/JXG.Ticks.html)JXG.Ticks: [../symbols/JXG.Ticks.html#_isInsideCanvas](../symbols/JXG.Ticks.html#_isInsideCanvas)_isInsideCanvas, [../symbols/JXG.Ticks.html#beautifyScientificNotationLabel](../symbols/JXG.Ticks.html#beautifyScientificNotationLabel)beautifyScientificNotationLabel, [../symbols/JXG.Ticks.html#calculateTicksCoordinates](../symbols/JXG.Ticks.html#calculateTicksCoordinates)calculateTicksCoordinates, [../symbols/JXG.Ticks.html#createTickPath](../symbols/JXG.Ticks.html#createTickPath)createTickPath, [../symbols/JXG.Ticks.html#formatLabelText](../symbols/JXG.Ticks.html#formatLabelText)formatLabelText, [../symbols/JXG.Ticks.html#generateEquidistantTicks](../symbols/JXG.Ticks.html#generateEquidistantTicks)generateEquidistantTicks, [../symbols/JXG.Ticks.html#generateFixedTicks](../symbols/JXG.Ticks.html#generateFixedTicks)generateFixedTicks, [../symbols/JXG.Ticks.html#generateLabelData](../symbols/JXG.Ticks.html#generateLabelData)generateLabelData, [../symbols/JXG.Ticks.html#getDistanceFromZero](../symbols/JXG.Ticks.html#getDistanceFromZero)getDistanceFromZero, [../symbols/JXG.Ticks.html#getDistanceMajorTicks](../symbols/JXG.Ticks.html#getDistanceMajorTicks)getDistanceMajorTicks, [../symbols/JXG.Ticks.html#getLowerAndUpperBounds](../symbols/JXG.Ticks.html#getLowerAndUpperBounds)getLowerAndUpperBounds, [../symbols/JXG.Ticks.html#getXandYdeltas](../symbols/JXG.Ticks.html#getXandYdeltas)getXandYdeltas, [../symbols/JXG.Ticks.html#getZeroCoordinates](../symbols/JXG.Ticks.html#getZeroCoordinates)getZeroCoordinates, [../symbols/JXG.Ticks.html#hasPoint](../symbols/JXG.Ticks.html#hasPoint)hasPoint, [../symbols/JXG.Ticks.html#processTickPosition](../symbols/JXG.Ticks.html#processTickPosition)processTickPosition, [../symbols/JXG.Ticks.html#setPositionDirectly](../symbols/JXG.Ticks.html#setPositionDirectly)setPositionDirectly, [../symbols/JXG.Ticks.html#setTicksSizeVariables](../symbols/JXG.Ticks.html#setTicksSizeVariables)setTicksSizeVariables, [../symbols/JXG.Ticks.html#update](../symbols/JXG.Ticks.html#update)update, [../symbols/JXG.Ticks.html#updateRenderer](../symbols/JXG.Ticks.html#updateRenderer)updateRenderer, [../symbols/JXG.Ticks.html#updateRendererLabels](../symbols/JXG.Ticks.html#updateRendererLabels)updateRendererLabels
Methods borrowed from class [../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement: [../symbols/JXG.GeometryElement.html#_set](../symbols/JXG.GeometryElement.html#_set)_set, [../symbols/JXG.GeometryElement.html#addChild](../symbols/JXG.GeometryElement.html#addChild)addChild, [../symbols/JXG.GeometryElement.html#addDescendants](../symbols/JXG.GeometryElement.html#addDescendants)addDescendants, [../symbols/JXG.GeometryElement.html#addParents](../symbols/JXG.GeometryElement.html#addParents)addParents, [../symbols/JXG.GeometryElement.html#addParentsFromJCFunctions](../symbols/JXG.GeometryElement.html#addParentsFromJCFunctions)addParentsFromJCFunctions, [../symbols/JXG.GeometryElement.html#addRotation](../symbols/JXG.GeometryElement.html#addRotation)addRotation, [../symbols/JXG.GeometryElement.html#addTicks](../symbols/JXG.GeometryElement.html#addTicks)addTicks, [../symbols/JXG.GeometryElement.html#addTransform](../symbols/JXG.GeometryElement.html#addTransform)addTransform, [../symbols/JXG.GeometryElement.html#animate](../symbols/JXG.GeometryElement.html#animate)animate, [../symbols/JXG.GeometryElement.html#bounds](../symbols/JXG.GeometryElement.html#bounds)bounds, [../symbols/JXG.GeometryElement.html#clearTrace](../symbols/JXG.GeometryElement.html#clearTrace)clearTrace, [../symbols/JXG.GeometryElement.html#cloneToBackground](../symbols/JXG.GeometryElement.html#cloneToBackground)cloneToBackground, [../symbols/JXG.GeometryElement.html#countChildren](../symbols/JXG.GeometryElement.html#countChildren)countChildren, [../symbols/JXG.GeometryElement.html#createGradient](../symbols/JXG.GeometryElement.html#createGradient)createGradient, [../symbols/JXG.GeometryElement.html#createLabel](../symbols/JXG.GeometryElement.html#createLabel)createLabel, [../symbols/JXG.GeometryElement.html#draggable](../symbols/JXG.GeometryElement.html#draggable)draggable, [../symbols/JXG.GeometryElement.html#eval](../symbols/JXG.GeometryElement.html#eval)eval, [../symbols/JXG.GeometryElement.html#evalVisProp](../symbols/JXG.GeometryElement.html#evalVisProp)evalVisProp, [../symbols/JXG.GeometryElement.html#formatNumberLocale](../symbols/JXG.GeometryElement.html#formatNumberLocale)formatNumberLocale, [../symbols/JXG.GeometryElement.html#fullUpdate](../symbols/JXG.GeometryElement.html#fullUpdate)fullUpdate, [../symbols/JXG.GeometryElement.html#generatePolynomial](../symbols/JXG.GeometryElement.html#generatePolynomial)generatePolynomial, [../symbols/JXG.GeometryElement.html#getAttribute](../symbols/JXG.GeometryElement.html#getAttribute)getAttribute, [../symbols/JXG.GeometryElement.html#getAttributes](../symbols/JXG.GeometryElement.html#getAttributes)getAttributes, [../symbols/JXG.GeometryElement.html#getLabelAnchor](../symbols/JXG.GeometryElement.html#getLabelAnchor)getLabelAnchor, [../symbols/JXG.GeometryElement.html#getName](../symbols/JXG.GeometryElement.html#getName)getName, [../symbols/JXG.GeometryElement.html#getParents](../symbols/JXG.GeometryElement.html#getParents)getParents, [../symbols/JXG.GeometryElement.html#getProperty](../symbols/JXG.GeometryElement.html#getProperty)getProperty, [../symbols/JXG.GeometryElement.html#getSnapSizes](../symbols/JXG.GeometryElement.html#getSnapSizes)getSnapSizes, [../symbols/JXG.GeometryElement.html#getTextAnchor](../symbols/JXG.GeometryElement.html#getTextAnchor)getTextAnchor, [../symbols/JXG.GeometryElement.html#getType](../symbols/JXG.GeometryElement.html#getType)getType, [../symbols/JXG.GeometryElement.html#handleSnapToGrid](../symbols/JXG.GeometryElement.html#handleSnapToGrid)handleSnapToGrid, [../symbols/JXG.GeometryElement.html#hide](../symbols/JXG.GeometryElement.html#hide)hide, [../symbols/JXG.GeometryElement.html#hideElement](../symbols/JXG.GeometryElement.html#hideElement)hideElement, [../symbols/JXG.GeometryElement.html#noHighlight](../symbols/JXG.GeometryElement.html#noHighlight)noHighlight, [../symbols/JXG.GeometryElement.html#normalize](../symbols/JXG.GeometryElement.html#normalize)normalize, [../symbols/JXG.GeometryElement.html#prepareUpdate](../symbols/JXG.GeometryElement.html#prepareUpdate)prepareUpdate, [../symbols/JXG.GeometryElement.html#remove](../symbols/JXG.GeometryElement.html#remove)remove, [../symbols/JXG.GeometryElement.html#removeAllTicks](../symbols/JXG.GeometryElement.html#removeAllTicks)removeAllTicks, [../symbols/JXG.GeometryElement.html#removeChild](../symbols/JXG.GeometryElement.html#removeChild)removeChild, [../symbols/JXG.GeometryElement.html#removeDescendants](../symbols/JXG.GeometryElement.html#removeDescendants)removeDescendants, [../symbols/JXG.GeometryElement.html#removeTicks](../symbols/JXG.GeometryElement.html#removeTicks)removeTicks, [../symbols/JXG.GeometryElement.html#resolveShortcuts](../symbols/JXG.GeometryElement.html#resolveShortcuts)resolveShortcuts, [../symbols/JXG.GeometryElement.html#setArrow](../symbols/JXG.GeometryElement.html#setArrow)setArrow, [../symbols/JXG.GeometryElement.html#setAttribute](../symbols/JXG.GeometryElement.html#setAttribute)setAttribute, [../symbols/JXG.GeometryElement.html#setDash](../symbols/JXG.GeometryElement.html#setDash)setDash, [../symbols/JXG.GeometryElement.html#setDisplayRendNode](../symbols/JXG.GeometryElement.html#setDisplayRendNode)setDisplayRendNode, [../symbols/JXG.GeometryElement.html#setLabel](../symbols/JXG.GeometryElement.html#setLabel)setLabel, [../symbols/JXG.GeometryElement.html#setLabelText](../symbols/JXG.GeometryElement.html#setLabelText)setLabelText, [../symbols/JXG.GeometryElement.html#setName](../symbols/JXG.GeometryElement.html#setName)setName, [../symbols/JXG.GeometryElement.html#setParents](../symbols/JXG.GeometryElement.html#setParents)setParents, [../symbols/JXG.GeometryElement.html#setPosition](../symbols/JXG.GeometryElement.html#setPosition)setPosition, [../symbols/JXG.GeometryElement.html#setProperty](../symbols/JXG.GeometryElement.html#setProperty)setProperty, [../symbols/JXG.GeometryElement.html#show](../symbols/JXG.GeometryElement.html#show)show, [../symbols/JXG.GeometryElement.html#showElement](../symbols/JXG.GeometryElement.html#showElement)showElement, [../symbols/JXG.GeometryElement.html#snapToPoints](../symbols/JXG.GeometryElement.html#snapToPoints)snapToPoints, [../symbols/JXG.GeometryElement.html#updateVisibility](../symbols/JXG.GeometryElement.html#updateVisibility)updateVisibility, [../symbols/JXG.GeometryElement.html#useLocale](../symbols/JXG.GeometryElement.html#useLocale)useLocale

Events borrowed from other Elements

Events borrowed from class [../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement: [../symbols/JXG.GeometryElement.html#event:attribute](../symbols/JXG.GeometryElement.html#event:attribute)attribute, [../symbols/JXG.GeometryElement.html#event:attribute:key](../symbols/JXG.GeometryElement.html#event:attribute:key)attribute:key, [../symbols/JXG.GeometryElement.html#event:down](../symbols/JXG.GeometryElement.html#event:down)down, [../symbols/JXG.GeometryElement.html#event:drag](../symbols/JXG.GeometryElement.html#event:drag)drag, [../symbols/JXG.GeometryElement.html#event:keydrag](../symbols/JXG.GeometryElement.html#event:keydrag)keydrag, [../symbols/JXG.GeometryElement.html#event:mousedown](../symbols/JXG.GeometryElement.html#event:mousedown)mousedown, [../symbols/JXG.GeometryElement.html#event:mousedrag](../symbols/JXG.GeometryElement.html#event:mousedrag)mousedrag, [../symbols/JXG.GeometryElement.html#event:mousemove](../symbols/JXG.GeometryElement.html#event:mousemove)mousemove, [../symbols/JXG.GeometryElement.html#event:mouseout](../symbols/JXG.GeometryElement.html#event:mouseout)mouseout, [../symbols/JXG.GeometryElement.html#event:mouseover](../symbols/JXG.GeometryElement.html#event:mouseover)mouseover, [../symbols/JXG.GeometryElement.html#event:mouseup](../symbols/JXG.GeometryElement.html#event:mouseup)mouseup, [../symbols/JXG.GeometryElement.html#event:move](../symbols/JXG.GeometryElement.html#event:move)move, [../symbols/JXG.GeometryElement.html#event:out](../symbols/JXG.GeometryElement.html#event:out)out, [../symbols/JXG.GeometryElement.html#event:over](../symbols/JXG.GeometryElement.html#event:over)over, [../symbols/JXG.GeometryElement.html#event:pendown](../symbols/JXG.GeometryElement.html#event:pendown)pendown, [../symbols/JXG.GeometryElement.html#event:pendrag](../symbols/JXG.GeometryElement.html#event:pendrag)pendrag, [../symbols/JXG.GeometryElement.html#event:penup](../symbols/JXG.GeometryElement.html#event:penup)penup, [../symbols/JXG.GeometryElement.html#event:touchdown](../symbols/JXG.GeometryElement.html#event:touchdown)touchdown, [../symbols/JXG.GeometryElement.html#event:touchdrag](../symbols/JXG.GeometryElement.html#event:touchdrag)touchdrag, [../symbols/JXG.GeometryElement.html#event:touchup](../symbols/JXG.GeometryElement.html#event:touchup)touchup, [../symbols/JXG.GeometryElement.html#event:up](../symbols/JXG.GeometryElement.html#event:up)up

Documentation generated by [https://www.npmjs.com/package/jsdoc-toolkit](https://www.npmjs.com/package/jsdoc-toolkit)JsDoc Toolkit 2.4.0 on Wed Nov 19 2025 13:52:21 GMT+0100 (Mitteleuropäische Normalzeit)