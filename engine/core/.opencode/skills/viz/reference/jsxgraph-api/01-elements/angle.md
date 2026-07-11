#

Element Angle

**[../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement**
↳ **[../symbols/JXG.Curve.html](../symbols/JXG.Curve.html)JXG.Curve**
↳ **[../symbols/Sector.html](../symbols/Sector.html)Sector**
↳ **Angle**

Angle sector defined by three points or two lines.
Visually it is just a [../symbols/Sector.html](../symbols/Sector.html)Sector
element with a radius not defined by the parent elements but by an attribute radius. As opposed to the sector,
an angle has two angle points and no radius point.
Sector is displayed if type=="sector".
If type=="square", instead of a sector a parallelogram is displayed.
In case of type=="auto", a square is displayed if the angle is near orthogonal. The precision
to decide if an angle is orthogonal is determined by the attribute
[../symbols/Angle.html#orthoSensitivity](../symbols/Angle.html#orthoSensitivity)Angle#orthoSensitivity.

If no name is provided the angle label is automatically set to a lower greek letter. If no label should be displayed use
the attribute withLabel:false or set the name attribute to the empty string.

*Defined in: * [../symbols/src/src_element_sector.js.html](../symbols/src/src_element_sector.js.html)sector.js.

Extends
[../symbols/Sector.html](../symbols/Sector.html)Sector.

Element Summary

Constructor Attributes
Constructor Name and Description

**[../symbols/Angle.html#constructor](../symbols/Angle.html#constructor)Angle**

Attributes Summary

Field Attributes
Field Name and Description

**[../symbols/Angle.html#arc](../symbols/Angle.html#arc)arc**

Attributes for sub-element arc.

**[../symbols/Angle.html#dot](../symbols/Angle.html#dot)dot**

Attributes of the dot point marking right angles.

**[../symbols/Angle.html#orthoSensitivity](../symbols/Angle.html#orthoSensitivity)orthoSensitivity**

Sensitivity (in degrees) to declare an angle as right angle.

**[../symbols/Angle.html#orthoType](../symbols/Angle.html#orthoType)orthoType**

Display type of the angle field in case of a right angle.

**[../symbols/Angle.html#pointsquare](../symbols/Angle.html#pointsquare)pointsquare**

**[../symbols/Angle.html#radius](../symbols/Angle.html#radius)radius**

Radius of the sector, displaying the angle.

**[../symbols/Angle.html#radiuspoint](../symbols/Angle.html#radiuspoint)radiuspoint**

**[../symbols/Angle.html#type](../symbols/Angle.html#type)type**

Display type of the angle field.

Field Summary

Field Attributes
Field Name and Description

**[../symbols/Angle.html#point](../symbols/Angle.html#point)point**

The point defining the radius of the angle element.

Method Summary

Method Attributes
Method Name and Description

**[../symbols/Angle.html#free](../symbols/Angle.html#free)free**()

Frees an angle from a prescribed value.

**[../symbols/Angle.html#setAngle](../symbols/Angle.html#setAngle)setAngle**(val)

Set an angle to a prescribed value given in radians.

**[../symbols/Angle.html#Value](../symbols/Angle.html#Value)Value**(unit)

Returns the value of the angle.

Methods borrowed from class [../symbols/Sector.html](../symbols/Sector.html)Sector: [../symbols/Sector.html#Area](../symbols/Sector.html#Area)Area, [../symbols/Sector.html#autoRadius](../symbols/Sector.html#autoRadius)autoRadius, [../symbols/Sector.html#hasPointSector](../symbols/Sector.html#hasPointSector)hasPointSector, [../symbols/Sector.html#L](../symbols/Sector.html#L)L, [../symbols/Sector.html#Perimeter](../symbols/Sector.html#Perimeter)Perimeter, [../symbols/Sector.html#Radius](../symbols/Sector.html#Radius)Radius, [../symbols/Sector.html#setPositionDirectly](../symbols/Sector.html#setPositionDirectly)setPositionDirectly, [../symbols/Sector.html#setRadius](../symbols/Sector.html#setRadius)setRadius
Methods borrowed from class [../symbols/JXG.Curve.html](../symbols/JXG.Curve.html)JXG.Curve: [../symbols/JXG.Curve.html#addTransform](../symbols/JXG.Curve.html#addTransform)addTransform, [../symbols/JXG.Curve.html#allocatePoints](../symbols/JXG.Curve.html#allocatePoints)allocatePoints, [../symbols/JXG.Curve.html#Ft](../symbols/JXG.Curve.html#Ft)Ft, [../symbols/JXG.Curve.html#generateTerm](../symbols/JXG.Curve.html#generateTerm)generateTerm, [../symbols/JXG.Curve.html#getLabelPosition](../symbols/JXG.Curve.html#getLabelPosition)getLabelPosition, [../symbols/JXG.Curve.html#getTransformationSource](../symbols/JXG.Curve.html#getTransformationSource)getTransformationSource, [../symbols/JXG.Curve.html#hasPoint](../symbols/JXG.Curve.html#hasPoint)hasPoint, [../symbols/JXG.Curve.html#interpolationFunctionFromArray](../symbols/JXG.Curve.html#interpolationFunctionFromArray)interpolationFunctionFromArray, [../symbols/JXG.Curve.html#maxX](../symbols/JXG.Curve.html#maxX)maxX, [../symbols/JXG.Curve.html#minX](../symbols/JXG.Curve.html#minX)minX, [../symbols/JXG.Curve.html#moveTo](../symbols/JXG.Curve.html#moveTo)moveTo, [../symbols/JXG.Curve.html#notifyParents](../symbols/JXG.Curve.html#notifyParents)notifyParents, [../symbols/JXG.Curve.html#update](../symbols/JXG.Curve.html#update)update, [../symbols/JXG.Curve.html#updateCurve](../symbols/JXG.Curve.html#updateCurve)updateCurve, [../symbols/JXG.Curve.html#updateDataArray](../symbols/JXG.Curve.html#updateDataArray)updateDataArray, [../symbols/JXG.Curve.html#updateRenderer](../symbols/JXG.Curve.html#updateRenderer)updateRenderer, [../symbols/JXG.Curve.html#updateTransform](../symbols/JXG.Curve.html#updateTransform)updateTransform, [../symbols/JXG.Curve.html#X](../symbols/JXG.Curve.html#X)X, [../symbols/JXG.Curve.html#Y](../symbols/JXG.Curve.html#Y)Y, [../symbols/JXG.Curve.html#Z](../symbols/JXG.Curve.html#Z)Z
Methods borrowed from class [../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement: [../symbols/JXG.GeometryElement.html#_set](../symbols/JXG.GeometryElement.html#_set)_set, [../symbols/JXG.GeometryElement.html#addChild](../symbols/JXG.GeometryElement.html#addChild)addChild, [../symbols/JXG.GeometryElement.html#addDescendants](../symbols/JXG.GeometryElement.html#addDescendants)addDescendants, [../symbols/JXG.GeometryElement.html#addParents](../symbols/JXG.GeometryElement.html#addParents)addParents, [../symbols/JXG.GeometryElement.html#addParentsFromJCFunctions](../symbols/JXG.GeometryElement.html#addParentsFromJCFunctions)addParentsFromJCFunctions, [../symbols/JXG.GeometryElement.html#addRotation](../symbols/JXG.GeometryElement.html#addRotation)addRotation, [../symbols/JXG.GeometryElement.html#addTicks](../symbols/JXG.GeometryElement.html#addTicks)addTicks, [../symbols/JXG.GeometryElement.html#animate](../symbols/JXG.GeometryElement.html#animate)animate, [../symbols/JXG.GeometryElement.html#bounds](../symbols/JXG.GeometryElement.html#bounds)bounds, [../symbols/JXG.GeometryElement.html#clearTrace](../symbols/JXG.GeometryElement.html#clearTrace)clearTrace, [../symbols/JXG.GeometryElement.html#cloneToBackground](../symbols/JXG.GeometryElement.html#cloneToBackground)cloneToBackground, [../symbols/JXG.GeometryElement.html#countChildren](../symbols/JXG.GeometryElement.html#countChildren)countChildren, [../symbols/JXG.GeometryElement.html#createGradient](../symbols/JXG.GeometryElement.html#createGradient)createGradient, [../symbols/JXG.GeometryElement.html#createLabel](../symbols/JXG.GeometryElement.html#createLabel)createLabel, [../symbols/JXG.GeometryElement.html#draggable](../symbols/JXG.GeometryElement.html#draggable)draggable, [../symbols/JXG.GeometryElement.html#eval](../symbols/JXG.GeometryElement.html#eval)eval, [../symbols/JXG.GeometryElement.html#evalVisProp](../symbols/JXG.GeometryElement.html#evalVisProp)evalVisProp, [../symbols/JXG.GeometryElement.html#formatNumberLocale](../symbols/JXG.GeometryElement.html#formatNumberLocale)formatNumberLocale, [../symbols/JXG.GeometryElement.html#fullUpdate](../symbols/JXG.GeometryElement.html#fullUpdate)fullUpdate, [../symbols/JXG.GeometryElement.html#generatePolynomial](../symbols/JXG.GeometryElement.html#generatePolynomial)generatePolynomial, [../symbols/JXG.GeometryElement.html#getAttribute](../symbols/JXG.GeometryElement.html#getAttribute)getAttribute, [../symbols/JXG.GeometryElement.html#getAttributes](../symbols/JXG.GeometryElement.html#getAttributes)getAttributes, [../symbols/JXG.GeometryElement.html#getLabelAnchor](../symbols/JXG.GeometryElement.html#getLabelAnchor)getLabelAnchor, [../symbols/JXG.GeometryElement.html#getName](../symbols/JXG.GeometryElement.html#getName)getName, [../symbols/JXG.GeometryElement.html#getParents](../symbols/JXG.GeometryElement.html#getParents)getParents, [../symbols/JXG.GeometryElement.html#getProperty](../symbols/JXG.GeometryElement.html#getProperty)getProperty, [../symbols/JXG.GeometryElement.html#getSnapSizes](../symbols/JXG.GeometryElement.html#getSnapSizes)getSnapSizes, [../symbols/JXG.GeometryElement.html#getTextAnchor](../symbols/JXG.GeometryElement.html#getTextAnchor)getTextAnchor, [../symbols/JXG.GeometryElement.html#getType](../symbols/JXG.GeometryElement.html#getType)getType, [../symbols/JXG.GeometryElement.html#handleSnapToGrid](../symbols/JXG.GeometryElement.html#handleSnapToGrid)handleSnapToGrid, [../symbols/JXG.GeometryElement.html#hide](../symbols/JXG.GeometryElement.html#hide)hide, [../symbols/JXG.GeometryElement.html#hideElement](../symbols/JXG.GeometryElement.html#hideElement)hideElement, [../symbols/JXG.GeometryElement.html#noHighlight](../symbols/JXG.GeometryElement.html#noHighlight)noHighlight, [../symbols/JXG.GeometryElement.html#normalize](../symbols/JXG.GeometryElement.html#normalize)normalize, [../symbols/JXG.GeometryElement.html#prepareUpdate](../symbols/JXG.GeometryElement.html#prepareUpdate)prepareUpdate, [../symbols/JXG.GeometryElement.html#remove](../symbols/JXG.GeometryElement.html#remove)remove, [../symbols/JXG.GeometryElement.html#removeAllTicks](../symbols/JXG.GeometryElement.html#removeAllTicks)removeAllTicks, [../symbols/JXG.GeometryElement.html#removeChild](../symbols/JXG.GeometryElement.html#removeChild)removeChild, [../symbols/JXG.GeometryElement.html#removeDescendants](../symbols/JXG.GeometryElement.html#removeDescendants)removeDescendants, [../symbols/JXG.GeometryElement.html#removeTicks](../symbols/JXG.GeometryElement.html#removeTicks)removeTicks, [../symbols/JXG.GeometryElement.html#resolveShortcuts](../symbols/JXG.GeometryElement.html#resolveShortcuts)resolveShortcuts, [../symbols/JXG.GeometryElement.html#setArrow](../symbols/JXG.GeometryElement.html#setArrow)setArrow, [../symbols/JXG.GeometryElement.html#setAttribute](../symbols/JXG.GeometryElement.html#setAttribute)setAttribute, [../symbols/JXG.GeometryElement.html#setDash](../symbols/JXG.GeometryElement.html#setDash)setDash, [../symbols/JXG.GeometryElement.html#setDisplayRendNode](../symbols/JXG.GeometryElement.html#setDisplayRendNode)setDisplayRendNode, [../symbols/JXG.GeometryElement.html#setLabel](../symbols/JXG.GeometryElement.html#setLabel)setLabel, [../symbols/JXG.GeometryElement.html#setLabelText](../symbols/JXG.GeometryElement.html#setLabelText)setLabelText, [../symbols/JXG.GeometryElement.html#setName](../symbols/JXG.GeometryElement.html#setName)setName, [../symbols/JXG.GeometryElement.html#setParents](../symbols/JXG.GeometryElement.html#setParents)setParents, [../symbols/JXG.GeometryElement.html#setPosition](../symbols/JXG.GeometryElement.html#setPosition)setPosition, [../symbols/JXG.GeometryElement.html#setProperty](../symbols/JXG.GeometryElement.html#setProperty)setProperty, [../symbols/JXG.GeometryElement.html#show](../symbols/JXG.GeometryElement.html#show)show, [../symbols/JXG.GeometryElement.html#showElement](../symbols/JXG.GeometryElement.html#showElement)showElement, [../symbols/JXG.GeometryElement.html#snapToPoints](../symbols/JXG.GeometryElement.html#snapToPoints)snapToPoints, [../symbols/JXG.GeometryElement.html#updateVisibility](../symbols/JXG.GeometryElement.html#updateVisibility)updateVisibility, [../symbols/JXG.GeometryElement.html#useLocale](../symbols/JXG.GeometryElement.html#useLocale)useLocale

Events borrowed from class [../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement: [../symbols/JXG.GeometryElement.html#event:attribute](../symbols/JXG.GeometryElement.html#event:attribute)attribute, [../symbols/JXG.GeometryElement.html#event:attribute:key](../symbols/JXG.GeometryElement.html#event:attribute:key)attribute:key, [../symbols/JXG.GeometryElement.html#event:down](../symbols/JXG.GeometryElement.html#event:down)down, [../symbols/JXG.GeometryElement.html#event:drag](../symbols/JXG.GeometryElement.html#event:drag)drag, [../symbols/JXG.GeometryElement.html#event:keydrag](../symbols/JXG.GeometryElement.html#event:keydrag)keydrag, [../symbols/JXG.GeometryElement.html#event:mousedown](../symbols/JXG.GeometryElement.html#event:mousedown)mousedown, [../symbols/JXG.GeometryElement.html#event:mousedrag](../symbols/JXG.GeometryElement.html#event:mousedrag)mousedrag, [../symbols/JXG.GeometryElement.html#event:mousemove](../symbols/JXG.GeometryElement.html#event:mousemove)mousemove, [../symbols/JXG.GeometryElement.html#event:mouseout](../symbols/JXG.GeometryElement.html#event:mouseout)mouseout, [../symbols/JXG.GeometryElement.html#event:mouseover](../symbols/JXG.GeometryElement.html#event:mouseover)mouseover, [../symbols/JXG.GeometryElement.html#event:mouseup](../symbols/JXG.GeometryElement.html#event:mouseup)mouseup, [../symbols/JXG.GeometryElement.html#event:move](../symbols/JXG.GeometryElement.html#event:move)move, [../symbols/JXG.GeometryElement.html#event:out](../symbols/JXG.GeometryElement.html#event:out)out, [../symbols/JXG.GeometryElement.html#event:over](../symbols/JXG.GeometryElement.html#event:over)over, [../symbols/JXG.GeometryElement.html#event:pendown](../symbols/JXG.GeometryElement.html#event:pendown)pendown, [../symbols/JXG.GeometryElement.html#event:pendrag](../symbols/JXG.GeometryElement.html#event:pendrag)pendrag, [../symbols/JXG.GeometryElement.html#event:penup](../symbols/JXG.GeometryElement.html#event:penup)penup, [../symbols/JXG.GeometryElement.html#event:touchdown](../symbols/JXG.GeometryElement.html#event:touchdown)touchdown, [../symbols/JXG.GeometryElement.html#event:touchdrag](../symbols/JXG.GeometryElement.html#event:touchdrag)touchdrag, [../symbols/JXG.GeometryElement.html#event:touchup](../symbols/JXG.GeometryElement.html#event:touchup)touchup, [../symbols/JXG.GeometryElement.html#event:up](../symbols/JXG.GeometryElement.html#event:up)up

Element Detail

**Angle**

This element has no direct constructor. To create an instance of this element you have to call [../symbols/JXG.Board.html#create](../symbols/JXG.Board.html#create)JXG.Board#create
with type "angle".

Possible parent array combinations are:

{[../symbols/JXG.Point.html](../symbols/JXG.Point.html)JXG.Point} **p1**
{[../symbols/JXG.Point.html](../symbols/JXG.Point.html)JXG.Point} **p2**
{[../symbols/JXG.Point.html](../symbols/JXG.Point.html)JXG.Point} **p1**

An angle is always drawn counterclockwise from p1 to
p3 around p2.

Second possibility of input parameters are:

line2, coords1 or direction1, coords2 or direction2, radius The angle is defined by two lines.
The two legs which define the angle are given by two coordinate arrays.
The points given by these coordinate arrays are projected initially (i.e. only once) onto the two lines.
The other possibility is to supply directions (+/- 1).

Throws:

{Error}  ****

If the element cannot be constructed with the given parent objects an exception is thrown.
First possibility of input parameters are:

Examples:

// Create an angle out of three free points
var p1 = board.create('point', [5.0, 3.0]),
p2 = board.create('point', [1.0, 0.5]),
p3 = board.create('point', [1.5, 5.0]),

a = board.create('angle', [p1, p2, p3]),
t = board.create('text', [4, 4, function() { return JXG.toFixed(a.Value(), 2); }]);

```

```

// Create an angle out of two lines and two directions
var p1 = board.create('point', [-1, 4]),
p2 = board.create('point', [4, 1]),
q1 = board.create('point', [-2, -3]),
q2 = board.create('point', [4,3]),

li1 = board.create('line', [p1,p2], {strokeColor:'black', lastArrow:true}),
li2 = board.create('line', [q1,q2], {lastArrow:true}),

a1 = board.create('angle', [li1, li2, [5.5, 0], [4, 3]], { radius:1 }),
a2 = board.create('angle', [li1, li2, 1, -1], { radius:2 });

```

```

// Display the angle value instead of the name
var p1 = board.create('point', [0,2]);
var p2 = board.create('point', [0,0]);
var p3 = board.create('point', [-2,0.2]);

var a = board.create('angle', [p1, p2, p3], {
radius: 1,
name: function() {
return JXG.Math.Geometry.trueAngle(p1, p2, p3).toFixed(1) + '°';
}});

```

```

// Apply a transformation to an angle.
var t = board.create('transform', [2, 1.5], {type: 'scale'});
var an1 = board.create('angle', [[-4,3.9], [-3, 4], [-3, 3]]);
var an2 = board.create('curve', [an1, t]);

```

```

Attribute Detail

{[../symbols/Arc.html](../symbols/Arc.html)Arc}
**arc**

Attributes for sub-element arc. In general, the arc will run through the first point and
thus will not have the same radius as the angle sector.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

Default Value:

'{visible:false}'

{Object}
**dot**

Attributes of the dot point marking right angles.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

Default Value:

{face: 'o', size: 2}

{Number}
**orthoSensitivity**

Sensitivity (in degrees) to declare an angle as right angle.
If the angle measure is inside this distance from a rigth angle, the orthoType
of the angle is used for display.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/Angle.html#orthoType](../symbols/Angle.html#orthoType)Angle#orthoType

Default Value:

1.0

{String}
**orthoType**

Display type of the angle field in case of a right angle. Possible values are
'sector' or 'sectordot' or 'square' or 'none'.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/Angle.html#orthoSensitivity](../symbols/Angle.html#orthoSensitivity)Angle#orthoSensitivity

Default Value:

square

{Object}
**pointsquare**

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

**radius**

Radius of the sector, displaying the angle.
The radius can be given as number (in user coordinates)
or as string 'auto'. In the latter case, the angle
is set to an value between 20 and 50 px.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

Default Value:

'auto'

{Object}
**radiuspoint**

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

{String}
**type**

Display type of the angle field. Possible values are
'sector' or 'sectordot' or 'square' or 'none'.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

Default Value:

'sector'

Field Detail

{[../symbols/JXG.Point.html](../symbols/JXG.Point.html)JXG.Point}
**point**

The point defining the radius of the angle element.
Alias for Sector#radiuspoint.

Method Detail

{Object}
**free**()

Frees an angle from a prescribed value. This is only relevant if the angle size has been set by
"setAngle()" previously. The anglepoint is set to a free point.

Returns:

{Object} Pointer to the angle element..

See:

[../symbols/Angle.html#setAngle](../symbols/Angle.html#setAngle)Angle#setAngle

{Object}
**setAngle**(val)

Set an angle to a prescribed value given in radians.
This is only possible if the third point of the angle, i.e.
the anglepoint is a free point.
Removing the constraint again is done by calling "angle.free()".

Changing the angle requires to call the method "free()":

angle.setAngle(Math.PI / 6);
// ...
angle.free().setAngle(Math.PI / 4);

```

Parameters:

{Number|Function} **val**

Number or Function which returns the size of the angle in Radians

Returns:

{Object} Pointer to the angle element..

See:

[../symbols/Angle.html#free](../symbols/Angle.html#free)Angle#free

Examples:

var p1, p2, p3, c, a, s;

p1 = board.create('point',[0,0]);
p2 = board.create('point',[5,0]);
p3 = board.create('point',[0,5]);

c1 = board.create('circle',[p1, p2]);

a = board.create('angle',[p2, p1, p3], {radius:3});

a.setAngle(function() {
return Math.PI / 3;
});
board.update();

```

```

var p1, p2, p3, c, a, s;

p1 = board.create('point',[0,0]);
p2 = board.create('point',[5,0]);
p3 = board.create('point',[0,5]);

c1 = board.create('circle',[p1, p2]);

a = board.create('angle',[p2, p1, p3], {radius:3});
s = board.create('slider',[[-2,1], [2,1], [0, Math.PI*0.5, 2*Math.PI]]);

a.setAngle(function() {
return s.Value();
});
board.update();

```

```

{Number}
**Value**(unit)

Returns the value of the angle.

Parameters:

{String} **unit**
*Optional, Default: 'length'*

Unit of the returned values. Possible units are

-  'radians' (default): angle value in radians

-  'degrees': angle value in degrees

-  'semicircle': angle value in radians as a multiple of &pi;, e.g. if the angle is 1.5&pi;, 1.5 will be returned.

-  'circle': angle value in radians as a multiple of 2&pi;

-  'length': length of the arc line of the angle

It is sufficient to supply the first three characters of the unit, e.g. 'len'.

Returns:

{Number} angle value in various units.

See:

[../symbols/Sector.html#L](../symbols/Sector.html#L)Sector#L

[../symbols/Arc.html#Value](../symbols/Arc.html#Value)Arc#Value

Examples:

var A, B, C, ang,
r = 0.5;
A = board.create("point", [3, 0]);
B = board.create("point", [0, 0]);
C = board.create("point", [2, 2]);
ang = board.create("angle", [A, B, C], {radius: r});

console.log(ang.Value());
// Output Math.PI * 0.25

console.log(ang.Value('radian'));
// Output Math.PI * 0.25

console.log(ang.Value('degree');
// Output 45

console.log(ang.Value('semicircle'));
// Output 0.25

console.log(ang.Value('circle'));
// Output 0.125

console.log(ang.Value('length'));
// Output r * Math.PI * 0.25

console.log(ang.L());
// Output r * Math.PI * 0.25
```

Attributes borrowed from other Elements

Attributes borrowed from class [../symbols/Sector.html](../symbols/Sector.html)Sector: [../symbols/Sector.html#anglePoint](../symbols/Sector.html#anglePoint)anglePoint, [../symbols/Sector.html#center](../symbols/Sector.html#center)center, [../symbols/Sector.html#label](../symbols/Sector.html#label)label, [../symbols/Sector.html#radiusPoint](../symbols/Sector.html#radiusPoint)radiusPoint, [../symbols/Sector.html#selection](../symbols/Sector.html#selection)selection
Attributes borrowed from class [../symbols/JXG.Curve.html](../symbols/JXG.Curve.html)JXG.Curve: [../symbols/JXG.Curve.html#lineCap](../symbols/JXG.Curve.html#lineCap)lineCap
Attributes borrowed from class [../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement: [../symbols/JXG.GeometryElement.html#aria](../symbols/JXG.GeometryElement.html#aria)aria, [../symbols/JXG.GeometryElement.html#cssClass](../symbols/JXG.GeometryElement.html#cssClass)cssClass, [../symbols/JXG.GeometryElement.html#dash](../symbols/JXG.GeometryElement.html#dash)dash, [../symbols/JXG.GeometryElement.html#dashScale](../symbols/JXG.GeometryElement.html#dashScale)dashScale, [../symbols/JXG.GeometryElement.html#draft](../symbols/JXG.GeometryElement.html#draft)draft, [../symbols/JXG.GeometryElement.html#dragToTopOfLayer](../symbols/JXG.GeometryElement.html#dragToTopOfLayer)dragToTopOfLayer, [../symbols/JXG.GeometryElement.html#element3D](../symbols/JXG.GeometryElement.html#element3D)element3D, [../symbols/JXG.GeometryElement.html#fillColor](../symbols/JXG.GeometryElement.html#fillColor)fillColor, [../symbols/JXG.GeometryElement.html#fillOpacity](../symbols/JXG.GeometryElement.html#fillOpacity)fillOpacity, [../symbols/JXG.GeometryElement.html#fixed](../symbols/JXG.GeometryElement.html#fixed)fixed, [../symbols/JXG.GeometryElement.html#frozen](../symbols/JXG.GeometryElement.html#frozen)frozen, [../symbols/JXG.GeometryElement.html#gradient](../symbols/JXG.GeometryElement.html#gradient)gradient, [../symbols/JXG.GeometryElement.html#gradientAngle](../symbols/JXG.GeometryElement.html#gradientAngle)gradientAngle, [../symbols/JXG.GeometryElement.html#gradientCX](../symbols/JXG.GeometryElement.html#gradientCX)gradientCX, [../symbols/JXG.GeometryElement.html#gradientCY](../symbols/JXG.GeometryElement.html#gradientCY)gradientCY, [../symbols/JXG.GeometryElement.html#gradientEndOffset](../symbols/JXG.GeometryElement.html#gradientEndOffset)gradientEndOffset, [../symbols/JXG.GeometryElement.html#gradientFR](../symbols/JXG.GeometryElement.html#gradientFR)gradientFR, [../symbols/JXG.GeometryElement.html#gradientFX](../symbols/JXG.GeometryElement.html#gradientFX)gradientFX, [../symbols/JXG.GeometryElement.html#gradientFY](../symbols/JXG.GeometryElement.html#gradientFY)gradientFY, [../symbols/JXG.GeometryElement.html#gradientR](../symbols/JXG.GeometryElement.html#gradientR)gradientR, [../symbols/JXG.GeometryElement.html#gradientSecondColor](../symbols/JXG.GeometryElement.html#gradientSecondColor)gradientSecondColor, [../symbols/JXG.GeometryElement.html#gradientSecondOpacity](../symbols/JXG.GeometryElement.html#gradientSecondOpacity)gradientSecondOpacity, [../symbols/JXG.GeometryElement.html#gradientStartOffset](../symbols/JXG.GeometryElement.html#gradientStartOffset)gradientStartOffset, [../symbols/JXG.GeometryElement.html#highlight](../symbols/JXG.GeometryElement.html#highlight)highlight, [../symbols/JXG.GeometryElement.html#highlightCssClass](../symbols/JXG.GeometryElement.html#highlightCssClass)highlightCssClass, [../symbols/JXG.GeometryElement.html#highlightFillColor](../symbols/JXG.GeometryElement.html#highlightFillColor)highlightFillColor, [../symbols/JXG.GeometryElement.html#highlightFillOpacity](../symbols/JXG.GeometryElement.html#highlightFillOpacity)highlightFillOpacity, [../symbols/JXG.GeometryElement.html#highlightStrokeColor](../symbols/JXG.GeometryElement.html#highlightStrokeColor)highlightStrokeColor, [../symbols/JXG.GeometryElement.html#highlightStrokeOpacity](../symbols/JXG.GeometryElement.html#highlightStrokeOpacity)highlightStrokeOpacity, [../symbols/JXG.GeometryElement.html#highlightStrokeWidth](../symbols/JXG.GeometryElement.html#highlightStrokeWidth)highlightStrokeWidth, [../symbols/JXG.GeometryElement.html#ignoreForLabelAutoposition](../symbols/JXG.GeometryElement.html#ignoreForLabelAutoposition)ignoreForLabelAutoposition, [../symbols/JXG.GeometryElement.html#isLabel](../symbols/JXG.GeometryElement.html#isLabel)isLabel, [../symbols/JXG.GeometryElement.html#layer](../symbols/JXG.GeometryElement.html#layer)layer, [../symbols/JXG.GeometryElement.html#needsRegularUpdate](../symbols/JXG.GeometryElement.html#needsRegularUpdate)needsRegularUpdate, [../symbols/JXG.GeometryElement.html#nonnegativeOnly](../symbols/JXG.GeometryElement.html#nonnegativeOnly)nonnegativeOnly, [../symbols/JXG.GeometryElement.html#precision](../symbols/JXG.GeometryElement.html#precision)precision, [../symbols/JXG.GeometryElement.html#priv](../symbols/JXG.GeometryElement.html#priv)priv, [../symbols/JXG.GeometryElement.html#rotatable](../symbols/JXG.GeometryElement.html#rotatable)rotatable, [../symbols/JXG.GeometryElement.html#scalable](../symbols/JXG.GeometryElement.html#scalable)scalable, [../symbols/JXG.GeometryElement.html#shadow](../symbols/JXG.GeometryElement.html#shadow)shadow, [../symbols/JXG.GeometryElement.html#snapToGrid](../symbols/JXG.GeometryElement.html#snapToGrid)snapToGrid, [../symbols/JXG.GeometryElement.html#strokeColor](../symbols/JXG.GeometryElement.html#strokeColor)strokeColor, [../symbols/JXG.GeometryElement.html#strokeOpacity](../symbols/JXG.GeometryElement.html#strokeOpacity)strokeOpacity, [../symbols/JXG.GeometryElement.html#strokeWidth](../symbols/JXG.GeometryElement.html#strokeWidth)strokeWidth, [../symbols/JXG.GeometryElement.html#tabindex](../symbols/JXG.GeometryElement.html#tabindex)tabindex, [../symbols/JXG.GeometryElement.html#trace](../symbols/JXG.GeometryElement.html#trace)trace, [../symbols/JXG.GeometryElement.html#traceAttributes](../symbols/JXG.GeometryElement.html#traceAttributes)traceAttributes, [../symbols/JXG.GeometryElement.html#transitionDuration](../symbols/JXG.GeometryElement.html#transitionDuration)transitionDuration, [../symbols/JXG.GeometryElement.html#transitionProperties](../symbols/JXG.GeometryElement.html#transitionProperties)transitionProperties, [../symbols/JXG.GeometryElement.html#visible](../symbols/JXG.GeometryElement.html#visible)visible, [../symbols/JXG.GeometryElement.html#withLabel](../symbols/JXG.GeometryElement.html#withLabel)withLabel

Fields borrowed from other Elements

Fields borrowed from class [../symbols/Sector.html](../symbols/Sector.html)Sector: [../symbols/Sector.html#point1](../symbols/Sector.html#point1)point1, [../symbols/Sector.html#point2](../symbols/Sector.html#point2)point2, [../symbols/Sector.html#point3](../symbols/Sector.html#point3)point3, [../symbols/Sector.html#point4](../symbols/Sector.html#point4)point4
Fields borrowed from class [../symbols/JXG.Curve.html](../symbols/JXG.Curve.html)JXG.Curve: [../symbols/JXG.Curve.html#dataX](../symbols/JXG.Curve.html#dataX)dataX, [../symbols/JXG.Curve.html#dataY](../symbols/JXG.Curve.html#dataY)dataY, [../symbols/JXG.Curve.html#numberPoints](../symbols/JXG.Curve.html#numberPoints)numberPoints, [../symbols/JXG.Curve.html#qdt](../symbols/JXG.Curve.html#qdt)qdt, [../symbols/JXG.Curve.html#ticks](../symbols/JXG.Curve.html#ticks)ticks
Fields borrowed from class [../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement: [../symbols/JXG.GeometryElement.html#_org_type](../symbols/JXG.GeometryElement.html#_org_type)_org_type, [../symbols/JXG.GeometryElement.html#_pos](../symbols/JXG.GeometryElement.html#_pos)_pos, [../symbols/JXG.GeometryElement.html#ancestors](../symbols/JXG.GeometryElement.html#ancestors)ancestors, [../symbols/JXG.GeometryElement.html#baseElement](../symbols/JXG.GeometryElement.html#baseElement)baseElement, [../symbols/JXG.GeometryElement.html#board](../symbols/JXG.GeometryElement.html#board)board, [../symbols/JXG.GeometryElement.html#childElements](../symbols/JXG.GeometryElement.html#childElements)childElements, [../symbols/JXG.GeometryElement.html#descendants](../symbols/JXG.GeometryElement.html#descendants)descendants, [../symbols/JXG.GeometryElement.html#dump](../symbols/JXG.GeometryElement.html#dump)dump, [../symbols/JXG.GeometryElement.html#elementClass](../symbols/JXG.GeometryElement.html#elementClass)elementClass, [../symbols/JXG.GeometryElement.html#elType](../symbols/JXG.GeometryElement.html#elType)elType, [../symbols/JXG.GeometryElement.html#hasLabel](../symbols/JXG.GeometryElement.html#hasLabel)hasLabel, [../symbols/JXG.GeometryElement.html#highlighted](../symbols/JXG.GeometryElement.html#highlighted)highlighted, [../symbols/JXG.GeometryElement.html#id](../symbols/JXG.GeometryElement.html#id)id, [../symbols/JXG.GeometryElement.html#inherits](../symbols/JXG.GeometryElement.html#inherits)inherits, [../symbols/JXG.GeometryElement.html#isDraggable](../symbols/JXG.GeometryElement.html#isDraggable)isDraggable, [../symbols/JXG.GeometryElement.html#isReal](../symbols/JXG.GeometryElement.html#isReal)isReal, [../symbols/JXG.GeometryElement.html#lastDragTime](../symbols/JXG.GeometryElement.html#lastDragTime)lastDragTime, [../symbols/JXG.GeometryElement.html#methodMap](../symbols/JXG.GeometryElement.html#methodMap)methodMap, [../symbols/JXG.GeometryElement.html#mouseover](../symbols/JXG.GeometryElement.html#mouseover)mouseover, [../symbols/JXG.GeometryElement.html#name](../symbols/JXG.GeometryElement.html#name)name, [../symbols/JXG.GeometryElement.html#needsUpdate](../symbols/JXG.GeometryElement.html#needsUpdate)needsUpdate, [../symbols/JXG.GeometryElement.html#notExistingParents](../symbols/JXG.GeometryElement.html#notExistingParents)notExistingParents, [../symbols/JXG.GeometryElement.html#numTraces](../symbols/JXG.GeometryElement.html#numTraces)numTraces, [../symbols/JXG.GeometryElement.html#parents](../symbols/JXG.GeometryElement.html#parents)parents, [../symbols/JXG.GeometryElement.html#quadraticform](../symbols/JXG.GeometryElement.html#quadraticform)quadraticform, [../symbols/JXG.GeometryElement.html#rendNode](../symbols/JXG.GeometryElement.html#rendNode)rendNode, [../symbols/JXG.GeometryElement.html#stdform](../symbols/JXG.GeometryElement.html#stdform)stdform, [../symbols/JXG.GeometryElement.html#subs](../symbols/JXG.GeometryElement.html#subs)subs, [../symbols/JXG.GeometryElement.html#symbolic](../symbols/JXG.GeometryElement.html#symbolic)symbolic, [../symbols/JXG.GeometryElement.html#traces](../symbols/JXG.GeometryElement.html#traces)traces, [../symbols/JXG.GeometryElement.html#transformations](../symbols/JXG.GeometryElement.html#transformations)transformations, [../symbols/JXG.GeometryElement.html#visProp](../symbols/JXG.GeometryElement.html#visProp)visProp, [../symbols/JXG.GeometryElement.html#visPropCalc](../symbols/JXG.GeometryElement.html#visPropCalc)visPropCalc

Methods borrowed from other Elements

Methods borrowed from class [../symbols/Sector.html](../symbols/Sector.html)Sector: [../symbols/Sector.html#Area](../symbols/Sector.html#Area)Area, [../symbols/Sector.html#autoRadius](../symbols/Sector.html#autoRadius)autoRadius, [../symbols/Sector.html#hasPointSector](../symbols/Sector.html#hasPointSector)hasPointSector, [../symbols/Sector.html#L](../symbols/Sector.html#L)L, [../symbols/Sector.html#Perimeter](../symbols/Sector.html#Perimeter)Perimeter, [../symbols/Sector.html#Radius](../symbols/Sector.html#Radius)Radius, [../symbols/Sector.html#setPositionDirectly](../symbols/Sector.html#setPositionDirectly)setPositionDirectly, [../symbols/Sector.html#setRadius](../symbols/Sector.html#setRadius)setRadius
Methods borrowed from class [../symbols/JXG.Curve.html](../symbols/JXG.Curve.html)JXG.Curve: [../symbols/JXG.Curve.html#addTransform](../symbols/JXG.Curve.html#addTransform)addTransform, [../symbols/JXG.Curve.html#allocatePoints](../symbols/JXG.Curve.html#allocatePoints)allocatePoints, [../symbols/JXG.Curve.html#Ft](../symbols/JXG.Curve.html#Ft)Ft, [../symbols/JXG.Curve.html#generateTerm](../symbols/JXG.Curve.html#generateTerm)generateTerm, [../symbols/JXG.Curve.html#getLabelPosition](../symbols/JXG.Curve.html#getLabelPosition)getLabelPosition, [../symbols/JXG.Curve.html#getTransformationSource](../symbols/JXG.Curve.html#getTransformationSource)getTransformationSource, [../symbols/JXG.Curve.html#hasPoint](../symbols/JXG.Curve.html#hasPoint)hasPoint, [../symbols/JXG.Curve.html#interpolationFunctionFromArray](../symbols/JXG.Curve.html#interpolationFunctionFromArray)interpolationFunctionFromArray, [../symbols/JXG.Curve.html#maxX](../symbols/JXG.Curve.html#maxX)maxX, [../symbols/JXG.Curve.html#minX](../symbols/JXG.Curve.html#minX)minX, [../symbols/JXG.Curve.html#moveTo](../symbols/JXG.Curve.html#moveTo)moveTo, [../symbols/JXG.Curve.html#notifyParents](../symbols/JXG.Curve.html#notifyParents)notifyParents, [../symbols/JXG.Curve.html#update](../symbols/JXG.Curve.html#update)update, [../symbols/JXG.Curve.html#updateCurve](../symbols/JXG.Curve.html#updateCurve)updateCurve, [../symbols/JXG.Curve.html#updateDataArray](../symbols/JXG.Curve.html#updateDataArray)updateDataArray, [../symbols/JXG.Curve.html#updateRenderer](../symbols/JXG.Curve.html#updateRenderer)updateRenderer, [../symbols/JXG.Curve.html#updateTransform](../symbols/JXG.Curve.html#updateTransform)updateTransform, [../symbols/JXG.Curve.html#X](../symbols/JXG.Curve.html#X)X, [../symbols/JXG.Curve.html#Y](../symbols/JXG.Curve.html#Y)Y, [../symbols/JXG.Curve.html#Z](../symbols/JXG.Curve.html#Z)Z
Methods borrowed from class [../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement: [../symbols/JXG.GeometryElement.html#_set](../symbols/JXG.GeometryElement.html#_set)_set, [../symbols/JXG.GeometryElement.html#addChild](../symbols/JXG.GeometryElement.html#addChild)addChild, [../symbols/JXG.GeometryElement.html#addDescendants](../symbols/JXG.GeometryElement.html#addDescendants)addDescendants, [../symbols/JXG.GeometryElement.html#addParents](../symbols/JXG.GeometryElement.html#addParents)addParents, [../symbols/JXG.GeometryElement.html#addParentsFromJCFunctions](../symbols/JXG.GeometryElement.html#addParentsFromJCFunctions)addParentsFromJCFunctions, [../symbols/JXG.GeometryElement.html#addRotation](../symbols/JXG.GeometryElement.html#addRotation)addRotation, [../symbols/JXG.GeometryElement.html#addTicks](../symbols/JXG.GeometryElement.html#addTicks)addTicks, [../symbols/JXG.GeometryElement.html#animate](../symbols/JXG.GeometryElement.html#animate)animate, [../symbols/JXG.GeometryElement.html#bounds](../symbols/JXG.GeometryElement.html#bounds)bounds, [../symbols/JXG.GeometryElement.html#clearTrace](../symbols/JXG.GeometryElement.html#clearTrace)clearTrace, [../symbols/JXG.GeometryElement.html#cloneToBackground](../symbols/JXG.GeometryElement.html#cloneToBackground)cloneToBackground, [../symbols/JXG.GeometryElement.html#countChildren](../symbols/JXG.GeometryElement.html#countChildren)countChildren, [../symbols/JXG.GeometryElement.html#createGradient](../symbols/JXG.GeometryElement.html#createGradient)createGradient, [../symbols/JXG.GeometryElement.html#createLabel](../symbols/JXG.GeometryElement.html#createLabel)createLabel, [../symbols/JXG.GeometryElement.html#draggable](../symbols/JXG.GeometryElement.html#draggable)draggable, [../symbols/JXG.GeometryElement.html#eval](../symbols/JXG.GeometryElement.html#eval)eval, [../symbols/JXG.GeometryElement.html#evalVisProp](../symbols/JXG.GeometryElement.html#evalVisProp)evalVisProp, [../symbols/JXG.GeometryElement.html#formatNumberLocale](../symbols/JXG.GeometryElement.html#formatNumberLocale)formatNumberLocale, [../symbols/JXG.GeometryElement.html#fullUpdate](../symbols/JXG.GeometryElement.html#fullUpdate)fullUpdate, [../symbols/JXG.GeometryElement.html#generatePolynomial](../symbols/JXG.GeometryElement.html#generatePolynomial)generatePolynomial, [../symbols/JXG.GeometryElement.html#getAttribute](../symbols/JXG.GeometryElement.html#getAttribute)getAttribute, [../symbols/JXG.GeometryElement.html#getAttributes](../symbols/JXG.GeometryElement.html#getAttributes)getAttributes, [../symbols/JXG.GeometryElement.html#getLabelAnchor](../symbols/JXG.GeometryElement.html#getLabelAnchor)getLabelAnchor, [../symbols/JXG.GeometryElement.html#getName](../symbols/JXG.GeometryElement.html#getName)getName, [../symbols/JXG.GeometryElement.html#getParents](../symbols/JXG.GeometryElement.html#getParents)getParents, [../symbols/JXG.GeometryElement.html#getProperty](../symbols/JXG.GeometryElement.html#getProperty)getProperty, [../symbols/JXG.GeometryElement.html#getSnapSizes](../symbols/JXG.GeometryElement.html#getSnapSizes)getSnapSizes, [../symbols/JXG.GeometryElement.html#getTextAnchor](../symbols/JXG.GeometryElement.html#getTextAnchor)getTextAnchor, [../symbols/JXG.GeometryElement.html#getType](../symbols/JXG.GeometryElement.html#getType)getType, [../symbols/JXG.GeometryElement.html#handleSnapToGrid](../symbols/JXG.GeometryElement.html#handleSnapToGrid)handleSnapToGrid, [../symbols/JXG.GeometryElement.html#hide](../symbols/JXG.GeometryElement.html#hide)hide, [../symbols/JXG.GeometryElement.html#hideElement](../symbols/JXG.GeometryElement.html#hideElement)hideElement, [../symbols/JXG.GeometryElement.html#noHighlight](../symbols/JXG.GeometryElement.html#noHighlight)noHighlight, [../symbols/JXG.GeometryElement.html#normalize](../symbols/JXG.GeometryElement.html#normalize)normalize, [../symbols/JXG.GeometryElement.html#prepareUpdate](../symbols/JXG.GeometryElement.html#prepareUpdate)prepareUpdate, [../symbols/JXG.GeometryElement.html#remove](../symbols/JXG.GeometryElement.html#remove)remove, [../symbols/JXG.GeometryElement.html#removeAllTicks](../symbols/JXG.GeometryElement.html#removeAllTicks)removeAllTicks, [../symbols/JXG.GeometryElement.html#removeChild](../symbols/JXG.GeometryElement.html#removeChild)removeChild, [../symbols/JXG.GeometryElement.html#removeDescendants](../symbols/JXG.GeometryElement.html#removeDescendants)removeDescendants, [../symbols/JXG.GeometryElement.html#removeTicks](../symbols/JXG.GeometryElement.html#removeTicks)removeTicks, [../symbols/JXG.GeometryElement.html#resolveShortcuts](../symbols/JXG.GeometryElement.html#resolveShortcuts)resolveShortcuts, [../symbols/JXG.GeometryElement.html#setArrow](../symbols/JXG.GeometryElement.html#setArrow)setArrow, [../symbols/JXG.GeometryElement.html#setAttribute](../symbols/JXG.GeometryElement.html#setAttribute)setAttribute, [../symbols/JXG.GeometryElement.html#setDash](../symbols/JXG.GeometryElement.html#setDash)setDash, [../symbols/JXG.GeometryElement.html#setDisplayRendNode](../symbols/JXG.GeometryElement.html#setDisplayRendNode)setDisplayRendNode, [../symbols/JXG.GeometryElement.html#setLabel](../symbols/JXG.GeometryElement.html#setLabel)setLabel, [../symbols/JXG.GeometryElement.html#setLabelText](../symbols/JXG.GeometryElement.html#setLabelText)setLabelText, [../symbols/JXG.GeometryElement.html#setName](../symbols/JXG.GeometryElement.html#setName)setName, [../symbols/JXG.GeometryElement.html#setParents](../symbols/JXG.GeometryElement.html#setParents)setParents, [../symbols/JXG.GeometryElement.html#setPosition](../symbols/JXG.GeometryElement.html#setPosition)setPosition, [../symbols/JXG.GeometryElement.html#setProperty](../symbols/JXG.GeometryElement.html#setProperty)setProperty, [../symbols/JXG.GeometryElement.html#show](../symbols/JXG.GeometryElement.html#show)show, [../symbols/JXG.GeometryElement.html#showElement](../symbols/JXG.GeometryElement.html#showElement)showElement, [../symbols/JXG.GeometryElement.html#snapToPoints](../symbols/JXG.GeometryElement.html#snapToPoints)snapToPoints, [../symbols/JXG.GeometryElement.html#updateVisibility](../symbols/JXG.GeometryElement.html#updateVisibility)updateVisibility, [../symbols/JXG.GeometryElement.html#useLocale](../symbols/JXG.GeometryElement.html#useLocale)useLocale

Events borrowed from other Elements

Events borrowed from class [../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement: [../symbols/JXG.GeometryElement.html#event:attribute](../symbols/JXG.GeometryElement.html#event:attribute)attribute, [../symbols/JXG.GeometryElement.html#event:attribute:key](../symbols/JXG.GeometryElement.html#event:attribute:key)attribute:key, [../symbols/JXG.GeometryElement.html#event:down](../symbols/JXG.GeometryElement.html#event:down)down, [../symbols/JXG.GeometryElement.html#event:drag](../symbols/JXG.GeometryElement.html#event:drag)drag, [../symbols/JXG.GeometryElement.html#event:keydrag](../symbols/JXG.GeometryElement.html#event:keydrag)keydrag, [../symbols/JXG.GeometryElement.html#event:mousedown](../symbols/JXG.GeometryElement.html#event:mousedown)mousedown, [../symbols/JXG.GeometryElement.html#event:mousedrag](../symbols/JXG.GeometryElement.html#event:mousedrag)mousedrag, [../symbols/JXG.GeometryElement.html#event:mousemove](../symbols/JXG.GeometryElement.html#event:mousemove)mousemove, [../symbols/JXG.GeometryElement.html#event:mouseout](../symbols/JXG.GeometryElement.html#event:mouseout)mouseout, [../symbols/JXG.GeometryElement.html#event:mouseover](../symbols/JXG.GeometryElement.html#event:mouseover)mouseover, [../symbols/JXG.GeometryElement.html#event:mouseup](../symbols/JXG.GeometryElement.html#event:mouseup)mouseup, [../symbols/JXG.GeometryElement.html#event:move](../symbols/JXG.GeometryElement.html#event:move)move, [../symbols/JXG.GeometryElement.html#event:out](../symbols/JXG.GeometryElement.html#event:out)out, [../symbols/JXG.GeometryElement.html#event:over](../symbols/JXG.GeometryElement.html#event:over)over, [../symbols/JXG.GeometryElement.html#event:pendown](../symbols/JXG.GeometryElement.html#event:pendown)pendown, [../symbols/JXG.GeometryElement.html#event:pendrag](../symbols/JXG.GeometryElement.html#event:pendrag)pendrag, [../symbols/JXG.GeometryElement.html#event:penup](../symbols/JXG.GeometryElement.html#event:penup)penup, [../symbols/JXG.GeometryElement.html#event:touchdown](../symbols/JXG.GeometryElement.html#event:touchdown)touchdown, [../symbols/JXG.GeometryElement.html#event:touchdrag](../symbols/JXG.GeometryElement.html#event:touchdrag)touchdrag, [../symbols/JXG.GeometryElement.html#event:touchup](../symbols/JXG.GeometryElement.html#event:touchup)touchup, [../symbols/JXG.GeometryElement.html#event:up](../symbols/JXG.GeometryElement.html#event:up)up

Documentation generated by [https://www.npmjs.com/package/jsdoc-toolkit](https://www.npmjs.com/package/jsdoc-toolkit)JsDoc Toolkit 2.4.0 on Wed Nov 19 2025 13:52:16 GMT+0100 (Mitteleuropäische Normalzeit)