#

Element Line3D

**[../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement**
↳ **[../symbols/JXG.GeometryElement3D.html](../symbols/JXG.GeometryElement3D.html)JXG.GeometryElement3D**
↳ **Line3D**

A line in 3D is given by two points, or one point and a direction vector.

*Defined in: * [../symbols/src/src_3d_linspace3d.js.html](../symbols/src/src_3d_linspace3d.js.html)linspace3d.js.

Extends
[../symbols/JXG.GeometryElement3D.html](../symbols/JXG.GeometryElement3D.html)JXG.GeometryElement3D.

Element Summary

Constructor Attributes
Constructor Name and Description

**[../symbols/Line3D.html#constructor](../symbols/Line3D.html#constructor)Line3D**

A line in 3D is given by two points, or one point and a direction vector.

Attributes Summary

Field Attributes
Field Name and Description

**[../symbols/Line3D.html#point](../symbols/Line3D.html#point)point**

Attributes of the defining point in case the line is defined by [point, vector, [range]]

**[../symbols/Line3D.html#point1](../symbols/Line3D.html#point1)point1**

Attributes of the first point in case the line is defined by [point, point].

**[../symbols/Line3D.html#point2](../symbols/Line3D.html#point2)point2**

Attributes of the second point in case the line is defined by [point, point].

**[../symbols/Line3D.html#straightFirst](../symbols/Line3D.html#straightFirst)straightFirst**

If the 3D line is defined by two points and if this attribute is true,
the 3D line stretches infinitely in direction of its first point.

**[../symbols/Line3D.html#straightLast](../symbols/Line3D.html#straightLast)straightLast**

If the 3D line is defined by two points and if this attribute is true,
the 3D line stretches infinitely in direction of its second point.

Field Summary

Field Attributes
Field Name and Description

**[../symbols/Line3D.html#direction](../symbols/Line3D.html#direction)direction**

Direction which - together with a point - defines the line.

**[../symbols/Line3D.html#endpoints](../symbols/Line3D.html#endpoints)endpoints**

Array of length 2 containing the endings of the Line3D element.

<private>

**[../symbols/Line3D.html#getPointCoords](../symbols/Line3D.html#getPointCoords)getPointCoords**

Determine one end point of a 3D line from point, direction and range).

<static>

Line3D.**[../symbols/Line3D.html#.point](../symbols/Line3D.html#.point)point**

3D point which - together with a direction - defines the line.

**[../symbols/Line3D.html#range](../symbols/Line3D.html#range)range**

Range [r1, r2] of the line.

**[../symbols/Line3D.html#vec](../symbols/Line3D.html#vec)vec**

Spanning vector of the 3D line.

Method Summary

Method Attributes
Method Name and Description

<private>

**[../symbols/Line3D.html#setPosition2D](../symbols/Line3D.html#setPosition2D)setPosition2D**(t)

Set the 2D position of the defining points.

<private>

**[../symbols/Line3D.html#updateCoords](../symbols/Line3D.html#updateCoords)updateCoords**()

Update the array [../symbols/Line3D.html#vec](../symbols/Line3D.html#vec)Line3D#vec containing the homogeneous coords of the spanning vector.

**[../symbols/Line3D.html#updateZIndex](../symbols/Line3D.html#updateZIndex)updateZIndex**()

Update the z-index of the line, i.e.

Methods borrowed from class [../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement: [../symbols/JXG.GeometryElement.html#_set](../symbols/JXG.GeometryElement.html#_set)_set, [../symbols/JXG.GeometryElement.html#addChild](../symbols/JXG.GeometryElement.html#addChild)addChild, [../symbols/JXG.GeometryElement.html#addDescendants](../symbols/JXG.GeometryElement.html#addDescendants)addDescendants, [../symbols/JXG.GeometryElement.html#addParents](../symbols/JXG.GeometryElement.html#addParents)addParents, [../symbols/JXG.GeometryElement.html#addParentsFromJCFunctions](../symbols/JXG.GeometryElement.html#addParentsFromJCFunctions)addParentsFromJCFunctions, [../symbols/JXG.GeometryElement.html#addRotation](../symbols/JXG.GeometryElement.html#addRotation)addRotation, [../symbols/JXG.GeometryElement.html#addTicks](../symbols/JXG.GeometryElement.html#addTicks)addTicks, [../symbols/JXG.GeometryElement.html#addTransform](../symbols/JXG.GeometryElement.html#addTransform)addTransform, [../symbols/JXG.GeometryElement.html#animate](../symbols/JXG.GeometryElement.html#animate)animate, [../symbols/JXG.GeometryElement.html#bounds](../symbols/JXG.GeometryElement.html#bounds)bounds, [../symbols/JXG.GeometryElement.html#clearTrace](../symbols/JXG.GeometryElement.html#clearTrace)clearTrace, [../symbols/JXG.GeometryElement.html#cloneToBackground](../symbols/JXG.GeometryElement.html#cloneToBackground)cloneToBackground, [../symbols/JXG.GeometryElement.html#countChildren](../symbols/JXG.GeometryElement.html#countChildren)countChildren, [../symbols/JXG.GeometryElement.html#createGradient](../symbols/JXG.GeometryElement.html#createGradient)createGradient, [../symbols/JXG.GeometryElement.html#createLabel](../symbols/JXG.GeometryElement.html#createLabel)createLabel, [../symbols/JXG.GeometryElement.html#draggable](../symbols/JXG.GeometryElement.html#draggable)draggable, [../symbols/JXG.GeometryElement.html#eval](../symbols/JXG.GeometryElement.html#eval)eval, [../symbols/JXG.GeometryElement.html#evalVisProp](../symbols/JXG.GeometryElement.html#evalVisProp)evalVisProp, [../symbols/JXG.GeometryElement.html#formatNumberLocale](../symbols/JXG.GeometryElement.html#formatNumberLocale)formatNumberLocale, [../symbols/JXG.GeometryElement.html#fullUpdate](../symbols/JXG.GeometryElement.html#fullUpdate)fullUpdate, [../symbols/JXG.GeometryElement.html#generatePolynomial](../symbols/JXG.GeometryElement.html#generatePolynomial)generatePolynomial, [../symbols/JXG.GeometryElement.html#getAttribute](../symbols/JXG.GeometryElement.html#getAttribute)getAttribute, [../symbols/JXG.GeometryElement.html#getAttributes](../symbols/JXG.GeometryElement.html#getAttributes)getAttributes, [../symbols/JXG.GeometryElement.html#getLabelAnchor](../symbols/JXG.GeometryElement.html#getLabelAnchor)getLabelAnchor, [../symbols/JXG.GeometryElement.html#getName](../symbols/JXG.GeometryElement.html#getName)getName, [../symbols/JXG.GeometryElement.html#getParents](../symbols/JXG.GeometryElement.html#getParents)getParents, [../symbols/JXG.GeometryElement.html#getProperty](../symbols/JXG.GeometryElement.html#getProperty)getProperty, [../symbols/JXG.GeometryElement.html#getSnapSizes](../symbols/JXG.GeometryElement.html#getSnapSizes)getSnapSizes, [../symbols/JXG.GeometryElement.html#getTextAnchor](../symbols/JXG.GeometryElement.html#getTextAnchor)getTextAnchor, [../symbols/JXG.GeometryElement.html#getType](../symbols/JXG.GeometryElement.html#getType)getType, [../symbols/JXG.GeometryElement.html#handleSnapToGrid](../symbols/JXG.GeometryElement.html#handleSnapToGrid)handleSnapToGrid, [../symbols/JXG.GeometryElement.html#hasPoint](../symbols/JXG.GeometryElement.html#hasPoint)hasPoint, [../symbols/JXG.GeometryElement.html#hide](../symbols/JXG.GeometryElement.html#hide)hide, [../symbols/JXG.GeometryElement.html#hideElement](../symbols/JXG.GeometryElement.html#hideElement)hideElement, [../symbols/JXG.GeometryElement.html#noHighlight](../symbols/JXG.GeometryElement.html#noHighlight)noHighlight, [../symbols/JXG.GeometryElement.html#normalize](../symbols/JXG.GeometryElement.html#normalize)normalize, [../symbols/JXG.GeometryElement.html#prepareUpdate](../symbols/JXG.GeometryElement.html#prepareUpdate)prepareUpdate, [../symbols/JXG.GeometryElement.html#remove](../symbols/JXG.GeometryElement.html#remove)remove, [../symbols/JXG.GeometryElement.html#removeAllTicks](../symbols/JXG.GeometryElement.html#removeAllTicks)removeAllTicks, [../symbols/JXG.GeometryElement.html#removeChild](../symbols/JXG.GeometryElement.html#removeChild)removeChild, [../symbols/JXG.GeometryElement.html#removeDescendants](../symbols/JXG.GeometryElement.html#removeDescendants)removeDescendants, [../symbols/JXG.GeometryElement.html#removeTicks](../symbols/JXG.GeometryElement.html#removeTicks)removeTicks, [../symbols/JXG.GeometryElement.html#resolveShortcuts](../symbols/JXG.GeometryElement.html#resolveShortcuts)resolveShortcuts, [../symbols/JXG.GeometryElement.html#setArrow](../symbols/JXG.GeometryElement.html#setArrow)setArrow, [../symbols/JXG.GeometryElement.html#setAttribute](../symbols/JXG.GeometryElement.html#setAttribute)setAttribute, [../symbols/JXG.GeometryElement.html#setDash](../symbols/JXG.GeometryElement.html#setDash)setDash, [../symbols/JXG.GeometryElement.html#setDisplayRendNode](../symbols/JXG.GeometryElement.html#setDisplayRendNode)setDisplayRendNode, [../symbols/JXG.GeometryElement.html#setLabel](../symbols/JXG.GeometryElement.html#setLabel)setLabel, [../symbols/JXG.GeometryElement.html#setLabelText](../symbols/JXG.GeometryElement.html#setLabelText)setLabelText, [../symbols/JXG.GeometryElement.html#setName](../symbols/JXG.GeometryElement.html#setName)setName, [../symbols/JXG.GeometryElement.html#setParents](../symbols/JXG.GeometryElement.html#setParents)setParents, [../symbols/JXG.GeometryElement.html#setPosition](../symbols/JXG.GeometryElement.html#setPosition)setPosition, [../symbols/JXG.GeometryElement.html#setPositionDirectly](../symbols/JXG.GeometryElement.html#setPositionDirectly)setPositionDirectly, [../symbols/JXG.GeometryElement.html#setProperty](../symbols/JXG.GeometryElement.html#setProperty)setProperty, [../symbols/JXG.GeometryElement.html#show](../symbols/JXG.GeometryElement.html#show)show, [../symbols/JXG.GeometryElement.html#showElement](../symbols/JXG.GeometryElement.html#showElement)showElement, [../symbols/JXG.GeometryElement.html#snapToPoints](../symbols/JXG.GeometryElement.html#snapToPoints)snapToPoints, [../symbols/JXG.GeometryElement.html#update](../symbols/JXG.GeometryElement.html#update)update, [../symbols/JXG.GeometryElement.html#updateRenderer](../symbols/JXG.GeometryElement.html#updateRenderer)updateRenderer, [../symbols/JXG.GeometryElement.html#updateVisibility](../symbols/JXG.GeometryElement.html#updateVisibility)updateVisibility, [../symbols/JXG.GeometryElement.html#useLocale](../symbols/JXG.GeometryElement.html#useLocale)useLocale

Events borrowed from class [../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement: [../symbols/JXG.GeometryElement.html#event:attribute](../symbols/JXG.GeometryElement.html#event:attribute)attribute, [../symbols/JXG.GeometryElement.html#event:attribute:key](../symbols/JXG.GeometryElement.html#event:attribute:key)attribute:key, [../symbols/JXG.GeometryElement.html#event:down](../symbols/JXG.GeometryElement.html#event:down)down, [../symbols/JXG.GeometryElement.html#event:drag](../symbols/JXG.GeometryElement.html#event:drag)drag, [../symbols/JXG.GeometryElement.html#event:keydrag](../symbols/JXG.GeometryElement.html#event:keydrag)keydrag, [../symbols/JXG.GeometryElement.html#event:mousedown](../symbols/JXG.GeometryElement.html#event:mousedown)mousedown, [../symbols/JXG.GeometryElement.html#event:mousedrag](../symbols/JXG.GeometryElement.html#event:mousedrag)mousedrag, [../symbols/JXG.GeometryElement.html#event:mousemove](../symbols/JXG.GeometryElement.html#event:mousemove)mousemove, [../symbols/JXG.GeometryElement.html#event:mouseout](../symbols/JXG.GeometryElement.html#event:mouseout)mouseout, [../symbols/JXG.GeometryElement.html#event:mouseover](../symbols/JXG.GeometryElement.html#event:mouseover)mouseover, [../symbols/JXG.GeometryElement.html#event:mouseup](../symbols/JXG.GeometryElement.html#event:mouseup)mouseup, [../symbols/JXG.GeometryElement.html#event:move](../symbols/JXG.GeometryElement.html#event:move)move, [../symbols/JXG.GeometryElement.html#event:out](../symbols/JXG.GeometryElement.html#event:out)out, [../symbols/JXG.GeometryElement.html#event:over](../symbols/JXG.GeometryElement.html#event:over)over, [../symbols/JXG.GeometryElement.html#event:pendown](../symbols/JXG.GeometryElement.html#event:pendown)pendown, [../symbols/JXG.GeometryElement.html#event:pendrag](../symbols/JXG.GeometryElement.html#event:pendrag)pendrag, [../symbols/JXG.GeometryElement.html#event:penup](../symbols/JXG.GeometryElement.html#event:penup)penup, [../symbols/JXG.GeometryElement.html#event:touchdown](../symbols/JXG.GeometryElement.html#event:touchdown)touchdown, [../symbols/JXG.GeometryElement.html#event:touchdrag](../symbols/JXG.GeometryElement.html#event:touchdrag)touchdrag, [../symbols/JXG.GeometryElement.html#event:touchup](../symbols/JXG.GeometryElement.html#event:touchup)touchup, [../symbols/JXG.GeometryElement.html#event:up](../symbols/JXG.GeometryElement.html#event:up)up

Element Detail

**Line3D**

A line in 3D is given by two points, or one point and a direction vector.
That is, there are the following two possibilities to create a Line3D object:

-  The 3D line is defined by two 3D points (Point3D):
The points can be either existing points or coordinate arrays of
the form [x, y, z].

The 3D line is defined by a point (or coordinate array [x, y, z])
a direction given as array [x, y, z] and an optional range
given as array [s, e]. The default value for the range is [-Infinity, Infinity].

All numbers can also be provided as functions returning a number.
The case [point, array] is ambiguous, it is not clear if 'array' contains the coordinates of a point
or of a direction. In that case, 'array' is interpreted as the coordinate array of a point,
i.e. the line is defined by two points.

This element has no direct constructor. To create an instance of this element you have to call [../symbols/JXG.Board.html#create](../symbols/JXG.Board.html#create)JXG.Board#create
with type "line3d".

Possible parent array combinations are:

{[../symbols/JXG.Point3D.html](../symbols/JXG.Point3D.html)JXG.Point3D|array|function} **point1**
{[../symbols/JXG.Point3D.html](../symbols/JXG.Point3D.html)JXG.Point3D|array|function} **point2**

First and second defining point of the line.
The attributes [../symbols/Line3D.html#straightFirst](../symbols/Line3D.html#straightFirst)Line3D#straightFirst and [../symbols/Line3D.html#straightLast](../symbols/Line3D.html#straightLast)Line3D#straightLast control if the line is displayed as
segment, ray or infinite line.

{[../symbols/JXG.Point3D.html](../symbols/JXG.Point3D.html)JXG.Point3D|array|function} **point**
{[../symbols/JXG.Line3D.html](../symbols/JXG.Line3D.html)JXG.Line3D|array|function} **direction**
{array|function} **range**

The line is defined by point, direction and range.

-  point: Point3D or array of length 3

-  direction: array of length 3 or function returning an array of numbers or function returning an array

-  range: array of length 2, elements can also be functions. Use [-Infinity, Infinity] for infinite lines.

Throws:

{Exception}  ****

If the element cannot be constructed with the given parent
objects an exception is thrown.

Examples:

var bound = [-5, 5];
var view = board.create('view3d',
[[-6, -3], [8, 8],
[bound, bound, bound]],
{});
var p = view.create('point3d', [1, 2, 2], { name:'A', size: 5 });
// Lines through 2 points
var l1 = view.create('line3d', [[1, 3, 3], [-3, -3, -3]], {point1: {visible: true}, point2: {visible: true} });
var l2 = view.create('line3d', [p, l1.point1]);

// Line by point, direction, range
var l3 = view.create('line3d', [p, [0, 0, 1], [-2, 4]]);

```

```

var view = board.create(
'view3d',
[[-6, -3], [8, 8],
[[-3, 3], [-3, 3], [-3, 3]]],
{
depthOrder: {
enabled: true
},
projection: 'central',
xPlaneRear: {fillOpacity: 0.2},
yPlaneRear: {fillOpacity: 0.2},
zPlaneRear: {fillOpacity: 0.2}
}
);

var A = view.create('point3d', [0, 0, 0], {size: 2});
var B = view.create('point3d', [2, 1, 1], {size: 2});
var C = view.create('point3d', [-2.5, 2.5, 1.5], {size: 2});

// Draggable line by two points
var line1 = view.create('line3d', [A, B], {
fixed: false,
straightFirst: true,
straightLast: true,
dash: 2
});

// Line by point, direction, and range
var line2 = view.create('line3d', [C, [1, 0, 0], [-1, Infinity]], {
strokeColor: 'blue'
});

// Line by point and array
var line3 = view.create('line3d', [C, [-2.5, -1, 1.5]], {
point2: { visible: true},
strokeColor: 'red'
});

```

```

var view = board.create(
'view3d',
[[-6, -3], [8, 8],
[[-3, 3], [-3, 3], [-3, 3]]],
{
depthOrder: {
enabled: true
},
projection: 'parallel',
xPlaneRear: { fillOpacity: 0.2 },
yPlaneRear: { fillOpacity: 0.2 },
zPlaneRear: { fillOpacity: 0.2 }
}
);

var A = view.create('point3d', [-2, 0, 1], { size: 2 });
var B = view.create('point3d', [-2, 0, 2], { size: 2 });
var line1 = view.create('line3d', [A, B], {
fixed: false,
strokeColor: 'blue',
straightFirst: true,
straightLast: true
});

var C = view.create('point3d', [2, 0, 1], { size: 2 });
var line2 = view.create('line3d', [C, line1, [-Infinity, Infinity]], { strokeColor: 'red' });

```

```

Attribute Detail

{[../symbols/Point3D.html](../symbols/Point3D.html)Point3D}
**point**

Attributes of the defining point in case the line is defined by [point, vector, [range]]

*Defined in: * [../symbols/src/src_options3d.js.html](../symbols/src/src_options3d.js.html)options3d.js.

Default Value:

visible: false, name: ""
```

{[../symbols/Point3D.html](../symbols/Point3D.html)Point3D}
**point1**

Attributes of the first point in case the line is defined by [point, point].

*Defined in: * [../symbols/src/src_options3d.js.html](../symbols/src/src_options3d.js.html)options3d.js.

Default Value:

visible: false, name: ""
```

{[../symbols/Point3D.html](../symbols/Point3D.html)Point3D}
**point2**

Attributes of the second point in case the line is defined by [point, point].

*Defined in: * [../symbols/src/src_options3d.js.html](../symbols/src/src_options3d.js.html)options3d.js.

Default Value:

visible: false, name: ""
```

{Boolean}
**straightFirst**

If the 3D line is defined by two points and if this attribute is true,
the 3D line stretches infinitely in direction of its first point.
Otherwise it ends at point1.

*Defined in: * [../symbols/src/src_options3d.js.html](../symbols/src/src_options3d.js.html)options3d.js.

See:

[../symbols/Line3D.html#straightLast](../symbols/Line3D.html#straightLast)Line3D#straightLast

Default Value:

false

{Boolean}
**straightLast**

If the 3D line is defined by two points and if this attribute is true,
the 3D line stretches infinitely in direction of its second point.
Otherwise it ends at point2.

*Defined in: * [../symbols/src/src_options3d.js.html](../symbols/src/src_options3d.js.html)options3d.js.

See:

[../symbols/Line3D.html#straightFirst](../symbols/Line3D.html#straightFirst)Line3D#straightFirst

Default Value:

false

Field Detail

{Array|Function}
**direction**

Direction which - together with a point - defines the line. Array of numbers or functions (of length 3) or function
returning array of length 3.

See:

[../symbols/Line3D.html#.point](../symbols/Line3D.html#.point)Line3D.point

**endpoints**

Array of length 2 containing the endings of the Line3D element. These are the defining points,
the intersections of the line with the bounding box, or the endings defined by the range.

<private>

{Array}
**getPointCoords**

Determine one end point of a 3D line from point, direction and range).

<static>

{[../symbols/Point3D.html](../symbols/Point3D.html)Point3D}
Line3D.**point**

3D point which - together with a direction - defines the line.

See:

[../symbols/Line3D.html#direction](../symbols/Line3D.html#direction)Line3D#direction

{Array}
**range**

Range [r1, r2] of the line. r1, r2 can be numbers or functions.
The 3D line goes from (point + r1 * direction) to (point + r2 * direction)

Default Value:

[-Infinity, Infinity]

**vec**

Spanning vector of the 3D line. Contains the evaluated coordinates from direction
and range.
The array has length 4, the first entry being 0.

Method Detail

<private>

**setPosition2D**(t)

Set the 2D position of the defining points.

Parameters:

{[../symbols/JXG.Transformation.html](../symbols/JXG.Transformation.html)JXG.Transformation} **t**

projective 2D transformation

<private>

{Object}
**updateCoords**()

Update the array [../symbols/Line3D.html#vec](../symbols/Line3D.html#vec)Line3D#vec containing the homogeneous coords of the spanning vector.

Returns:

{Object} Reference to Line3D object

{Object}
**updateZIndex**()

Update the z-index of the line, i.e. the z-index of its midpoint.

Returns:

{Object} Reference to Line3D object

Attributes borrowed from other Elements

Attributes borrowed from class [../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement: [../symbols/JXG.GeometryElement.html#aria](../symbols/JXG.GeometryElement.html#aria)aria, [../symbols/JXG.GeometryElement.html#cssClass](../symbols/JXG.GeometryElement.html#cssClass)cssClass, [../symbols/JXG.GeometryElement.html#dash](../symbols/JXG.GeometryElement.html#dash)dash, [../symbols/JXG.GeometryElement.html#dashScale](../symbols/JXG.GeometryElement.html#dashScale)dashScale, [../symbols/JXG.GeometryElement.html#draft](../symbols/JXG.GeometryElement.html#draft)draft, [../symbols/JXG.GeometryElement.html#dragToTopOfLayer](../symbols/JXG.GeometryElement.html#dragToTopOfLayer)dragToTopOfLayer, [../symbols/JXG.GeometryElement.html#element3D](../symbols/JXG.GeometryElement.html#element3D)element3D, [../symbols/JXG.GeometryElement.html#fillColor](../symbols/JXG.GeometryElement.html#fillColor)fillColor, [../symbols/JXG.GeometryElement.html#fillOpacity](../symbols/JXG.GeometryElement.html#fillOpacity)fillOpacity, [../symbols/JXG.GeometryElement.html#fixed](../symbols/JXG.GeometryElement.html#fixed)fixed, [../symbols/JXG.GeometryElement.html#frozen](../symbols/JXG.GeometryElement.html#frozen)frozen, [../symbols/JXG.GeometryElement.html#gradient](../symbols/JXG.GeometryElement.html#gradient)gradient, [../symbols/JXG.GeometryElement.html#gradientAngle](../symbols/JXG.GeometryElement.html#gradientAngle)gradientAngle, [../symbols/JXG.GeometryElement.html#gradientCX](../symbols/JXG.GeometryElement.html#gradientCX)gradientCX, [../symbols/JXG.GeometryElement.html#gradientCY](../symbols/JXG.GeometryElement.html#gradientCY)gradientCY, [../symbols/JXG.GeometryElement.html#gradientEndOffset](../symbols/JXG.GeometryElement.html#gradientEndOffset)gradientEndOffset, [../symbols/JXG.GeometryElement.html#gradientFR](../symbols/JXG.GeometryElement.html#gradientFR)gradientFR, [../symbols/JXG.GeometryElement.html#gradientFX](../symbols/JXG.GeometryElement.html#gradientFX)gradientFX, [../symbols/JXG.GeometryElement.html#gradientFY](../symbols/JXG.GeometryElement.html#gradientFY)gradientFY, [../symbols/JXG.GeometryElement.html#gradientR](../symbols/JXG.GeometryElement.html#gradientR)gradientR, [../symbols/JXG.GeometryElement.html#gradientSecondColor](../symbols/JXG.GeometryElement.html#gradientSecondColor)gradientSecondColor, [../symbols/JXG.GeometryElement.html#gradientSecondOpacity](../symbols/JXG.GeometryElement.html#gradientSecondOpacity)gradientSecondOpacity, [../symbols/JXG.GeometryElement.html#gradientStartOffset](../symbols/JXG.GeometryElement.html#gradientStartOffset)gradientStartOffset, [../symbols/JXG.GeometryElement.html#highlight](../symbols/JXG.GeometryElement.html#highlight)highlight, [../symbols/JXG.GeometryElement.html#highlightCssClass](../symbols/JXG.GeometryElement.html#highlightCssClass)highlightCssClass, [../symbols/JXG.GeometryElement.html#highlightFillColor](../symbols/JXG.GeometryElement.html#highlightFillColor)highlightFillColor, [../symbols/JXG.GeometryElement.html#highlightFillOpacity](../symbols/JXG.GeometryElement.html#highlightFillOpacity)highlightFillOpacity, [../symbols/JXG.GeometryElement.html#highlightStrokeColor](../symbols/JXG.GeometryElement.html#highlightStrokeColor)highlightStrokeColor, [../symbols/JXG.GeometryElement.html#highlightStrokeOpacity](../symbols/JXG.GeometryElement.html#highlightStrokeOpacity)highlightStrokeOpacity, [../symbols/JXG.GeometryElement.html#highlightStrokeWidth](../symbols/JXG.GeometryElement.html#highlightStrokeWidth)highlightStrokeWidth, [../symbols/JXG.GeometryElement.html#ignoreForLabelAutoposition](../symbols/JXG.GeometryElement.html#ignoreForLabelAutoposition)ignoreForLabelAutoposition, [../symbols/JXG.GeometryElement.html#isLabel](../symbols/JXG.GeometryElement.html#isLabel)isLabel, [../symbols/JXG.GeometryElement.html#layer](../symbols/JXG.GeometryElement.html#layer)layer, [../symbols/JXG.GeometryElement.html#lineCap](../symbols/JXG.GeometryElement.html#lineCap)lineCap, [../symbols/JXG.GeometryElement.html#needsRegularUpdate](../symbols/JXG.GeometryElement.html#needsRegularUpdate)needsRegularUpdate, [../symbols/JXG.GeometryElement.html#nonnegativeOnly](../symbols/JXG.GeometryElement.html#nonnegativeOnly)nonnegativeOnly, [../symbols/JXG.GeometryElement.html#precision](../symbols/JXG.GeometryElement.html#precision)precision, [../symbols/JXG.GeometryElement.html#priv](../symbols/JXG.GeometryElement.html#priv)priv, [../symbols/JXG.GeometryElement.html#rotatable](../symbols/JXG.GeometryElement.html#rotatable)rotatable, [../symbols/JXG.GeometryElement.html#scalable](../symbols/JXG.GeometryElement.html#scalable)scalable, [../symbols/JXG.GeometryElement.html#shadow](../symbols/JXG.GeometryElement.html#shadow)shadow, [../symbols/JXG.GeometryElement.html#snapToGrid](../symbols/JXG.GeometryElement.html#snapToGrid)snapToGrid, [../symbols/JXG.GeometryElement.html#strokeColor](../symbols/JXG.GeometryElement.html#strokeColor)strokeColor, [../symbols/JXG.GeometryElement.html#strokeOpacity](../symbols/JXG.GeometryElement.html#strokeOpacity)strokeOpacity, [../symbols/JXG.GeometryElement.html#strokeWidth](../symbols/JXG.GeometryElement.html#strokeWidth)strokeWidth, [../symbols/JXG.GeometryElement.html#tabindex](../symbols/JXG.GeometryElement.html#tabindex)tabindex, [../symbols/JXG.GeometryElement.html#trace](../symbols/JXG.GeometryElement.html#trace)trace, [../symbols/JXG.GeometryElement.html#traceAttributes](../symbols/JXG.GeometryElement.html#traceAttributes)traceAttributes, [../symbols/JXG.GeometryElement.html#transitionDuration](../symbols/JXG.GeometryElement.html#transitionDuration)transitionDuration, [../symbols/JXG.GeometryElement.html#transitionProperties](../symbols/JXG.GeometryElement.html#transitionProperties)transitionProperties, [../symbols/JXG.GeometryElement.html#visible](../symbols/JXG.GeometryElement.html#visible)visible, [../symbols/JXG.GeometryElement.html#withLabel](../symbols/JXG.GeometryElement.html#withLabel)withLabel

Fields borrowed from other Elements

Fields borrowed from class [../symbols/JXG.GeometryElement3D.html](../symbols/JXG.GeometryElement3D.html)JXG.GeometryElement3D: [../symbols/JXG.GeometryElement3D.html#element2D](../symbols/JXG.GeometryElement3D.html#element2D)element2D, [../symbols/JXG.GeometryElement3D.html#is3D](../symbols/JXG.GeometryElement3D.html#is3D)is3D, [../symbols/JXG.GeometryElement3D.html#view](../symbols/JXG.GeometryElement3D.html#view)view
Fields borrowed from class [../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement: [../symbols/JXG.GeometryElement.html#_org_type](../symbols/JXG.GeometryElement.html#_org_type)_org_type, [../symbols/JXG.GeometryElement.html#_pos](../symbols/JXG.GeometryElement.html#_pos)_pos, [../symbols/JXG.GeometryElement.html#ancestors](../symbols/JXG.GeometryElement.html#ancestors)ancestors, [../symbols/JXG.GeometryElement.html#baseElement](../symbols/JXG.GeometryElement.html#baseElement)baseElement, [../symbols/JXG.GeometryElement.html#board](../symbols/JXG.GeometryElement.html#board)board, [../symbols/JXG.GeometryElement.html#childElements](../symbols/JXG.GeometryElement.html#childElements)childElements, [../symbols/JXG.GeometryElement.html#descendants](../symbols/JXG.GeometryElement.html#descendants)descendants, [../symbols/JXG.GeometryElement.html#dump](../symbols/JXG.GeometryElement.html#dump)dump, [../symbols/JXG.GeometryElement.html#elementClass](../symbols/JXG.GeometryElement.html#elementClass)elementClass, [../symbols/JXG.GeometryElement.html#elType](../symbols/JXG.GeometryElement.html#elType)elType, [../symbols/JXG.GeometryElement.html#hasLabel](../symbols/JXG.GeometryElement.html#hasLabel)hasLabel, [../symbols/JXG.GeometryElement.html#highlighted](../symbols/JXG.GeometryElement.html#highlighted)highlighted, [../symbols/JXG.GeometryElement.html#id](../symbols/JXG.GeometryElement.html#id)id, [../symbols/JXG.GeometryElement.html#inherits](../symbols/JXG.GeometryElement.html#inherits)inherits, [../symbols/JXG.GeometryElement.html#isDraggable](../symbols/JXG.GeometryElement.html#isDraggable)isDraggable, [../symbols/JXG.GeometryElement.html#isReal](../symbols/JXG.GeometryElement.html#isReal)isReal, [../symbols/JXG.GeometryElement.html#lastDragTime](../symbols/JXG.GeometryElement.html#lastDragTime)lastDragTime, [../symbols/JXG.GeometryElement.html#methodMap](../symbols/JXG.GeometryElement.html#methodMap)methodMap, [../symbols/JXG.GeometryElement.html#mouseover](../symbols/JXG.GeometryElement.html#mouseover)mouseover, [../symbols/JXG.GeometryElement.html#name](../symbols/JXG.GeometryElement.html#name)name, [../symbols/JXG.GeometryElement.html#needsUpdate](../symbols/JXG.GeometryElement.html#needsUpdate)needsUpdate, [../symbols/JXG.GeometryElement.html#notExistingParents](../symbols/JXG.GeometryElement.html#notExistingParents)notExistingParents, [../symbols/JXG.GeometryElement.html#numTraces](../symbols/JXG.GeometryElement.html#numTraces)numTraces, [../symbols/JXG.GeometryElement.html#parents](../symbols/JXG.GeometryElement.html#parents)parents, [../symbols/JXG.GeometryElement.html#quadraticform](../symbols/JXG.GeometryElement.html#quadraticform)quadraticform, [../symbols/JXG.GeometryElement.html#rendNode](../symbols/JXG.GeometryElement.html#rendNode)rendNode, [../symbols/JXG.GeometryElement.html#stdform](../symbols/JXG.GeometryElement.html#stdform)stdform, [../symbols/JXG.GeometryElement.html#subs](../symbols/JXG.GeometryElement.html#subs)subs, [../symbols/JXG.GeometryElement.html#symbolic](../symbols/JXG.GeometryElement.html#symbolic)symbolic, [../symbols/JXG.GeometryElement.html#traces](../symbols/JXG.GeometryElement.html#traces)traces, [../symbols/JXG.GeometryElement.html#transformations](../symbols/JXG.GeometryElement.html#transformations)transformations, [../symbols/JXG.GeometryElement.html#type](../symbols/JXG.GeometryElement.html#type)type, [../symbols/JXG.GeometryElement.html#visProp](../symbols/JXG.GeometryElement.html#visProp)visProp, [../symbols/JXG.GeometryElement.html#visPropCalc](../symbols/JXG.GeometryElement.html#visPropCalc)visPropCalc

Methods borrowed from other Elements

Methods borrowed from class [../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement: [../symbols/JXG.GeometryElement.html#_set](../symbols/JXG.GeometryElement.html#_set)_set, [../symbols/JXG.GeometryElement.html#addChild](../symbols/JXG.GeometryElement.html#addChild)addChild, [../symbols/JXG.GeometryElement.html#addDescendants](../symbols/JXG.GeometryElement.html#addDescendants)addDescendants, [../symbols/JXG.GeometryElement.html#addParents](../symbols/JXG.GeometryElement.html#addParents)addParents, [../symbols/JXG.GeometryElement.html#addParentsFromJCFunctions](../symbols/JXG.GeometryElement.html#addParentsFromJCFunctions)addParentsFromJCFunctions, [../symbols/JXG.GeometryElement.html#addRotation](../symbols/JXG.GeometryElement.html#addRotation)addRotation, [../symbols/JXG.GeometryElement.html#addTicks](../symbols/JXG.GeometryElement.html#addTicks)addTicks, [../symbols/JXG.GeometryElement.html#addTransform](../symbols/JXG.GeometryElement.html#addTransform)addTransform, [../symbols/JXG.GeometryElement.html#animate](../symbols/JXG.GeometryElement.html#animate)animate, [../symbols/JXG.GeometryElement.html#bounds](../symbols/JXG.GeometryElement.html#bounds)bounds, [../symbols/JXG.GeometryElement.html#clearTrace](../symbols/JXG.GeometryElement.html#clearTrace)clearTrace, [../symbols/JXG.GeometryElement.html#cloneToBackground](../symbols/JXG.GeometryElement.html#cloneToBackground)cloneToBackground, [../symbols/JXG.GeometryElement.html#countChildren](../symbols/JXG.GeometryElement.html#countChildren)countChildren, [../symbols/JXG.GeometryElement.html#createGradient](../symbols/JXG.GeometryElement.html#createGradient)createGradient, [../symbols/JXG.GeometryElement.html#createLabel](../symbols/JXG.GeometryElement.html#createLabel)createLabel, [../symbols/JXG.GeometryElement.html#draggable](../symbols/JXG.GeometryElement.html#draggable)draggable, [../symbols/JXG.GeometryElement.html#eval](../symbols/JXG.GeometryElement.html#eval)eval, [../symbols/JXG.GeometryElement.html#evalVisProp](../symbols/JXG.GeometryElement.html#evalVisProp)evalVisProp, [../symbols/JXG.GeometryElement.html#formatNumberLocale](../symbols/JXG.GeometryElement.html#formatNumberLocale)formatNumberLocale, [../symbols/JXG.GeometryElement.html#fullUpdate](../symbols/JXG.GeometryElement.html#fullUpdate)fullUpdate, [../symbols/JXG.GeometryElement.html#generatePolynomial](../symbols/JXG.GeometryElement.html#generatePolynomial)generatePolynomial, [../symbols/JXG.GeometryElement.html#getAttribute](../symbols/JXG.GeometryElement.html#getAttribute)getAttribute, [../symbols/JXG.GeometryElement.html#getAttributes](../symbols/JXG.GeometryElement.html#getAttributes)getAttributes, [../symbols/JXG.GeometryElement.html#getLabelAnchor](../symbols/JXG.GeometryElement.html#getLabelAnchor)getLabelAnchor, [../symbols/JXG.GeometryElement.html#getName](../symbols/JXG.GeometryElement.html#getName)getName, [../symbols/JXG.GeometryElement.html#getParents](../symbols/JXG.GeometryElement.html#getParents)getParents, [../symbols/JXG.GeometryElement.html#getProperty](../symbols/JXG.GeometryElement.html#getProperty)getProperty, [../symbols/JXG.GeometryElement.html#getSnapSizes](../symbols/JXG.GeometryElement.html#getSnapSizes)getSnapSizes, [../symbols/JXG.GeometryElement.html#getTextAnchor](../symbols/JXG.GeometryElement.html#getTextAnchor)getTextAnchor, [../symbols/JXG.GeometryElement.html#getType](../symbols/JXG.GeometryElement.html#getType)getType, [../symbols/JXG.GeometryElement.html#handleSnapToGrid](../symbols/JXG.GeometryElement.html#handleSnapToGrid)handleSnapToGrid, [../symbols/JXG.GeometryElement.html#hasPoint](../symbols/JXG.GeometryElement.html#hasPoint)hasPoint, [../symbols/JXG.GeometryElement.html#hide](../symbols/JXG.GeometryElement.html#hide)hide, [../symbols/JXG.GeometryElement.html#hideElement](../symbols/JXG.GeometryElement.html#hideElement)hideElement, [../symbols/JXG.GeometryElement.html#noHighlight](../symbols/JXG.GeometryElement.html#noHighlight)noHighlight, [../symbols/JXG.GeometryElement.html#normalize](../symbols/JXG.GeometryElement.html#normalize)normalize, [../symbols/JXG.GeometryElement.html#prepareUpdate](../symbols/JXG.GeometryElement.html#prepareUpdate)prepareUpdate, [../symbols/JXG.GeometryElement.html#remove](../symbols/JXG.GeometryElement.html#remove)remove, [../symbols/JXG.GeometryElement.html#removeAllTicks](../symbols/JXG.GeometryElement.html#removeAllTicks)removeAllTicks, [../symbols/JXG.GeometryElement.html#removeChild](../symbols/JXG.GeometryElement.html#removeChild)removeChild, [../symbols/JXG.GeometryElement.html#removeDescendants](../symbols/JXG.GeometryElement.html#removeDescendants)removeDescendants, [../symbols/JXG.GeometryElement.html#removeTicks](../symbols/JXG.GeometryElement.html#removeTicks)removeTicks, [../symbols/JXG.GeometryElement.html#resolveShortcuts](../symbols/JXG.GeometryElement.html#resolveShortcuts)resolveShortcuts, [../symbols/JXG.GeometryElement.html#setArrow](../symbols/JXG.GeometryElement.html#setArrow)setArrow, [../symbols/JXG.GeometryElement.html#setAttribute](../symbols/JXG.GeometryElement.html#setAttribute)setAttribute, [../symbols/JXG.GeometryElement.html#setDash](../symbols/JXG.GeometryElement.html#setDash)setDash, [../symbols/JXG.GeometryElement.html#setDisplayRendNode](../symbols/JXG.GeometryElement.html#setDisplayRendNode)setDisplayRendNode, [../symbols/JXG.GeometryElement.html#setLabel](../symbols/JXG.GeometryElement.html#setLabel)setLabel, [../symbols/JXG.GeometryElement.html#setLabelText](../symbols/JXG.GeometryElement.html#setLabelText)setLabelText, [../symbols/JXG.GeometryElement.html#setName](../symbols/JXG.GeometryElement.html#setName)setName, [../symbols/JXG.GeometryElement.html#setParents](../symbols/JXG.GeometryElement.html#setParents)setParents, [../symbols/JXG.GeometryElement.html#setPosition](../symbols/JXG.GeometryElement.html#setPosition)setPosition, [../symbols/JXG.GeometryElement.html#setPositionDirectly](../symbols/JXG.GeometryElement.html#setPositionDirectly)setPositionDirectly, [../symbols/JXG.GeometryElement.html#setProperty](../symbols/JXG.GeometryElement.html#setProperty)setProperty, [../symbols/JXG.GeometryElement.html#show](../symbols/JXG.GeometryElement.html#show)show, [../symbols/JXG.GeometryElement.html#showElement](../symbols/JXG.GeometryElement.html#showElement)showElement, [../symbols/JXG.GeometryElement.html#snapToPoints](../symbols/JXG.GeometryElement.html#snapToPoints)snapToPoints, [../symbols/JXG.GeometryElement.html#update](../symbols/JXG.GeometryElement.html#update)update, [../symbols/JXG.GeometryElement.html#updateRenderer](../symbols/JXG.GeometryElement.html#updateRenderer)updateRenderer, [../symbols/JXG.GeometryElement.html#updateVisibility](../symbols/JXG.GeometryElement.html#updateVisibility)updateVisibility, [../symbols/JXG.GeometryElement.html#useLocale](../symbols/JXG.GeometryElement.html#useLocale)useLocale

Events borrowed from other Elements

Events borrowed from class [../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement: [../symbols/JXG.GeometryElement.html#event:attribute](../symbols/JXG.GeometryElement.html#event:attribute)attribute, [../symbols/JXG.GeometryElement.html#event:attribute:key](../symbols/JXG.GeometryElement.html#event:attribute:key)attribute:key, [../symbols/JXG.GeometryElement.html#event:down](../symbols/JXG.GeometryElement.html#event:down)down, [../symbols/JXG.GeometryElement.html#event:drag](../symbols/JXG.GeometryElement.html#event:drag)drag, [../symbols/JXG.GeometryElement.html#event:keydrag](../symbols/JXG.GeometryElement.html#event:keydrag)keydrag, [../symbols/JXG.GeometryElement.html#event:mousedown](../symbols/JXG.GeometryElement.html#event:mousedown)mousedown, [../symbols/JXG.GeometryElement.html#event:mousedrag](../symbols/JXG.GeometryElement.html#event:mousedrag)mousedrag, [../symbols/JXG.GeometryElement.html#event:mousemove](../symbols/JXG.GeometryElement.html#event:mousemove)mousemove, [../symbols/JXG.GeometryElement.html#event:mouseout](../symbols/JXG.GeometryElement.html#event:mouseout)mouseout, [../symbols/JXG.GeometryElement.html#event:mouseover](../symbols/JXG.GeometryElement.html#event:mouseover)mouseover, [../symbols/JXG.GeometryElement.html#event:mouseup](../symbols/JXG.GeometryElement.html#event:mouseup)mouseup, [../symbols/JXG.GeometryElement.html#event:move](../symbols/JXG.GeometryElement.html#event:move)move, [../symbols/JXG.GeometryElement.html#event:out](../symbols/JXG.GeometryElement.html#event:out)out, [../symbols/JXG.GeometryElement.html#event:over](../symbols/JXG.GeometryElement.html#event:over)over, [../symbols/JXG.GeometryElement.html#event:pendown](../symbols/JXG.GeometryElement.html#event:pendown)pendown, [../symbols/JXG.GeometryElement.html#event:pendrag](../symbols/JXG.GeometryElement.html#event:pendrag)pendrag, [../symbols/JXG.GeometryElement.html#event:penup](../symbols/JXG.GeometryElement.html#event:penup)penup, [../symbols/JXG.GeometryElement.html#event:touchdown](../symbols/JXG.GeometryElement.html#event:touchdown)touchdown, [../symbols/JXG.GeometryElement.html#event:touchdrag](../symbols/JXG.GeometryElement.html#event:touchdrag)touchdrag, [../symbols/JXG.GeometryElement.html#event:touchup](../symbols/JXG.GeometryElement.html#event:touchup)touchup, [../symbols/JXG.GeometryElement.html#event:up](../symbols/JXG.GeometryElement.html#event:up)up

Documentation generated by [https://www.npmjs.com/package/jsdoc-toolkit](https://www.npmjs.com/package/jsdoc-toolkit)JsDoc Toolkit 2.4.0 on Wed Nov 19 2025 13:52:20 GMT+0100 (Mitteleuropäische Normalzeit)