#

Element Plane3D

**[../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement**
↳ **[../symbols/JXG.GeometryElement3D.html](../symbols/JXG.GeometryElement3D.html)JXG.GeometryElement3D**
↳ **Plane3D**

A 3D plane is defined either by a point and two linearly independent vectors, or by three points.

*Defined in: * [../symbols/src/src_3d_linspace3d.js.html](../symbols/src/src_3d_linspace3d.js.html)linspace3d.js.

Extends
[../symbols/JXG.GeometryElement3D.html](../symbols/JXG.GeometryElement3D.html)JXG.GeometryElement3D.

Element Summary

Constructor Attributes
Constructor Name and Description

**[../symbols/Plane3D.html#constructor](../symbols/Plane3D.html#constructor)Plane3D**

A 3D plane is defined either by a point and two linearly independent vectors, or by three points.

Attributes Summary

Field Attributes
Field Name and Description

**[../symbols/Plane3D.html#mesh3d](../symbols/Plane3D.html#mesh3d)mesh3d**

Optional 3D mesh of a finite plane.

**[../symbols/Plane3D.html#point](../symbols/Plane3D.html#point)point**

Attributes of the defining point in case the plane is defined by [point, direction1, direction2, [range1, [range2]]].

**[../symbols/Plane3D.html#point1](../symbols/Plane3D.html#point1)point1**

Attributes of the first point in case the plane is defined by [point, point, point].

**[../symbols/Plane3D.html#point2](../symbols/Plane3D.html#point2)point2**

Attributes of the second point in case the plane is defined by [point, point, point].

**[../symbols/Plane3D.html#point3](../symbols/Plane3D.html#point3)point3**

Attributes of the third point in case the plane is defined by [point, point, point].

**[../symbols/Plane3D.html#threePoints](../symbols/Plane3D.html#threePoints)threePoints**

If the second parameter and the third parameter are given as arrays or functions and threePoints:true
then the second and third parameter are interpreted as point coordinates and not as directions, i.e.

Field Summary

Field Attributes
Field Name and Description

<private>

**[../symbols/Plane3D.html#d](../symbols/Plane3D.html#d)d**

Right hand side of the Hesse normal form.

**[../symbols/Plane3D.html#direction1](../symbols/Plane3D.html#direction1)direction1**

Two linearly independent vectors - together with a point - define the plane.

**[../symbols/Plane3D.html#direction2](../symbols/Plane3D.html#direction2)direction2**

Two linearly independent vectors - together with a point - define the plane.

<private>

**[../symbols/Plane3D.html#normal](../symbols/Plane3D.html#normal)normal**

Normal vector of the plane.

<static>

Plane3D.**[../symbols/Plane3D.html#.point](../symbols/Plane3D.html#.point)point**

3D point which - together with two direction vectors - defines the plane.

**[../symbols/Plane3D.html#range_u](../symbols/Plane3D.html#range_u)range_u**

Range [r1, r2] of direction1.

**[../symbols/Plane3D.html#range_v](../symbols/Plane3D.html#range_v)range_v**

Range [r1, r2] of direction2.

<private>

**[../symbols/Plane3D.html#vec1](../symbols/Plane3D.html#vec1)vec1**

Spanning vector 1 of the 3D plane.

<private>

**[../symbols/Plane3D.html#vec2](../symbols/Plane3D.html#vec2)vec2**

Spanning vector 2 of the 3D plane.

Method Summary

Method Attributes
Method Name and Description

**[../symbols/Plane3D.html#F](../symbols/Plane3D.html#F)F**(u, v)

Get coordinate array [x, y, z] of a point on the plane for parameters (u, v).

<private>

**[../symbols/Plane3D.html#updateCoords](../symbols/Plane3D.html#updateCoords)updateCoords**()

Update the arrays JXG.Plane3D#vec1 and JXG.Plane3D#vec1 containing the homogeneous coords of the spanning vectors.

<private>

**[../symbols/Plane3D.html#updateNormal](../symbols/Plane3D.html#updateNormal)updateNormal**()

Update the Hesse normal form of the plane, i.e.

**[../symbols/Plane3D.html#X](../symbols/Plane3D.html#X)X**(u, v)

Get x-coordinate of a point on the plane for parameters (u, v).

**[../symbols/Plane3D.html#Y](../symbols/Plane3D.html#Y)Y**(u, v)

Get y-coordinate of a point on the plane for parameters (u, v).

**[../symbols/Plane3D.html#Z](../symbols/Plane3D.html#Z)Z**(u, v)

Get z-coordinate of a point on the plane for parameters (u, v).

Methods borrowed from class [../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement: [../symbols/JXG.GeometryElement.html#_set](../symbols/JXG.GeometryElement.html#_set)_set, [../symbols/JXG.GeometryElement.html#addChild](../symbols/JXG.GeometryElement.html#addChild)addChild, [../symbols/JXG.GeometryElement.html#addDescendants](../symbols/JXG.GeometryElement.html#addDescendants)addDescendants, [../symbols/JXG.GeometryElement.html#addParents](../symbols/JXG.GeometryElement.html#addParents)addParents, [../symbols/JXG.GeometryElement.html#addParentsFromJCFunctions](../symbols/JXG.GeometryElement.html#addParentsFromJCFunctions)addParentsFromJCFunctions, [../symbols/JXG.GeometryElement.html#addRotation](../symbols/JXG.GeometryElement.html#addRotation)addRotation, [../symbols/JXG.GeometryElement.html#addTicks](../symbols/JXG.GeometryElement.html#addTicks)addTicks, [../symbols/JXG.GeometryElement.html#addTransform](../symbols/JXG.GeometryElement.html#addTransform)addTransform, [../symbols/JXG.GeometryElement.html#animate](../symbols/JXG.GeometryElement.html#animate)animate, [../symbols/JXG.GeometryElement.html#bounds](../symbols/JXG.GeometryElement.html#bounds)bounds, [../symbols/JXG.GeometryElement.html#clearTrace](../symbols/JXG.GeometryElement.html#clearTrace)clearTrace, [../symbols/JXG.GeometryElement.html#cloneToBackground](../symbols/JXG.GeometryElement.html#cloneToBackground)cloneToBackground, [../symbols/JXG.GeometryElement.html#countChildren](../symbols/JXG.GeometryElement.html#countChildren)countChildren, [../symbols/JXG.GeometryElement.html#createGradient](../symbols/JXG.GeometryElement.html#createGradient)createGradient, [../symbols/JXG.GeometryElement.html#createLabel](../symbols/JXG.GeometryElement.html#createLabel)createLabel, [../symbols/JXG.GeometryElement.html#draggable](../symbols/JXG.GeometryElement.html#draggable)draggable, [../symbols/JXG.GeometryElement.html#eval](../symbols/JXG.GeometryElement.html#eval)eval, [../symbols/JXG.GeometryElement.html#evalVisProp](../symbols/JXG.GeometryElement.html#evalVisProp)evalVisProp, [../symbols/JXG.GeometryElement.html#formatNumberLocale](../symbols/JXG.GeometryElement.html#formatNumberLocale)formatNumberLocale, [../symbols/JXG.GeometryElement.html#fullUpdate](../symbols/JXG.GeometryElement.html#fullUpdate)fullUpdate, [../symbols/JXG.GeometryElement.html#generatePolynomial](../symbols/JXG.GeometryElement.html#generatePolynomial)generatePolynomial, [../symbols/JXG.GeometryElement.html#getAttribute](../symbols/JXG.GeometryElement.html#getAttribute)getAttribute, [../symbols/JXG.GeometryElement.html#getAttributes](../symbols/JXG.GeometryElement.html#getAttributes)getAttributes, [../symbols/JXG.GeometryElement.html#getLabelAnchor](../symbols/JXG.GeometryElement.html#getLabelAnchor)getLabelAnchor, [../symbols/JXG.GeometryElement.html#getName](../symbols/JXG.GeometryElement.html#getName)getName, [../symbols/JXG.GeometryElement.html#getParents](../symbols/JXG.GeometryElement.html#getParents)getParents, [../symbols/JXG.GeometryElement.html#getProperty](../symbols/JXG.GeometryElement.html#getProperty)getProperty, [../symbols/JXG.GeometryElement.html#getSnapSizes](../symbols/JXG.GeometryElement.html#getSnapSizes)getSnapSizes, [../symbols/JXG.GeometryElement.html#getTextAnchor](../symbols/JXG.GeometryElement.html#getTextAnchor)getTextAnchor, [../symbols/JXG.GeometryElement.html#getType](../symbols/JXG.GeometryElement.html#getType)getType, [../symbols/JXG.GeometryElement.html#handleSnapToGrid](../symbols/JXG.GeometryElement.html#handleSnapToGrid)handleSnapToGrid, [../symbols/JXG.GeometryElement.html#hasPoint](../symbols/JXG.GeometryElement.html#hasPoint)hasPoint, [../symbols/JXG.GeometryElement.html#hide](../symbols/JXG.GeometryElement.html#hide)hide, [../symbols/JXG.GeometryElement.html#hideElement](../symbols/JXG.GeometryElement.html#hideElement)hideElement, [../symbols/JXG.GeometryElement.html#noHighlight](../symbols/JXG.GeometryElement.html#noHighlight)noHighlight, [../symbols/JXG.GeometryElement.html#normalize](../symbols/JXG.GeometryElement.html#normalize)normalize, [../symbols/JXG.GeometryElement.html#prepareUpdate](../symbols/JXG.GeometryElement.html#prepareUpdate)prepareUpdate, [../symbols/JXG.GeometryElement.html#remove](../symbols/JXG.GeometryElement.html#remove)remove, [../symbols/JXG.GeometryElement.html#removeAllTicks](../symbols/JXG.GeometryElement.html#removeAllTicks)removeAllTicks, [../symbols/JXG.GeometryElement.html#removeChild](../symbols/JXG.GeometryElement.html#removeChild)removeChild, [../symbols/JXG.GeometryElement.html#removeDescendants](../symbols/JXG.GeometryElement.html#removeDescendants)removeDescendants, [../symbols/JXG.GeometryElement.html#removeTicks](../symbols/JXG.GeometryElement.html#removeTicks)removeTicks, [../symbols/JXG.GeometryElement.html#resolveShortcuts](../symbols/JXG.GeometryElement.html#resolveShortcuts)resolveShortcuts, [../symbols/JXG.GeometryElement.html#setArrow](../symbols/JXG.GeometryElement.html#setArrow)setArrow, [../symbols/JXG.GeometryElement.html#setAttribute](../symbols/JXG.GeometryElement.html#setAttribute)setAttribute, [../symbols/JXG.GeometryElement.html#setDash](../symbols/JXG.GeometryElement.html#setDash)setDash, [../symbols/JXG.GeometryElement.html#setDisplayRendNode](../symbols/JXG.GeometryElement.html#setDisplayRendNode)setDisplayRendNode, [../symbols/JXG.GeometryElement.html#setLabel](../symbols/JXG.GeometryElement.html#setLabel)setLabel, [../symbols/JXG.GeometryElement.html#setLabelText](../symbols/JXG.GeometryElement.html#setLabelText)setLabelText, [../symbols/JXG.GeometryElement.html#setName](../symbols/JXG.GeometryElement.html#setName)setName, [../symbols/JXG.GeometryElement.html#setParents](../symbols/JXG.GeometryElement.html#setParents)setParents, [../symbols/JXG.GeometryElement.html#setPosition](../symbols/JXG.GeometryElement.html#setPosition)setPosition, [../symbols/JXG.GeometryElement.html#setPositionDirectly](../symbols/JXG.GeometryElement.html#setPositionDirectly)setPositionDirectly, [../symbols/JXG.GeometryElement.html#setProperty](../symbols/JXG.GeometryElement.html#setProperty)setProperty, [../symbols/JXG.GeometryElement.html#show](../symbols/JXG.GeometryElement.html#show)show, [../symbols/JXG.GeometryElement.html#showElement](../symbols/JXG.GeometryElement.html#showElement)showElement, [../symbols/JXG.GeometryElement.html#snapToPoints](../symbols/JXG.GeometryElement.html#snapToPoints)snapToPoints, [../symbols/JXG.GeometryElement.html#update](../symbols/JXG.GeometryElement.html#update)update, [../symbols/JXG.GeometryElement.html#updateRenderer](../symbols/JXG.GeometryElement.html#updateRenderer)updateRenderer, [../symbols/JXG.GeometryElement.html#updateVisibility](../symbols/JXG.GeometryElement.html#updateVisibility)updateVisibility, [../symbols/JXG.GeometryElement.html#useLocale](../symbols/JXG.GeometryElement.html#useLocale)useLocale

Events borrowed from class [../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement: [../symbols/JXG.GeometryElement.html#event:attribute](../symbols/JXG.GeometryElement.html#event:attribute)attribute, [../symbols/JXG.GeometryElement.html#event:attribute:key](../symbols/JXG.GeometryElement.html#event:attribute:key)attribute:key, [../symbols/JXG.GeometryElement.html#event:down](../symbols/JXG.GeometryElement.html#event:down)down, [../symbols/JXG.GeometryElement.html#event:drag](../symbols/JXG.GeometryElement.html#event:drag)drag, [../symbols/JXG.GeometryElement.html#event:keydrag](../symbols/JXG.GeometryElement.html#event:keydrag)keydrag, [../symbols/JXG.GeometryElement.html#event:mousedown](../symbols/JXG.GeometryElement.html#event:mousedown)mousedown, [../symbols/JXG.GeometryElement.html#event:mousedrag](../symbols/JXG.GeometryElement.html#event:mousedrag)mousedrag, [../symbols/JXG.GeometryElement.html#event:mousemove](../symbols/JXG.GeometryElement.html#event:mousemove)mousemove, [../symbols/JXG.GeometryElement.html#event:mouseout](../symbols/JXG.GeometryElement.html#event:mouseout)mouseout, [../symbols/JXG.GeometryElement.html#event:mouseover](../symbols/JXG.GeometryElement.html#event:mouseover)mouseover, [../symbols/JXG.GeometryElement.html#event:mouseup](../symbols/JXG.GeometryElement.html#event:mouseup)mouseup, [../symbols/JXG.GeometryElement.html#event:move](../symbols/JXG.GeometryElement.html#event:move)move, [../symbols/JXG.GeometryElement.html#event:out](../symbols/JXG.GeometryElement.html#event:out)out, [../symbols/JXG.GeometryElement.html#event:over](../symbols/JXG.GeometryElement.html#event:over)over, [../symbols/JXG.GeometryElement.html#event:pendown](../symbols/JXG.GeometryElement.html#event:pendown)pendown, [../symbols/JXG.GeometryElement.html#event:pendrag](../symbols/JXG.GeometryElement.html#event:pendrag)pendrag, [../symbols/JXG.GeometryElement.html#event:penup](../symbols/JXG.GeometryElement.html#event:penup)penup, [../symbols/JXG.GeometryElement.html#event:touchdown](../symbols/JXG.GeometryElement.html#event:touchdown)touchdown, [../symbols/JXG.GeometryElement.html#event:touchdrag](../symbols/JXG.GeometryElement.html#event:touchdrag)touchdrag, [../symbols/JXG.GeometryElement.html#event:touchup](../symbols/JXG.GeometryElement.html#event:touchup)touchup, [../symbols/JXG.GeometryElement.html#event:up](../symbols/JXG.GeometryElement.html#event:up)up

Element Detail

**Plane3D**

A 3D plane is defined either by a point and two linearly independent vectors, or by three points.
In the first case, the parameters are a 3D point (or a coordinate array) and two vectors (arrays).
In the second case, the parameters consist of three 3D points (given as points or coordinate arrays).
In order to distinguish the two cases, in the latter case (three points), the additional attribute [../symbols/Plane3D.html#threePoints](../symbols/Plane3D.html#threePoints)Plane3D#threePoints
has to be supplied if both, the second point and the third point, are given as arrays or functions. Otherwise, it would not be
clear if the input arrays have to be interpreted as points or directions.

All coordinate arrays can be supplied as functions returning a coordinate array.

This element has no direct constructor. To create an instance of this element you have to call [../symbols/JXG.Board.html#create](../symbols/JXG.Board.html#create)JXG.Board#create
with type "plane3d".

Possible parent array combinations are:

{[../symbols/JXG.Point3D.html](../symbols/JXG.Point3D.html)JXG.Point3D|array|function} **point**
{[../symbols/JXG.Line3D.html](../symbols/JXG.Line3D.html)JXG.Line3D|array|function} **direction1**
{[../symbols/JXG.Line3D.html](../symbols/JXG.Line3D.html)JXG.Line3D|array|function} **direction2**
{array|function} **[range1]**
{array|function} **[range2]**

The plane is defined by point, direction1, direction2, range1, and range2.

-  point: Point3D or array of length 3

-  direction1: line3d element or array of length 3 or function returning an array of numbers or function returning an array

-  direction2: line3d element or array of length 3 or function returning an array of numbers or function returning an array

-  range1: array of length 2, elements can also be functions. Use [-Infinity, Infinity] for infinite lines.

-  range2: array of length 2, elements can also be functions. Use [-Infinity, Infinity] for infinite lines.

{[../symbols/JXG.Point3D.html](../symbols/JXG.Point3D.html)JXG.Point3D|array|function} **point1**
{[../symbols/JXG.Point3D.html](../symbols/JXG.Point3D.html)JXG.Point3D|array|function} **point2**
{[../symbols/JXG.Point3D.html](../symbols/JXG.Point3D.html)JXG.Point3D|array|function} **point3**

The plane is defined by three points.

Throws:

{Exception}  ****

If the element cannot be constructed with the given parent
objects an exception is thrown.

Examples:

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

var A = view.create('point3d', [-2, 0, 1], {size: 2});

// Infinite Plane by point and two directions
var plane = view.create('plane3d', [A, [1, 0, 0], [0, 1, 0], [-Infinity, Infinity], [-Infinity, Infinity]]);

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

var A = view.create('point3d', [-2, 0, 1], {size: 2});

// Finite Plane by point and two directions
var plane1 = view.create('plane3d', [A, [1, 0, 0], [0, 1, 0], [-2, 2], [-2, 2]]);
var plane2 = view.create('plane3d', [[0, 0, -1], [1, 0, 0], [0, 1, 0], [-2, 2], [-2, 2]], {
mesh3d: { visible: true },
point: {visible: true, name: "B", fixed: false}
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
projection: 'central',
xPlaneRear: { visible: false, fillOpacity: 0.2 },
yPlaneRear: { visible: false, fillOpacity: 0.2 },
zPlaneRear: { fillOpacity: 0.2 }
}
);

var A = view.create('point3d', [-2, 0, 1], { size: 2 });

var line1 = view.create('line3d', [A, [0, 0, 1], [-Infinity, Infinity]], { strokeColor: 'blue' });
var line2 = view.create('line3d', [A, [1, 1, 0], [-Infinity, Infinity]], { strokeColor: 'blue' });

// Plane by point and two lines
var plane2 = view.create('plane3d', [A, line1, line2], {
fillColor: 'blue'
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
projection: 'central',
xPlaneRear: {fillOpacity: 0.2},
yPlaneRear: {fillOpacity: 0.2},
zPlaneRear: {fillOpacity: 0.2}
}
);

var A = view.create('point3d', [0, 0, 1], {size: 2});
var B = view.create('point3d', [2, 2, 1], {size: 2});
var C = view.create('point3d', [-2, 0, 1], {size: 2});

// Plane by three points
var plane = view.create('plane3d', [A, B, C], {
fillColor: 'blue'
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
projection: 'central',
xPlaneRear: {fillOpacity: 0.2},
yPlaneRear: {fillOpacity: 0.2},
zPlaneRear: {fillOpacity: 0.2}
}
);

var A = view.create('point3d', [-2, 0, 1], {size: 2});

// Infinite Plane by two directions,
// range1 = range2 = [-Infinity, Infinity]
var plane1 = view.create('plane3d', [A, [1, 0, 0], [0, 1, 0]], {
fillColor: 'blue',
});

// Infinite Plane by three points,
var plane2 = view.create('plane3d', [A, [1, 0, 0], [0, 1, 0]], {
threePoints: true,
fillColor: 'red',
point2: {visible: true},
point3: {visible: true}
});

```

```

Attribute Detail

{[../symbols/Mesh3D.html](../symbols/Mesh3D.html)Mesh3D}
**mesh3d**

Optional 3D mesh of a finite plane.
It is not available if the plane is infinite (at initialization time) in any direction.

*Defined in: * [../symbols/src/src_options3d.js.html](../symbols/src/src_options3d.js.html)options3d.js.

Default Value:

see [../symbols/Mesh3D.html](../symbols/Mesh3D.html)Mesh3D

{[../symbols/Point3D.html](../symbols/Point3D.html)Point3D}
**point**

Attributes of the defining point in case the plane is defined by [point, direction1, direction2, [range1, [range2]]].

*Defined in: * [../symbols/src/src_options3d.js.html](../symbols/src/src_options3d.js.html)options3d.js.

Default Value:

visible: false, name: "", fixed: true
```

{[../symbols/Point3D.html](../symbols/Point3D.html)Point3D}
**point1**

Attributes of the first point in case the plane is defined by [point, point, point].

*Defined in: * [../symbols/src/src_options3d.js.html](../symbols/src/src_options3d.js.html)options3d.js.

Default Value:

visible: false, name: ""
```

{[../symbols/Point3D.html](../symbols/Point3D.html)Point3D}
**point2**

Attributes of the second point in case the plane is defined by [point, point, point].

*Defined in: * [../symbols/src/src_options3d.js.html](../symbols/src/src_options3d.js.html)options3d.js.

Default Value:

visible: false, name: ""
```

{[../symbols/Point3D.html](../symbols/Point3D.html)Point3D}
**point3**

Attributes of the third point in case the plane is defined by [point, point, point].

*Defined in: * [../symbols/src/src_options3d.js.html](../symbols/src/src_options3d.js.html)options3d.js.

Default Value:

visible: false, name: ""
```

{Boolean}
**threePoints**

If the second parameter and the third parameter are given as arrays or functions and threePoints:true
then the second and third parameter are interpreted as point coordinates and not as directions, i.e.
the plane is defined by three points.

*Defined in: * [../symbols/src/src_options3d.js.html](../symbols/src/src_options3d.js.html)options3d.js.

Default Value:

false

Field Detail

<private>

{Array}
**d**

Right hand side of the Hesse normal form.

See:

Plane3D.updateNormal

{Array|Function}
**direction1**

Two linearly independent vectors - together with a point - define the plane. Each of these direction vectors is an
array of numbers or functions (either of length 3 or 4) or function returning array of length 3 or 4.
Homogeneous coordinates of directions have the form [0, x, y, z].

See:

[../symbols/Plane3D.html#.point](../symbols/Plane3D.html#.point)Plane3D.point

[../symbols/Plane3D.html#direction2](../symbols/Plane3D.html#direction2)Plane3D#direction2

{Array|Function}
**direction2**

Two linearly independent vectors - together with a point - define the plane. Each of these direction vectors is an
array of numbers or functions (either of length 3 or 4) or function returning array of length 3 or 4.
Homogeneous coordinates of directions have the form [0, x, y, z].

See:

[../symbols/Plane3D.html#.point](../symbols/Plane3D.html#.point)Plane3D.point

[../symbols/Plane3D.html#direction1](../symbols/Plane3D.html#direction1)Plane3D#direction1

<private>

{Array}
**normal**

Normal vector of the plane. Left hand side of the Hesse normal form.

See:

Plane3D.updateNormal

<static>

{[../symbols/JXG.Point3D.html](../symbols/JXG.Point3D.html)JXG.Point3D}
Plane3D.**point**

3D point which - together with two direction vectors - defines the plane.

See:

[../symbols/Plane3D.html#direction1](../symbols/Plane3D.html#direction1)Plane3D#direction1

[../symbols/Plane3D.html#direction2](../symbols/Plane3D.html#direction2)Plane3D#direction2

**range_u**

Range [r1, r2] of direction1. The 3D line goes from (point + r1 * direction1) to (point + r2 * direction1)

Default Value:

[-Infinity, Infinity]

**range_v**

Range [r1, r2] of direction2. The 3D line goes from (point + r1 * direction2) to (point + r2 * direction2)

Default Value:

[-Infinity, Infinity]

<private>

{Array}
**vec1**

Spanning vector 1 of the 3D plane. Contains the evaluated coordinates from direction1 and range1.
and is of length 4, the first entry being 0, i.e. homogenous coordinates.

See:

[../symbols/Plane3D.html#updateCoords](../symbols/Plane3D.html#updateCoords)Plane3D#updateCoords

<private>

{Array}
**vec2**

Spanning vector 2 of the 3D plane. Contains the evaluated coordinates from [../symbols/Plane3D.html#direction2](../symbols/Plane3D.html#direction2)Plane3D#direction2 and Plane3D#range2
and is of length 4, the first entry being 0, i.e. homogenous coordinates.

See:

[../symbols/Plane3D.html#updateCoords](../symbols/Plane3D.html#updateCoords)Plane3D#updateCoords

Method Detail

**F**(u, v)

Get coordinate array [x, y, z] of a point on the plane for parameters (u, v).

Parameters:

{Number} **u**

{Number} **v**

Returns:

Array of length 3.

<private>

{Object}
**updateCoords**()

Update the arrays JXG.Plane3D#vec1 and JXG.Plane3D#vec1 containing the homogeneous coords of the spanning vectors.

Returns:

{Object} Reference to Plane3D object

<private>

{Object}
**updateNormal**()

Update the Hesse normal form of the plane, i.e. update normal vector and right hand side.
Updates also vec1 and vec2.

Returns:

{Object} Reference to the Plane3D object

Examples:

plane.updateNormal();
```

**X**(u, v)

Get x-coordinate of a point on the plane for parameters (u, v).

Parameters:

{Number} **u**

{Number} **v**

Returns:

Number

**Y**(u, v)

Get y-coordinate of a point on the plane for parameters (u, v).

Parameters:

{Number} **u**

{Number} **v**

Returns:

Number

**Z**(u, v)

Get z-coordinate of a point on the plane for parameters (u, v).

Parameters:

{Number} **u**

{Number} **v**

Returns:

Number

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