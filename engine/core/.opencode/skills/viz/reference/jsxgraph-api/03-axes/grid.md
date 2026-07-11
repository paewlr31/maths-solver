#

Element Grid

**[../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement**
↳ **[../symbols/JXG.Curve.html](../symbols/JXG.Curve.html)JXG.Curve**
↳ **Grid**

A grid is a mesh consisting of vertical and horizontal lines or other geometrical objects.

*Defined in: * [../symbols/src/src_element_grid.js.html](../symbols/src/src_element_grid.js.html)grid.js.

Extends
[../symbols/JXG.Curve.html](../symbols/JXG.Curve.html)JXG.Curve.

Element Summary

Constructor Attributes
Constructor Name and Description

**[../symbols/Grid.html#constructor](../symbols/Grid.html#constructor)Grid**

A grid is a set of vertical and horizontal lines or other geometrical objects (faces)
to support the user with element placement or to improve determination of position.

Attributes Summary

Field Attributes
Field Name and Description

**[../symbols/Grid.html#drawZero](../symbols/Grid.html#drawZero)drawZero**

This attribute determines whether the grid elements located at x=0, y=0
and (for major grid only) at (0, 0) are displayed.

**[../symbols/Grid.html#face](../symbols/Grid.html#face)face**

Appearance of grid elements.

**[../symbols/Grid.html#forceSquare](../symbols/Grid.html#forceSquare)forceSquare**

To print a quadratic grid with same distance of major grid elements in x- and y-direction.

**[../symbols/Grid.html#gridX](../symbols/Grid.html#gridX)gridX**

Deprecated.

**[../symbols/Grid.html#gridY](../symbols/Grid.html#gridY)gridY**

Deprecated.

**[../symbols/Grid.html#includeBoundaries](../symbols/Grid.html#includeBoundaries)includeBoundaries**

To decide whether major or minor grid elements on boundaries of the boundingBox shall be shown, half-ones as well.

**[../symbols/Grid.html#major](../symbols/Grid.html#major)major**

This object contains the attributes for major grid elements.

**[../symbols/Grid.html#majorStep](../symbols/Grid.html#majorStep)majorStep**

Distance of major grid elements.

**[../symbols/Grid.html#margin](../symbols/Grid.html#margin)margin**

This number (pixel value) controls where grid elements end at the canvas edge.

**[../symbols/Grid.html#minor](../symbols/Grid.html#minor)minor**

This object contains the attributes for minor grid elements.

**[../symbols/Grid.html#minorElements](../symbols/Grid.html#minorElements)minorElements**

Number of elements in minor grid between elements of the major grid.

**[../symbols/Grid.html#polygonVertices](../symbols/Grid.html#polygonVertices)polygonVertices**

Number of vertices for face 'polygon'.

**[../symbols/Grid.html#size](../symbols/Grid.html#size)size**

Size of grid elements.

<private>

**[../symbols/Grid.html#themes](../symbols/Grid.html#themes)themes**

Array of theme attributes.

Methods borrowed from class [../symbols/JXG.Curve.html](../symbols/JXG.Curve.html)JXG.Curve: [../symbols/JXG.Curve.html#addTransform](../symbols/JXG.Curve.html#addTransform)addTransform, [../symbols/JXG.Curve.html#allocatePoints](../symbols/JXG.Curve.html#allocatePoints)allocatePoints, [../symbols/JXG.Curve.html#Ft](../symbols/JXG.Curve.html#Ft)Ft, [../symbols/JXG.Curve.html#generateTerm](../symbols/JXG.Curve.html#generateTerm)generateTerm, [../symbols/JXG.Curve.html#getLabelPosition](../symbols/JXG.Curve.html#getLabelPosition)getLabelPosition, [../symbols/JXG.Curve.html#getTransformationSource](../symbols/JXG.Curve.html#getTransformationSource)getTransformationSource, [../symbols/JXG.Curve.html#hasPoint](../symbols/JXG.Curve.html#hasPoint)hasPoint, [../symbols/JXG.Curve.html#interpolationFunctionFromArray](../symbols/JXG.Curve.html#interpolationFunctionFromArray)interpolationFunctionFromArray, [../symbols/JXG.Curve.html#maxX](../symbols/JXG.Curve.html#maxX)maxX, [../symbols/JXG.Curve.html#minX](../symbols/JXG.Curve.html#minX)minX, [../symbols/JXG.Curve.html#moveTo](../symbols/JXG.Curve.html#moveTo)moveTo, [../symbols/JXG.Curve.html#notifyParents](../symbols/JXG.Curve.html#notifyParents)notifyParents, [../symbols/JXG.Curve.html#update](../symbols/JXG.Curve.html#update)update, [../symbols/JXG.Curve.html#updateCurve](../symbols/JXG.Curve.html#updateCurve)updateCurve, [../symbols/JXG.Curve.html#updateDataArray](../symbols/JXG.Curve.html#updateDataArray)updateDataArray, [../symbols/JXG.Curve.html#updateRenderer](../symbols/JXG.Curve.html#updateRenderer)updateRenderer, [../symbols/JXG.Curve.html#updateTransform](../symbols/JXG.Curve.html#updateTransform)updateTransform, [../symbols/JXG.Curve.html#X](../symbols/JXG.Curve.html#X)X, [../symbols/JXG.Curve.html#Y](../symbols/JXG.Curve.html#Y)Y, [../symbols/JXG.Curve.html#Z](../symbols/JXG.Curve.html#Z)Z
Methods borrowed from class [../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement: [../symbols/JXG.GeometryElement.html#_set](../symbols/JXG.GeometryElement.html#_set)_set, [../symbols/JXG.GeometryElement.html#addChild](../symbols/JXG.GeometryElement.html#addChild)addChild, [../symbols/JXG.GeometryElement.html#addDescendants](../symbols/JXG.GeometryElement.html#addDescendants)addDescendants, [../symbols/JXG.GeometryElement.html#addParents](../symbols/JXG.GeometryElement.html#addParents)addParents, [../symbols/JXG.GeometryElement.html#addParentsFromJCFunctions](../symbols/JXG.GeometryElement.html#addParentsFromJCFunctions)addParentsFromJCFunctions, [../symbols/JXG.GeometryElement.html#addRotation](../symbols/JXG.GeometryElement.html#addRotation)addRotation, [../symbols/JXG.GeometryElement.html#addTicks](../symbols/JXG.GeometryElement.html#addTicks)addTicks, [../symbols/JXG.GeometryElement.html#animate](../symbols/JXG.GeometryElement.html#animate)animate, [../symbols/JXG.GeometryElement.html#bounds](../symbols/JXG.GeometryElement.html#bounds)bounds, [../symbols/JXG.GeometryElement.html#clearTrace](../symbols/JXG.GeometryElement.html#clearTrace)clearTrace, [../symbols/JXG.GeometryElement.html#cloneToBackground](../symbols/JXG.GeometryElement.html#cloneToBackground)cloneToBackground, [../symbols/JXG.GeometryElement.html#countChildren](../symbols/JXG.GeometryElement.html#countChildren)countChildren, [../symbols/JXG.GeometryElement.html#createGradient](../symbols/JXG.GeometryElement.html#createGradient)createGradient, [../symbols/JXG.GeometryElement.html#createLabel](../symbols/JXG.GeometryElement.html#createLabel)createLabel, [../symbols/JXG.GeometryElement.html#draggable](../symbols/JXG.GeometryElement.html#draggable)draggable, [../symbols/JXG.GeometryElement.html#eval](../symbols/JXG.GeometryElement.html#eval)eval, [../symbols/JXG.GeometryElement.html#evalVisProp](../symbols/JXG.GeometryElement.html#evalVisProp)evalVisProp, [../symbols/JXG.GeometryElement.html#formatNumberLocale](../symbols/JXG.GeometryElement.html#formatNumberLocale)formatNumberLocale, [../symbols/JXG.GeometryElement.html#fullUpdate](../symbols/JXG.GeometryElement.html#fullUpdate)fullUpdate, [../symbols/JXG.GeometryElement.html#generatePolynomial](../symbols/JXG.GeometryElement.html#generatePolynomial)generatePolynomial, [../symbols/JXG.GeometryElement.html#getAttribute](../symbols/JXG.GeometryElement.html#getAttribute)getAttribute, [../symbols/JXG.GeometryElement.html#getAttributes](../symbols/JXG.GeometryElement.html#getAttributes)getAttributes, [../symbols/JXG.GeometryElement.html#getLabelAnchor](../symbols/JXG.GeometryElement.html#getLabelAnchor)getLabelAnchor, [../symbols/JXG.GeometryElement.html#getName](../symbols/JXG.GeometryElement.html#getName)getName, [../symbols/JXG.GeometryElement.html#getParents](../symbols/JXG.GeometryElement.html#getParents)getParents, [../symbols/JXG.GeometryElement.html#getProperty](../symbols/JXG.GeometryElement.html#getProperty)getProperty, [../symbols/JXG.GeometryElement.html#getSnapSizes](../symbols/JXG.GeometryElement.html#getSnapSizes)getSnapSizes, [../symbols/JXG.GeometryElement.html#getTextAnchor](../symbols/JXG.GeometryElement.html#getTextAnchor)getTextAnchor, [../symbols/JXG.GeometryElement.html#getType](../symbols/JXG.GeometryElement.html#getType)getType, [../symbols/JXG.GeometryElement.html#handleSnapToGrid](../symbols/JXG.GeometryElement.html#handleSnapToGrid)handleSnapToGrid, [../symbols/JXG.GeometryElement.html#hide](../symbols/JXG.GeometryElement.html#hide)hide, [../symbols/JXG.GeometryElement.html#hideElement](../symbols/JXG.GeometryElement.html#hideElement)hideElement, [../symbols/JXG.GeometryElement.html#noHighlight](../symbols/JXG.GeometryElement.html#noHighlight)noHighlight, [../symbols/JXG.GeometryElement.html#normalize](../symbols/JXG.GeometryElement.html#normalize)normalize, [../symbols/JXG.GeometryElement.html#prepareUpdate](../symbols/JXG.GeometryElement.html#prepareUpdate)prepareUpdate, [../symbols/JXG.GeometryElement.html#remove](../symbols/JXG.GeometryElement.html#remove)remove, [../symbols/JXG.GeometryElement.html#removeAllTicks](../symbols/JXG.GeometryElement.html#removeAllTicks)removeAllTicks, [../symbols/JXG.GeometryElement.html#removeChild](../symbols/JXG.GeometryElement.html#removeChild)removeChild, [../symbols/JXG.GeometryElement.html#removeDescendants](../symbols/JXG.GeometryElement.html#removeDescendants)removeDescendants, [../symbols/JXG.GeometryElement.html#removeTicks](../symbols/JXG.GeometryElement.html#removeTicks)removeTicks, [../symbols/JXG.GeometryElement.html#resolveShortcuts](../symbols/JXG.GeometryElement.html#resolveShortcuts)resolveShortcuts, [../symbols/JXG.GeometryElement.html#setArrow](../symbols/JXG.GeometryElement.html#setArrow)setArrow, [../symbols/JXG.GeometryElement.html#setAttribute](../symbols/JXG.GeometryElement.html#setAttribute)setAttribute, [../symbols/JXG.GeometryElement.html#setDash](../symbols/JXG.GeometryElement.html#setDash)setDash, [../symbols/JXG.GeometryElement.html#setDisplayRendNode](../symbols/JXG.GeometryElement.html#setDisplayRendNode)setDisplayRendNode, [../symbols/JXG.GeometryElement.html#setLabel](../symbols/JXG.GeometryElement.html#setLabel)setLabel, [../symbols/JXG.GeometryElement.html#setLabelText](../symbols/JXG.GeometryElement.html#setLabelText)setLabelText, [../symbols/JXG.GeometryElement.html#setName](../symbols/JXG.GeometryElement.html#setName)setName, [../symbols/JXG.GeometryElement.html#setParents](../symbols/JXG.GeometryElement.html#setParents)setParents, [../symbols/JXG.GeometryElement.html#setPosition](../symbols/JXG.GeometryElement.html#setPosition)setPosition, [../symbols/JXG.GeometryElement.html#setPositionDirectly](../symbols/JXG.GeometryElement.html#setPositionDirectly)setPositionDirectly, [../symbols/JXG.GeometryElement.html#setProperty](../symbols/JXG.GeometryElement.html#setProperty)setProperty, [../symbols/JXG.GeometryElement.html#show](../symbols/JXG.GeometryElement.html#show)show, [../symbols/JXG.GeometryElement.html#showElement](../symbols/JXG.GeometryElement.html#showElement)showElement, [../symbols/JXG.GeometryElement.html#snapToPoints](../symbols/JXG.GeometryElement.html#snapToPoints)snapToPoints, [../symbols/JXG.GeometryElement.html#updateVisibility](../symbols/JXG.GeometryElement.html#updateVisibility)updateVisibility, [../symbols/JXG.GeometryElement.html#useLocale](../symbols/JXG.GeometryElement.html#useLocale)useLocale

Events borrowed from class [../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement: [../symbols/JXG.GeometryElement.html#event:attribute](../symbols/JXG.GeometryElement.html#event:attribute)attribute, [../symbols/JXG.GeometryElement.html#event:attribute:key](../symbols/JXG.GeometryElement.html#event:attribute:key)attribute:key, [../symbols/JXG.GeometryElement.html#event:down](../symbols/JXG.GeometryElement.html#event:down)down, [../symbols/JXG.GeometryElement.html#event:drag](../symbols/JXG.GeometryElement.html#event:drag)drag, [../symbols/JXG.GeometryElement.html#event:keydrag](../symbols/JXG.GeometryElement.html#event:keydrag)keydrag, [../symbols/JXG.GeometryElement.html#event:mousedown](../symbols/JXG.GeometryElement.html#event:mousedown)mousedown, [../symbols/JXG.GeometryElement.html#event:mousedrag](../symbols/JXG.GeometryElement.html#event:mousedrag)mousedrag, [../symbols/JXG.GeometryElement.html#event:mousemove](../symbols/JXG.GeometryElement.html#event:mousemove)mousemove, [../symbols/JXG.GeometryElement.html#event:mouseout](../symbols/JXG.GeometryElement.html#event:mouseout)mouseout, [../symbols/JXG.GeometryElement.html#event:mouseover](../symbols/JXG.GeometryElement.html#event:mouseover)mouseover, [../symbols/JXG.GeometryElement.html#event:mouseup](../symbols/JXG.GeometryElement.html#event:mouseup)mouseup, [../symbols/JXG.GeometryElement.html#event:move](../symbols/JXG.GeometryElement.html#event:move)move, [../symbols/JXG.GeometryElement.html#event:out](../symbols/JXG.GeometryElement.html#event:out)out, [../symbols/JXG.GeometryElement.html#event:over](../symbols/JXG.GeometryElement.html#event:over)over, [../symbols/JXG.GeometryElement.html#event:pendown](../symbols/JXG.GeometryElement.html#event:pendown)pendown, [../symbols/JXG.GeometryElement.html#event:pendrag](../symbols/JXG.GeometryElement.html#event:pendrag)pendrag, [../symbols/JXG.GeometryElement.html#event:penup](../symbols/JXG.GeometryElement.html#event:penup)penup, [../symbols/JXG.GeometryElement.html#event:touchdown](../symbols/JXG.GeometryElement.html#event:touchdown)touchdown, [../symbols/JXG.GeometryElement.html#event:touchdrag](../symbols/JXG.GeometryElement.html#event:touchdrag)touchdrag, [../symbols/JXG.GeometryElement.html#event:touchup](../symbols/JXG.GeometryElement.html#event:touchup)touchup, [../symbols/JXG.GeometryElement.html#event:up](../symbols/JXG.GeometryElement.html#event:up)up

Element Detail

**Grid**

A grid is a set of vertical and horizontal lines or other geometrical objects (faces)
to support the user with element placement or to improve determination of position.
This method takes up to two facultative parent elements. These are used to set distance between
grid elements in case of attribute majorStep or minorElements is set to 'auto'.
Then the major/minor grid element distance is set to the ticks distance of parent axes.
It is usually instantiated on the board's creation via the attribute grid set to true.

This element has no direct constructor. To create an instance of this element you have to call [../symbols/JXG.Board.html#create](../symbols/JXG.Board.html#create)JXG.Board#create
with type "grid".

Possible parent array combinations are:

{JXG.Axis} **a1**
{JXG.Axis} **a2**

Optional parent axis.

Throws:

{Error}  ****

If the element cannot be constructed with the given parent objects an exception is thrown.

Examples:

// standard grid
var g = board.create('grid', [], {});

```

```

// more fancy grid
var g = board.create('grid', [], {
major: {
face: 'plus',
size: 7,
strokeColor: 'green',
strokeOpacity: 1,
},
minor: {
size: 4
},
minorElements: 3,
});

```

```

// extreme fancy grid
var grid = board.create('grid', [], {
major: {
face: 'regularPolygon',
size: 8,
strokeColor: 'blue',
fillColor: 'orange',
strokeOpacity: 1,
},
minor: {
face: 'diamond',
size: 4,
strokeColor: 'green',
fillColor: 'grey',
},
minorElements: 1,
includeBoundaries: false,
});

```

```

// grid with parent axes
var axis1 = board.create('axis', [[-1, -2.5], [1, -2.5]], {
ticks: {
strokeColor: 'green',
strokeWidth: 2,
minorticks: 2,
majorHeight: 10,
drawZero: true
}
});
var axis2 = board.create('axis', [[3, 0], [3, 2]], {
ticks: {
strokeColor: 'red',
strokeWidth: 2,
minorticks: 3,
majorHeight: 10,
drawZero: true
}
});
var grid = board.create('grid', [axis1, axis2], {
major: {
face: 'line'
},
minor: {
face: 'point',
size: 3
},
minorElements: 'auto',
includeBoundaries: false,
});

```

```

Attribute Detail

**drawZero**

This attribute determines whether the grid elements located at x=0, y=0
and (for major grid only) at (0, 0) are displayed.
The main reason to set this attribute to "false", might be in combination with axes.

- If false, then all these elements are hidden.

- If true, all these elements are shown.

- If an object of the following form is given, the three cases can be distinguished individually:

{x: true|false, y: true|false, origin: true|false}

***This attribute can be set individually for major and minor grid as a sub-entry of [../symbols/Grid.html#major](../symbols/Grid.html#major)Grid#major or [../symbols/Grid.html#minor](../symbols/Grid.html#minor)Grid#minor***,
e.g. major: {drawZero: ...}
For default values have a look there.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

**face**

Appearance of grid elements.
There are different styles which differ in appearance.
Possible values are (comparing to [../symbols/Point.html#face](../symbols/Point.html#face)Point#face):

Input  Output  Fillable by fillColor,...

point, .  .  no

line  &minus;  no

cross, x  x  no

circle, o  o  yes

square, []  []  yes

plus, +  +  no

minus, -  -  no

divide, |  |  no

diamond, <>  <>  yes

diamond2, <<>>  <> (bigger)  yes

triangleup, ^, a, A  ^  no

triangledown, v  v  no

triangleleft, <   <  no

triangleright, >  >  no

regularPolygon, regpol  ⬡  yes

***This attribute can be set individually for major and minor grid as a sub-entry of [../symbols/Grid.html#major](../symbols/Grid.html#major)Grid#major or [../symbols/Grid.html#minor](../symbols/Grid.html#minor)Grid#minor***,
e.g. major: {face: ...}
For default values have a look there.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

**forceSquare**

To print a quadratic grid with same distance of major grid elements in x- and y-direction.
'min' or true will set both distances of major grid elements in x- and y-direction to the primarily lesser value,
'max' to the primarily greater value.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

Default Value:

false

**gridX**

Deprecated. Use [../symbols/Grid.html#majorStep](../symbols/Grid.html#majorStep)Grid#majorStep instead.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

Default Value:

null

**gridY**

Deprecated. Use [../symbols/Grid.html#majorStep](../symbols/Grid.html#majorStep)Grid#majorStep instead.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

Default Value:

null

**includeBoundaries**

To decide whether major or minor grid elements on boundaries of the boundingBox shall be shown, half-ones as well.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

Default Value:

false

**major**

This object contains the attributes for major grid elements.
You can override the following grid attributes individually here:

- [../symbols/Grid.html#size](../symbols/Grid.html#size)Grid#size

- [../symbols/Grid.html#face](../symbols/Grid.html#face)Grid#face

- [../symbols/Grid.html#margin](../symbols/Grid.html#margin)Grid#margin

- [../symbols/Grid.html#drawZero](../symbols/Grid.html#drawZero)Grid#drawZero

- [../symbols/Grid.html#polygonVertices](../symbols/Grid.html#polygonVertices)Grid#polygonVertices

Default values are:

{
size: 5,
face: 'line',
margin: 0,
drawZero: true,
polygonVertices: 6
}
```

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

**majorStep**

Distance of major grid elements. There are three possibilities:

- If it is set to 'auto' the distance of the major grid equals the distance of majorTicks of the corresponding axis.

- Numbers or strings which are numbers (e.g. '10') are interpreted as distance in usrCoords.

- Strings with the unit 'px' are interpreted as distance in screen pixels.

- Strings with the unit '%' or 'fr' are interpreted as a ratio to the width/height of the board. (e.g. 50% = 0.5fr)

Instead of one value you can provide two values as an array [x, y] here.
These are used as distance in x- and y-direction.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/JXG.Ticks.html#getDistanceMajorTicks](../symbols/JXG.Ticks.html#getDistanceMajorTicks)JXG.Ticks#getDistanceMajorTicks

Default Value:

'auto'

**margin**

This number (pixel value) controls where grid elements end at the canvas edge. If zero, the line
ends exactly at the end, if negative there is a margin to the inside, if positive the line
ends outside of the canvas (which is invisible).

***This attribute can be set individually for major and minor grid as a sub-entry of [../symbols/Grid.html#major](../symbols/Grid.html#major)Grid#major or [../symbols/Grid.html#minor](../symbols/Grid.html#minor)Grid#minor***,
e.g. major: {margin: ...}
For default values have a look there.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

**minor**

This object contains the attributes for minor grid elements.
You can override the following grid attributes individually here:

- [../symbols/Grid.html#size](../symbols/Grid.html#size)Grid#size

- [../symbols/Grid.html#face](../symbols/Grid.html#face)Grid#face

- [../symbols/Grid.html#margin](../symbols/Grid.html#margin)Grid#margin

- [../symbols/Grid.html#drawZero](../symbols/Grid.html#drawZero)Grid#drawZero

- [../symbols/Grid.html#polygonVertices](../symbols/Grid.html#polygonVertices)Grid#polygonVertices

Default values are:

{
size: 3,
face: 'point',
margin: 0,
drawZero: true,
polygonVertices: 6
}
```

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

**minorElements**

Number of elements in minor grid between elements of the major grid. There are three possibilities:

- If set to 'auto', the number minor elements is equal to the number of minorTicks of the corresponding axis.

- Numbers or strings which are numbers (e.g. '10') are interpreted as quantity.

Instead of one value you can provide two values as an array [x, y] here.
These are used as number in x- and y-direction.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

Default Value:

0

**polygonVertices**

Number of vertices for face 'polygon'.

***This attribute can be set individually for major and minor grid as a sub-entry of [../symbols/Grid.html#major](../symbols/Grid.html#major)Grid#major or [../symbols/Grid.html#minor](../symbols/Grid.html#minor)Grid#minor***,
e.g. major: {polygonVertices: ...}
For default values have a look there.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

**size**

Size of grid elements. There are the following possibilities:

- Numbers or strings which are numbers (e.g. '10') are interpreted as size in pixels.

- Strings with additional '%' (e.g. '95%') are interpreted as the ratio of used space for one element.

Unused for 'line' which will use the value of strokeWidth.
Instead of one value you can provide two values as an array [x, y] here.
These are used as size in x- and y-direction.

***This attribute can be set individually for major and minor grid as a sub-entry of [../symbols/Grid.html#major](../symbols/Grid.html#major)Grid#major or [../symbols/Grid.html#minor](../symbols/Grid.html#minor)Grid#minor***,
e.g. major: {size: ...}
For default values have a look there.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

<private>

**themes**

Array of theme attributes.
The index of the entry is the number of the theme.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

// Theme 1
// quadratic grid appearance with distance of major grid elements set to the primarily greater one

JXG.JSXGraph.initBoard('jxgbox', {
boundingbox: [-4, 4, 4, -4], axis: true,
defaultAxes: {
x: { ticks: {majorHeight: 10} },
y: { ticks: {majorHeight: 10} }
},
grid: { theme: 1 },
});

```

```

// Theme 2
// lines and points in between

JXG.JSXGraph.initBoard('jxgbox', {
boundingbox: [-4, 4, 4, -4], axis: false,
grid: { theme: 2 },
});

```

```

// Theme 3
// lines and thinner lines in between

JXG.JSXGraph.initBoard('jxgbox', {
boundingbox: [-4, 4, 4, -4], axis: false,
grid: { theme: 3 },
});

```

```

// Theme 4
// lines with grid of '+'s plotted in between

JXG.JSXGraph.initBoard('jxgbox', {
boundingbox: [-4, 4, 4, -4], axis: false,
grid: { theme: 4 },
});

```

```

// Theme 5
// grid of '+'s and points in between

JXG.JSXGraph.initBoard('jxgbox', {
boundingbox: [-4, 4, 4, -4], axis: false,
grid: { theme: 5 },
});

```

```

// Theme 6
// grid of circles with points in between

JXG.JSXGraph.initBoard('jxgbox', {
boundingbox: [-4, 4, 4, -4], axis: false,
grid: { theme: 6 },
});

```

```

Attributes borrowed from other Elements

Attributes borrowed from class [../symbols/JXG.Curve.html](../symbols/JXG.Curve.html)JXG.Curve: [../symbols/JXG.Curve.html#lineCap](../symbols/JXG.Curve.html#lineCap)lineCap
Attributes borrowed from class [../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement: [../symbols/JXG.GeometryElement.html#aria](../symbols/JXG.GeometryElement.html#aria)aria, [../symbols/JXG.GeometryElement.html#cssClass](../symbols/JXG.GeometryElement.html#cssClass)cssClass, [../symbols/JXG.GeometryElement.html#dash](../symbols/JXG.GeometryElement.html#dash)dash, [../symbols/JXG.GeometryElement.html#dashScale](../symbols/JXG.GeometryElement.html#dashScale)dashScale, [../symbols/JXG.GeometryElement.html#draft](../symbols/JXG.GeometryElement.html#draft)draft, [../symbols/JXG.GeometryElement.html#dragToTopOfLayer](../symbols/JXG.GeometryElement.html#dragToTopOfLayer)dragToTopOfLayer, [../symbols/JXG.GeometryElement.html#element3D](../symbols/JXG.GeometryElement.html#element3D)element3D, [../symbols/JXG.GeometryElement.html#fillColor](../symbols/JXG.GeometryElement.html#fillColor)fillColor, [../symbols/JXG.GeometryElement.html#fillOpacity](../symbols/JXG.GeometryElement.html#fillOpacity)fillOpacity, [../symbols/JXG.GeometryElement.html#fixed](../symbols/JXG.GeometryElement.html#fixed)fixed, [../symbols/JXG.GeometryElement.html#frozen](../symbols/JXG.GeometryElement.html#frozen)frozen, [../symbols/JXG.GeometryElement.html#gradient](../symbols/JXG.GeometryElement.html#gradient)gradient, [../symbols/JXG.GeometryElement.html#gradientAngle](../symbols/JXG.GeometryElement.html#gradientAngle)gradientAngle, [../symbols/JXG.GeometryElement.html#gradientCX](../symbols/JXG.GeometryElement.html#gradientCX)gradientCX, [../symbols/JXG.GeometryElement.html#gradientCY](../symbols/JXG.GeometryElement.html#gradientCY)gradientCY, [../symbols/JXG.GeometryElement.html#gradientEndOffset](../symbols/JXG.GeometryElement.html#gradientEndOffset)gradientEndOffset, [../symbols/JXG.GeometryElement.html#gradientFR](../symbols/JXG.GeometryElement.html#gradientFR)gradientFR, [../symbols/JXG.GeometryElement.html#gradientFX](../symbols/JXG.GeometryElement.html#gradientFX)gradientFX, [../symbols/JXG.GeometryElement.html#gradientFY](../symbols/JXG.GeometryElement.html#gradientFY)gradientFY, [../symbols/JXG.GeometryElement.html#gradientR](../symbols/JXG.GeometryElement.html#gradientR)gradientR, [../symbols/JXG.GeometryElement.html#gradientSecondColor](../symbols/JXG.GeometryElement.html#gradientSecondColor)gradientSecondColor, [../symbols/JXG.GeometryElement.html#gradientSecondOpacity](../symbols/JXG.GeometryElement.html#gradientSecondOpacity)gradientSecondOpacity, [../symbols/JXG.GeometryElement.html#gradientStartOffset](../symbols/JXG.GeometryElement.html#gradientStartOffset)gradientStartOffset, [../symbols/JXG.GeometryElement.html#highlight](../symbols/JXG.GeometryElement.html#highlight)highlight, [../symbols/JXG.GeometryElement.html#highlightCssClass](../symbols/JXG.GeometryElement.html#highlightCssClass)highlightCssClass, [../symbols/JXG.GeometryElement.html#highlightFillColor](../symbols/JXG.GeometryElement.html#highlightFillColor)highlightFillColor, [../symbols/JXG.GeometryElement.html#highlightFillOpacity](../symbols/JXG.GeometryElement.html#highlightFillOpacity)highlightFillOpacity, [../symbols/JXG.GeometryElement.html#highlightStrokeColor](../symbols/JXG.GeometryElement.html#highlightStrokeColor)highlightStrokeColor, [../symbols/JXG.GeometryElement.html#highlightStrokeOpacity](../symbols/JXG.GeometryElement.html#highlightStrokeOpacity)highlightStrokeOpacity, [../symbols/JXG.GeometryElement.html#highlightStrokeWidth](../symbols/JXG.GeometryElement.html#highlightStrokeWidth)highlightStrokeWidth, [../symbols/JXG.GeometryElement.html#ignoreForLabelAutoposition](../symbols/JXG.GeometryElement.html#ignoreForLabelAutoposition)ignoreForLabelAutoposition, [../symbols/JXG.GeometryElement.html#isLabel](../symbols/JXG.GeometryElement.html#isLabel)isLabel, [../symbols/JXG.GeometryElement.html#layer](../symbols/JXG.GeometryElement.html#layer)layer, [../symbols/JXG.GeometryElement.html#needsRegularUpdate](../symbols/JXG.GeometryElement.html#needsRegularUpdate)needsRegularUpdate, [../symbols/JXG.GeometryElement.html#nonnegativeOnly](../symbols/JXG.GeometryElement.html#nonnegativeOnly)nonnegativeOnly, [../symbols/JXG.GeometryElement.html#precision](../symbols/JXG.GeometryElement.html#precision)precision, [../symbols/JXG.GeometryElement.html#priv](../symbols/JXG.GeometryElement.html#priv)priv, [../symbols/JXG.GeometryElement.html#rotatable](../symbols/JXG.GeometryElement.html#rotatable)rotatable, [../symbols/JXG.GeometryElement.html#scalable](../symbols/JXG.GeometryElement.html#scalable)scalable, [../symbols/JXG.GeometryElement.html#shadow](../symbols/JXG.GeometryElement.html#shadow)shadow, [../symbols/JXG.GeometryElement.html#snapToGrid](../symbols/JXG.GeometryElement.html#snapToGrid)snapToGrid, [../symbols/JXG.GeometryElement.html#strokeColor](../symbols/JXG.GeometryElement.html#strokeColor)strokeColor, [../symbols/JXG.GeometryElement.html#strokeOpacity](../symbols/JXG.GeometryElement.html#strokeOpacity)strokeOpacity, [../symbols/JXG.GeometryElement.html#strokeWidth](../symbols/JXG.GeometryElement.html#strokeWidth)strokeWidth, [../symbols/JXG.GeometryElement.html#tabindex](../symbols/JXG.GeometryElement.html#tabindex)tabindex, [../symbols/JXG.GeometryElement.html#trace](../symbols/JXG.GeometryElement.html#trace)trace, [../symbols/JXG.GeometryElement.html#traceAttributes](../symbols/JXG.GeometryElement.html#traceAttributes)traceAttributes, [../symbols/JXG.GeometryElement.html#transitionDuration](../symbols/JXG.GeometryElement.html#transitionDuration)transitionDuration, [../symbols/JXG.GeometryElement.html#transitionProperties](../symbols/JXG.GeometryElement.html#transitionProperties)transitionProperties, [../symbols/JXG.GeometryElement.html#visible](../symbols/JXG.GeometryElement.html#visible)visible, [../symbols/JXG.GeometryElement.html#withLabel](../symbols/JXG.GeometryElement.html#withLabel)withLabel

Fields borrowed from other Elements

Fields borrowed from class [../symbols/JXG.Curve.html](../symbols/JXG.Curve.html)JXG.Curve: [../symbols/JXG.Curve.html#dataX](../symbols/JXG.Curve.html#dataX)dataX, [../symbols/JXG.Curve.html#dataY](../symbols/JXG.Curve.html#dataY)dataY, [../symbols/JXG.Curve.html#numberPoints](../symbols/JXG.Curve.html#numberPoints)numberPoints, [../symbols/JXG.Curve.html#qdt](../symbols/JXG.Curve.html#qdt)qdt, [../symbols/JXG.Curve.html#ticks](../symbols/JXG.Curve.html#ticks)ticks
Fields borrowed from class [../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement: [../symbols/JXG.GeometryElement.html#_org_type](../symbols/JXG.GeometryElement.html#_org_type)_org_type, [../symbols/JXG.GeometryElement.html#_pos](../symbols/JXG.GeometryElement.html#_pos)_pos, [../symbols/JXG.GeometryElement.html#ancestors](../symbols/JXG.GeometryElement.html#ancestors)ancestors, [../symbols/JXG.GeometryElement.html#baseElement](../symbols/JXG.GeometryElement.html#baseElement)baseElement, [../symbols/JXG.GeometryElement.html#board](../symbols/JXG.GeometryElement.html#board)board, [../symbols/JXG.GeometryElement.html#childElements](../symbols/JXG.GeometryElement.html#childElements)childElements, [../symbols/JXG.GeometryElement.html#descendants](../symbols/JXG.GeometryElement.html#descendants)descendants, [../symbols/JXG.GeometryElement.html#dump](../symbols/JXG.GeometryElement.html#dump)dump, [../symbols/JXG.GeometryElement.html#elementClass](../symbols/JXG.GeometryElement.html#elementClass)elementClass, [../symbols/JXG.GeometryElement.html#elType](../symbols/JXG.GeometryElement.html#elType)elType, [../symbols/JXG.GeometryElement.html#hasLabel](../symbols/JXG.GeometryElement.html#hasLabel)hasLabel, [../symbols/JXG.GeometryElement.html#highlighted](../symbols/JXG.GeometryElement.html#highlighted)highlighted, [../symbols/JXG.GeometryElement.html#id](../symbols/JXG.GeometryElement.html#id)id, [../symbols/JXG.GeometryElement.html#inherits](../symbols/JXG.GeometryElement.html#inherits)inherits, [../symbols/JXG.GeometryElement.html#isDraggable](../symbols/JXG.GeometryElement.html#isDraggable)isDraggable, [../symbols/JXG.GeometryElement.html#isReal](../symbols/JXG.GeometryElement.html#isReal)isReal, [../symbols/JXG.GeometryElement.html#lastDragTime](../symbols/JXG.GeometryElement.html#lastDragTime)lastDragTime, [../symbols/JXG.GeometryElement.html#methodMap](../symbols/JXG.GeometryElement.html#methodMap)methodMap, [../symbols/JXG.GeometryElement.html#mouseover](../symbols/JXG.GeometryElement.html#mouseover)mouseover, [../symbols/JXG.GeometryElement.html#name](../symbols/JXG.GeometryElement.html#name)name, [../symbols/JXG.GeometryElement.html#needsUpdate](../symbols/JXG.GeometryElement.html#needsUpdate)needsUpdate, [../symbols/JXG.GeometryElement.html#notExistingParents](../symbols/JXG.GeometryElement.html#notExistingParents)notExistingParents, [../symbols/JXG.GeometryElement.html#numTraces](../symbols/JXG.GeometryElement.html#numTraces)numTraces, [../symbols/JXG.GeometryElement.html#parents](../symbols/JXG.GeometryElement.html#parents)parents, [../symbols/JXG.GeometryElement.html#quadraticform](../symbols/JXG.GeometryElement.html#quadraticform)quadraticform, [../symbols/JXG.GeometryElement.html#rendNode](../symbols/JXG.GeometryElement.html#rendNode)rendNode, [../symbols/JXG.GeometryElement.html#stdform](../symbols/JXG.GeometryElement.html#stdform)stdform, [../symbols/JXG.GeometryElement.html#subs](../symbols/JXG.GeometryElement.html#subs)subs, [../symbols/JXG.GeometryElement.html#symbolic](../symbols/JXG.GeometryElement.html#symbolic)symbolic, [../symbols/JXG.GeometryElement.html#traces](../symbols/JXG.GeometryElement.html#traces)traces, [../symbols/JXG.GeometryElement.html#transformations](../symbols/JXG.GeometryElement.html#transformations)transformations, [../symbols/JXG.GeometryElement.html#type](../symbols/JXG.GeometryElement.html#type)type, [../symbols/JXG.GeometryElement.html#visProp](../symbols/JXG.GeometryElement.html#visProp)visProp, [../symbols/JXG.GeometryElement.html#visPropCalc](../symbols/JXG.GeometryElement.html#visPropCalc)visPropCalc

Methods borrowed from other Elements

Methods borrowed from class [../symbols/JXG.Curve.html](../symbols/JXG.Curve.html)JXG.Curve: [../symbols/JXG.Curve.html#addTransform](../symbols/JXG.Curve.html#addTransform)addTransform, [../symbols/JXG.Curve.html#allocatePoints](../symbols/JXG.Curve.html#allocatePoints)allocatePoints, [../symbols/JXG.Curve.html#Ft](../symbols/JXG.Curve.html#Ft)Ft, [../symbols/JXG.Curve.html#generateTerm](../symbols/JXG.Curve.html#generateTerm)generateTerm, [../symbols/JXG.Curve.html#getLabelPosition](../symbols/JXG.Curve.html#getLabelPosition)getLabelPosition, [../symbols/JXG.Curve.html#getTransformationSource](../symbols/JXG.Curve.html#getTransformationSource)getTransformationSource, [../symbols/JXG.Curve.html#hasPoint](../symbols/JXG.Curve.html#hasPoint)hasPoint, [../symbols/JXG.Curve.html#interpolationFunctionFromArray](../symbols/JXG.Curve.html#interpolationFunctionFromArray)interpolationFunctionFromArray, [../symbols/JXG.Curve.html#maxX](../symbols/JXG.Curve.html#maxX)maxX, [../symbols/JXG.Curve.html#minX](../symbols/JXG.Curve.html#minX)minX, [../symbols/JXG.Curve.html#moveTo](../symbols/JXG.Curve.html#moveTo)moveTo, [../symbols/JXG.Curve.html#notifyParents](../symbols/JXG.Curve.html#notifyParents)notifyParents, [../symbols/JXG.Curve.html#update](../symbols/JXG.Curve.html#update)update, [../symbols/JXG.Curve.html#updateCurve](../symbols/JXG.Curve.html#updateCurve)updateCurve, [../symbols/JXG.Curve.html#updateDataArray](../symbols/JXG.Curve.html#updateDataArray)updateDataArray, [../symbols/JXG.Curve.html#updateRenderer](../symbols/JXG.Curve.html#updateRenderer)updateRenderer, [../symbols/JXG.Curve.html#updateTransform](../symbols/JXG.Curve.html#updateTransform)updateTransform, [../symbols/JXG.Curve.html#X](../symbols/JXG.Curve.html#X)X, [../symbols/JXG.Curve.html#Y](../symbols/JXG.Curve.html#Y)Y, [../symbols/JXG.Curve.html#Z](../symbols/JXG.Curve.html#Z)Z
Methods borrowed from class [../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement: [../symbols/JXG.GeometryElement.html#_set](../symbols/JXG.GeometryElement.html#_set)_set, [../symbols/JXG.GeometryElement.html#addChild](../symbols/JXG.GeometryElement.html#addChild)addChild, [../symbols/JXG.GeometryElement.html#addDescendants](../symbols/JXG.GeometryElement.html#addDescendants)addDescendants, [../symbols/JXG.GeometryElement.html#addParents](../symbols/JXG.GeometryElement.html#addParents)addParents, [../symbols/JXG.GeometryElement.html#addParentsFromJCFunctions](../symbols/JXG.GeometryElement.html#addParentsFromJCFunctions)addParentsFromJCFunctions, [../symbols/JXG.GeometryElement.html#addRotation](../symbols/JXG.GeometryElement.html#addRotation)addRotation, [../symbols/JXG.GeometryElement.html#addTicks](../symbols/JXG.GeometryElement.html#addTicks)addTicks, [../symbols/JXG.GeometryElement.html#animate](../symbols/JXG.GeometryElement.html#animate)animate, [../symbols/JXG.GeometryElement.html#bounds](../symbols/JXG.GeometryElement.html#bounds)bounds, [../symbols/JXG.GeometryElement.html#clearTrace](../symbols/JXG.GeometryElement.html#clearTrace)clearTrace, [../symbols/JXG.GeometryElement.html#cloneToBackground](../symbols/JXG.GeometryElement.html#cloneToBackground)cloneToBackground, [../symbols/JXG.GeometryElement.html#countChildren](../symbols/JXG.GeometryElement.html#countChildren)countChildren, [../symbols/JXG.GeometryElement.html#createGradient](../symbols/JXG.GeometryElement.html#createGradient)createGradient, [../symbols/JXG.GeometryElement.html#createLabel](../symbols/JXG.GeometryElement.html#createLabel)createLabel, [../symbols/JXG.GeometryElement.html#draggable](../symbols/JXG.GeometryElement.html#draggable)draggable, [../symbols/JXG.GeometryElement.html#eval](../symbols/JXG.GeometryElement.html#eval)eval, [../symbols/JXG.GeometryElement.html#evalVisProp](../symbols/JXG.GeometryElement.html#evalVisProp)evalVisProp, [../symbols/JXG.GeometryElement.html#formatNumberLocale](../symbols/JXG.GeometryElement.html#formatNumberLocale)formatNumberLocale, [../symbols/JXG.GeometryElement.html#fullUpdate](../symbols/JXG.GeometryElement.html#fullUpdate)fullUpdate, [../symbols/JXG.GeometryElement.html#generatePolynomial](../symbols/JXG.GeometryElement.html#generatePolynomial)generatePolynomial, [../symbols/JXG.GeometryElement.html#getAttribute](../symbols/JXG.GeometryElement.html#getAttribute)getAttribute, [../symbols/JXG.GeometryElement.html#getAttributes](../symbols/JXG.GeometryElement.html#getAttributes)getAttributes, [../symbols/JXG.GeometryElement.html#getLabelAnchor](../symbols/JXG.GeometryElement.html#getLabelAnchor)getLabelAnchor, [../symbols/JXG.GeometryElement.html#getName](../symbols/JXG.GeometryElement.html#getName)getName, [../symbols/JXG.GeometryElement.html#getParents](../symbols/JXG.GeometryElement.html#getParents)getParents, [../symbols/JXG.GeometryElement.html#getProperty](../symbols/JXG.GeometryElement.html#getProperty)getProperty, [../symbols/JXG.GeometryElement.html#getSnapSizes](../symbols/JXG.GeometryElement.html#getSnapSizes)getSnapSizes, [../symbols/JXG.GeometryElement.html#getTextAnchor](../symbols/JXG.GeometryElement.html#getTextAnchor)getTextAnchor, [../symbols/JXG.GeometryElement.html#getType](../symbols/JXG.GeometryElement.html#getType)getType, [../symbols/JXG.GeometryElement.html#handleSnapToGrid](../symbols/JXG.GeometryElement.html#handleSnapToGrid)handleSnapToGrid, [../symbols/JXG.GeometryElement.html#hide](../symbols/JXG.GeometryElement.html#hide)hide, [../symbols/JXG.GeometryElement.html#hideElement](../symbols/JXG.GeometryElement.html#hideElement)hideElement, [../symbols/JXG.GeometryElement.html#noHighlight](../symbols/JXG.GeometryElement.html#noHighlight)noHighlight, [../symbols/JXG.GeometryElement.html#normalize](../symbols/JXG.GeometryElement.html#normalize)normalize, [../symbols/JXG.GeometryElement.html#prepareUpdate](../symbols/JXG.GeometryElement.html#prepareUpdate)prepareUpdate, [../symbols/JXG.GeometryElement.html#remove](../symbols/JXG.GeometryElement.html#remove)remove, [../symbols/JXG.GeometryElement.html#removeAllTicks](../symbols/JXG.GeometryElement.html#removeAllTicks)removeAllTicks, [../symbols/JXG.GeometryElement.html#removeChild](../symbols/JXG.GeometryElement.html#removeChild)removeChild, [../symbols/JXG.GeometryElement.html#removeDescendants](../symbols/JXG.GeometryElement.html#removeDescendants)removeDescendants, [../symbols/JXG.GeometryElement.html#removeTicks](../symbols/JXG.GeometryElement.html#removeTicks)removeTicks, [../symbols/JXG.GeometryElement.html#resolveShortcuts](../symbols/JXG.GeometryElement.html#resolveShortcuts)resolveShortcuts, [../symbols/JXG.GeometryElement.html#setArrow](../symbols/JXG.GeometryElement.html#setArrow)setArrow, [../symbols/JXG.GeometryElement.html#setAttribute](../symbols/JXG.GeometryElement.html#setAttribute)setAttribute, [../symbols/JXG.GeometryElement.html#setDash](../symbols/JXG.GeometryElement.html#setDash)setDash, [../symbols/JXG.GeometryElement.html#setDisplayRendNode](../symbols/JXG.GeometryElement.html#setDisplayRendNode)setDisplayRendNode, [../symbols/JXG.GeometryElement.html#setLabel](../symbols/JXG.GeometryElement.html#setLabel)setLabel, [../symbols/JXG.GeometryElement.html#setLabelText](../symbols/JXG.GeometryElement.html#setLabelText)setLabelText, [../symbols/JXG.GeometryElement.html#setName](../symbols/JXG.GeometryElement.html#setName)setName, [../symbols/JXG.GeometryElement.html#setParents](../symbols/JXG.GeometryElement.html#setParents)setParents, [../symbols/JXG.GeometryElement.html#setPosition](../symbols/JXG.GeometryElement.html#setPosition)setPosition, [../symbols/JXG.GeometryElement.html#setPositionDirectly](../symbols/JXG.GeometryElement.html#setPositionDirectly)setPositionDirectly, [../symbols/JXG.GeometryElement.html#setProperty](../symbols/JXG.GeometryElement.html#setProperty)setProperty, [../symbols/JXG.GeometryElement.html#show](../symbols/JXG.GeometryElement.html#show)show, [../symbols/JXG.GeometryElement.html#showElement](../symbols/JXG.GeometryElement.html#showElement)showElement, [../symbols/JXG.GeometryElement.html#snapToPoints](../symbols/JXG.GeometryElement.html#snapToPoints)snapToPoints, [../symbols/JXG.GeometryElement.html#updateVisibility](../symbols/JXG.GeometryElement.html#updateVisibility)updateVisibility, [../symbols/JXG.GeometryElement.html#useLocale](../symbols/JXG.GeometryElement.html#useLocale)useLocale

Events borrowed from other Elements

Events borrowed from class [../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement: [../symbols/JXG.GeometryElement.html#event:attribute](../symbols/JXG.GeometryElement.html#event:attribute)attribute, [../symbols/JXG.GeometryElement.html#event:attribute:key](../symbols/JXG.GeometryElement.html#event:attribute:key)attribute:key, [../symbols/JXG.GeometryElement.html#event:down](../symbols/JXG.GeometryElement.html#event:down)down, [../symbols/JXG.GeometryElement.html#event:drag](../symbols/JXG.GeometryElement.html#event:drag)drag, [../symbols/JXG.GeometryElement.html#event:keydrag](../symbols/JXG.GeometryElement.html#event:keydrag)keydrag, [../symbols/JXG.GeometryElement.html#event:mousedown](../symbols/JXG.GeometryElement.html#event:mousedown)mousedown, [../symbols/JXG.GeometryElement.html#event:mousedrag](../symbols/JXG.GeometryElement.html#event:mousedrag)mousedrag, [../symbols/JXG.GeometryElement.html#event:mousemove](../symbols/JXG.GeometryElement.html#event:mousemove)mousemove, [../symbols/JXG.GeometryElement.html#event:mouseout](../symbols/JXG.GeometryElement.html#event:mouseout)mouseout, [../symbols/JXG.GeometryElement.html#event:mouseover](../symbols/JXG.GeometryElement.html#event:mouseover)mouseover, [../symbols/JXG.GeometryElement.html#event:mouseup](../symbols/JXG.GeometryElement.html#event:mouseup)mouseup, [../symbols/JXG.GeometryElement.html#event:move](../symbols/JXG.GeometryElement.html#event:move)move, [../symbols/JXG.GeometryElement.html#event:out](../symbols/JXG.GeometryElement.html#event:out)out, [../symbols/JXG.GeometryElement.html#event:over](../symbols/JXG.GeometryElement.html#event:over)over, [../symbols/JXG.GeometryElement.html#event:pendown](../symbols/JXG.GeometryElement.html#event:pendown)pendown, [../symbols/JXG.GeometryElement.html#event:pendrag](../symbols/JXG.GeometryElement.html#event:pendrag)pendrag, [../symbols/JXG.GeometryElement.html#event:penup](../symbols/JXG.GeometryElement.html#event:penup)penup, [../symbols/JXG.GeometryElement.html#event:touchdown](../symbols/JXG.GeometryElement.html#event:touchdown)touchdown, [../symbols/JXG.GeometryElement.html#event:touchdrag](../symbols/JXG.GeometryElement.html#event:touchdrag)touchdrag, [../symbols/JXG.GeometryElement.html#event:touchup](../symbols/JXG.GeometryElement.html#event:touchup)touchup, [../symbols/JXG.GeometryElement.html#event:up](../symbols/JXG.GeometryElement.html#event:up)up

Documentation generated by [https://www.npmjs.com/package/jsdoc-toolkit](https://www.npmjs.com/package/jsdoc-toolkit)JsDoc Toolkit 2.4.0 on Wed Nov 19 2025 13:52:17 GMT+0100 (Mitteleuropäische Normalzeit)