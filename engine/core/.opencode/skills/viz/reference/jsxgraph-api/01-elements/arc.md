#

Element Arc

**[../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement**
↳ **[../symbols/JXG.Curve.html](../symbols/JXG.Curve.html)JXG.Curve**
↳ **[../symbols/Curve.html](../symbols/Curve.html)Curve**
↳ **Arc**

An arc is a partial circumference line of a circle.
It is defined by a center, one point that
defines the radius, and a third point that defines the angle of the arc.

As a curve the arc has curve length 6.

*Defined in: * [../symbols/src/src_element_arc.js.html](../symbols/src/src_element_arc.js.html)arc.js.

Extends
[../symbols/Curve.html](../symbols/Curve.html)Curve.

Element Summary

Constructor Attributes
Constructor Name and Description

**[../symbols/Arc.html#constructor](../symbols/Arc.html#constructor)Arc**

Attributes Summary

Field Attributes
Field Name and Description

**[../symbols/Arc.html#anglePoint](../symbols/Arc.html#anglePoint)anglePoint**

Attributes for angle point.

**[../symbols/Arc.html#center](../symbols/Arc.html#center)center**

Attributes for center point.

**[../symbols/Arc.html#hasInnerPoints](../symbols/Arc.html#hasInnerPoints)hasInnerPoints**

If true, moving the mouse over inner points triggers hasPoint.

**[../symbols/Arc.html#radiusPoint](../symbols/Arc.html#radiusPoint)radiusPoint**

Attributes for radius point.

**[../symbols/Arc.html#selection](../symbols/Arc.html#selection)selection**

Type of arc.

<private>

**[../symbols/Arc.html#useDirection](../symbols/Arc.html#useDirection)useDirection**

If true, there is a fourth parent point, i.e.

Field Summary

Field Attributes
Field Name and Description

**[../symbols/Arc.html#anglepoint](../symbols/Arc.html#anglepoint)anglepoint**

The point defining the arc's angle.

**[../symbols/Arc.html#L](../symbols/Arc.html#L)L**

Arc length.

**[../symbols/Arc.html#radiuspoint](../symbols/Arc.html#radiuspoint)radiuspoint**

Point defining the arc's radius.

Method Summary

Method Attributes
Method Name and Description

<deprecated>

**[../symbols/Arc.html#getRadius](../symbols/Arc.html#getRadius)getRadius**()

**[../symbols/Arc.html#hasPointSector](../symbols/Arc.html#hasPointSector)hasPointSector**(x, y)

Checks whether (x,y) is within the sector defined by the arc.

**[../symbols/Arc.html#Radius](../symbols/Arc.html#Radius)Radius**()

Determines the arc's current radius.

**[../symbols/Arc.html#Value](../symbols/Arc.html#Value)Value**(unit, rad)

Returns the length of the arc or the value of the angle spanned by the arc.

Methods borrowed from class [../symbols/JXG.Curve.html](../symbols/JXG.Curve.html)JXG.Curve: [../symbols/JXG.Curve.html#addTransform](../symbols/JXG.Curve.html#addTransform)addTransform, [../symbols/JXG.Curve.html#allocatePoints](../symbols/JXG.Curve.html#allocatePoints)allocatePoints, [../symbols/JXG.Curve.html#Ft](../symbols/JXG.Curve.html#Ft)Ft, [../symbols/JXG.Curve.html#generateTerm](../symbols/JXG.Curve.html#generateTerm)generateTerm, [../symbols/JXG.Curve.html#getLabelPosition](../symbols/JXG.Curve.html#getLabelPosition)getLabelPosition, [../symbols/JXG.Curve.html#getTransformationSource](../symbols/JXG.Curve.html#getTransformationSource)getTransformationSource, [../symbols/JXG.Curve.html#hasPoint](../symbols/JXG.Curve.html#hasPoint)hasPoint, [../symbols/JXG.Curve.html#interpolationFunctionFromArray](../symbols/JXG.Curve.html#interpolationFunctionFromArray)interpolationFunctionFromArray, [../symbols/JXG.Curve.html#maxX](../symbols/JXG.Curve.html#maxX)maxX, [../symbols/JXG.Curve.html#minX](../symbols/JXG.Curve.html#minX)minX, [../symbols/JXG.Curve.html#moveTo](../symbols/JXG.Curve.html#moveTo)moveTo, [../symbols/JXG.Curve.html#notifyParents](../symbols/JXG.Curve.html#notifyParents)notifyParents, [../symbols/JXG.Curve.html#update](../symbols/JXG.Curve.html#update)update, [../symbols/JXG.Curve.html#updateCurve](../symbols/JXG.Curve.html#updateCurve)updateCurve, [../symbols/JXG.Curve.html#updateDataArray](../symbols/JXG.Curve.html#updateDataArray)updateDataArray, [../symbols/JXG.Curve.html#updateRenderer](../symbols/JXG.Curve.html#updateRenderer)updateRenderer, [../symbols/JXG.Curve.html#updateTransform](../symbols/JXG.Curve.html#updateTransform)updateTransform, [../symbols/JXG.Curve.html#X](../symbols/JXG.Curve.html#X)X, [../symbols/JXG.Curve.html#Y](../symbols/JXG.Curve.html#Y)Y, [../symbols/JXG.Curve.html#Z](../symbols/JXG.Curve.html#Z)Z
Methods borrowed from class [../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement: [../symbols/JXG.GeometryElement.html#_set](../symbols/JXG.GeometryElement.html#_set)_set, [../symbols/JXG.GeometryElement.html#addChild](../symbols/JXG.GeometryElement.html#addChild)addChild, [../symbols/JXG.GeometryElement.html#addDescendants](../symbols/JXG.GeometryElement.html#addDescendants)addDescendants, [../symbols/JXG.GeometryElement.html#addParents](../symbols/JXG.GeometryElement.html#addParents)addParents, [../symbols/JXG.GeometryElement.html#addParentsFromJCFunctions](../symbols/JXG.GeometryElement.html#addParentsFromJCFunctions)addParentsFromJCFunctions, [../symbols/JXG.GeometryElement.html#addRotation](../symbols/JXG.GeometryElement.html#addRotation)addRotation, [../symbols/JXG.GeometryElement.html#addTicks](../symbols/JXG.GeometryElement.html#addTicks)addTicks, [../symbols/JXG.GeometryElement.html#animate](../symbols/JXG.GeometryElement.html#animate)animate, [../symbols/JXG.GeometryElement.html#bounds](../symbols/JXG.GeometryElement.html#bounds)bounds, [../symbols/JXG.GeometryElement.html#clearTrace](../symbols/JXG.GeometryElement.html#clearTrace)clearTrace, [../symbols/JXG.GeometryElement.html#cloneToBackground](../symbols/JXG.GeometryElement.html#cloneToBackground)cloneToBackground, [../symbols/JXG.GeometryElement.html#countChildren](../symbols/JXG.GeometryElement.html#countChildren)countChildren, [../symbols/JXG.GeometryElement.html#createGradient](../symbols/JXG.GeometryElement.html#createGradient)createGradient, [../symbols/JXG.GeometryElement.html#createLabel](../symbols/JXG.GeometryElement.html#createLabel)createLabel, [../symbols/JXG.GeometryElement.html#draggable](../symbols/JXG.GeometryElement.html#draggable)draggable, [../symbols/JXG.GeometryElement.html#eval](../symbols/JXG.GeometryElement.html#eval)eval, [../symbols/JXG.GeometryElement.html#evalVisProp](../symbols/JXG.GeometryElement.html#evalVisProp)evalVisProp, [../symbols/JXG.GeometryElement.html#formatNumberLocale](../symbols/JXG.GeometryElement.html#formatNumberLocale)formatNumberLocale, [../symbols/JXG.GeometryElement.html#fullUpdate](../symbols/JXG.GeometryElement.html#fullUpdate)fullUpdate, [../symbols/JXG.GeometryElement.html#generatePolynomial](../symbols/JXG.GeometryElement.html#generatePolynomial)generatePolynomial, [../symbols/JXG.GeometryElement.html#getAttribute](../symbols/JXG.GeometryElement.html#getAttribute)getAttribute, [../symbols/JXG.GeometryElement.html#getAttributes](../symbols/JXG.GeometryElement.html#getAttributes)getAttributes, [../symbols/JXG.GeometryElement.html#getLabelAnchor](../symbols/JXG.GeometryElement.html#getLabelAnchor)getLabelAnchor, [../symbols/JXG.GeometryElement.html#getName](../symbols/JXG.GeometryElement.html#getName)getName, [../symbols/JXG.GeometryElement.html#getParents](../symbols/JXG.GeometryElement.html#getParents)getParents, [../symbols/JXG.GeometryElement.html#getProperty](../symbols/JXG.GeometryElement.html#getProperty)getProperty, [../symbols/JXG.GeometryElement.html#getSnapSizes](../symbols/JXG.GeometryElement.html#getSnapSizes)getSnapSizes, [../symbols/JXG.GeometryElement.html#getTextAnchor](../symbols/JXG.GeometryElement.html#getTextAnchor)getTextAnchor, [../symbols/JXG.GeometryElement.html#getType](../symbols/JXG.GeometryElement.html#getType)getType, [../symbols/JXG.GeometryElement.html#handleSnapToGrid](../symbols/JXG.GeometryElement.html#handleSnapToGrid)handleSnapToGrid, [../symbols/JXG.GeometryElement.html#hide](../symbols/JXG.GeometryElement.html#hide)hide, [../symbols/JXG.GeometryElement.html#hideElement](../symbols/JXG.GeometryElement.html#hideElement)hideElement, [../symbols/JXG.GeometryElement.html#noHighlight](../symbols/JXG.GeometryElement.html#noHighlight)noHighlight, [../symbols/JXG.GeometryElement.html#normalize](../symbols/JXG.GeometryElement.html#normalize)normalize, [../symbols/JXG.GeometryElement.html#prepareUpdate](../symbols/JXG.GeometryElement.html#prepareUpdate)prepareUpdate, [../symbols/JXG.GeometryElement.html#remove](../symbols/JXG.GeometryElement.html#remove)remove, [../symbols/JXG.GeometryElement.html#removeAllTicks](../symbols/JXG.GeometryElement.html#removeAllTicks)removeAllTicks, [../symbols/JXG.GeometryElement.html#removeChild](../symbols/JXG.GeometryElement.html#removeChild)removeChild, [../symbols/JXG.GeometryElement.html#removeDescendants](../symbols/JXG.GeometryElement.html#removeDescendants)removeDescendants, [../symbols/JXG.GeometryElement.html#removeTicks](../symbols/JXG.GeometryElement.html#removeTicks)removeTicks, [../symbols/JXG.GeometryElement.html#resolveShortcuts](../symbols/JXG.GeometryElement.html#resolveShortcuts)resolveShortcuts, [../symbols/JXG.GeometryElement.html#setArrow](../symbols/JXG.GeometryElement.html#setArrow)setArrow, [../symbols/JXG.GeometryElement.html#setAttribute](../symbols/JXG.GeometryElement.html#setAttribute)setAttribute, [../symbols/JXG.GeometryElement.html#setDash](../symbols/JXG.GeometryElement.html#setDash)setDash, [../symbols/JXG.GeometryElement.html#setDisplayRendNode](../symbols/JXG.GeometryElement.html#setDisplayRendNode)setDisplayRendNode, [../symbols/JXG.GeometryElement.html#setLabel](../symbols/JXG.GeometryElement.html#setLabel)setLabel, [../symbols/JXG.GeometryElement.html#setLabelText](../symbols/JXG.GeometryElement.html#setLabelText)setLabelText, [../symbols/JXG.GeometryElement.html#setName](../symbols/JXG.GeometryElement.html#setName)setName, [../symbols/JXG.GeometryElement.html#setParents](../symbols/JXG.GeometryElement.html#setParents)setParents, [../symbols/JXG.GeometryElement.html#setPosition](../symbols/JXG.GeometryElement.html#setPosition)setPosition, [../symbols/JXG.GeometryElement.html#setPositionDirectly](../symbols/JXG.GeometryElement.html#setPositionDirectly)setPositionDirectly, [../symbols/JXG.GeometryElement.html#setProperty](../symbols/JXG.GeometryElement.html#setProperty)setProperty, [../symbols/JXG.GeometryElement.html#show](../symbols/JXG.GeometryElement.html#show)show, [../symbols/JXG.GeometryElement.html#showElement](../symbols/JXG.GeometryElement.html#showElement)showElement, [../symbols/JXG.GeometryElement.html#snapToPoints](../symbols/JXG.GeometryElement.html#snapToPoints)snapToPoints, [../symbols/JXG.GeometryElement.html#updateVisibility](../symbols/JXG.GeometryElement.html#updateVisibility)updateVisibility, [../symbols/JXG.GeometryElement.html#useLocale](../symbols/JXG.GeometryElement.html#useLocale)useLocale

Events borrowed from class [../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement: [../symbols/JXG.GeometryElement.html#event:attribute](../symbols/JXG.GeometryElement.html#event:attribute)attribute, [../symbols/JXG.GeometryElement.html#event:attribute:key](../symbols/JXG.GeometryElement.html#event:attribute:key)attribute:key, [../symbols/JXG.GeometryElement.html#event:down](../symbols/JXG.GeometryElement.html#event:down)down, [../symbols/JXG.GeometryElement.html#event:drag](../symbols/JXG.GeometryElement.html#event:drag)drag, [../symbols/JXG.GeometryElement.html#event:keydrag](../symbols/JXG.GeometryElement.html#event:keydrag)keydrag, [../symbols/JXG.GeometryElement.html#event:mousedown](../symbols/JXG.GeometryElement.html#event:mousedown)mousedown, [../symbols/JXG.GeometryElement.html#event:mousedrag](../symbols/JXG.GeometryElement.html#event:mousedrag)mousedrag, [../symbols/JXG.GeometryElement.html#event:mousemove](../symbols/JXG.GeometryElement.html#event:mousemove)mousemove, [../symbols/JXG.GeometryElement.html#event:mouseout](../symbols/JXG.GeometryElement.html#event:mouseout)mouseout, [../symbols/JXG.GeometryElement.html#event:mouseover](../symbols/JXG.GeometryElement.html#event:mouseover)mouseover, [../symbols/JXG.GeometryElement.html#event:mouseup](../symbols/JXG.GeometryElement.html#event:mouseup)mouseup, [../symbols/JXG.GeometryElement.html#event:move](../symbols/JXG.GeometryElement.html#event:move)move, [../symbols/JXG.GeometryElement.html#event:out](../symbols/JXG.GeometryElement.html#event:out)out, [../symbols/JXG.GeometryElement.html#event:over](../symbols/JXG.GeometryElement.html#event:over)over, [../symbols/JXG.GeometryElement.html#event:pendown](../symbols/JXG.GeometryElement.html#event:pendown)pendown, [../symbols/JXG.GeometryElement.html#event:pendrag](../symbols/JXG.GeometryElement.html#event:pendrag)pendrag, [../symbols/JXG.GeometryElement.html#event:penup](../symbols/JXG.GeometryElement.html#event:penup)penup, [../symbols/JXG.GeometryElement.html#event:touchdown](../symbols/JXG.GeometryElement.html#event:touchdown)touchdown, [../symbols/JXG.GeometryElement.html#event:touchdrag](../symbols/JXG.GeometryElement.html#event:touchdrag)touchdrag, [../symbols/JXG.GeometryElement.html#event:touchup](../symbols/JXG.GeometryElement.html#event:touchup)touchup, [../symbols/JXG.GeometryElement.html#event:up](../symbols/JXG.GeometryElement.html#event:up)up

Element Detail

**Arc**

This element has no direct constructor. To create an instance of this element you have to call [../symbols/JXG.Board.html#create](../symbols/JXG.Board.html#create)JXG.Board#create
with type "arc".

Possible parent array combinations are:

{[../symbols/JXG.Point.html](../symbols/JXG.Point.html)JXG.Point} **p1**
{[../symbols/JXG.Point.html](../symbols/JXG.Point.html)JXG.Point} **p2**
{[../symbols/JXG.Point.html](../symbols/JXG.Point.html)JXG.Point} **p3**

The result will be an arc of a circle around p1 through p2. The arc is drawn
counter-clockwise from p2 to p3.

Throws:

{Error}  ****

If the element cannot be constructed with the given parent objects an exception is thrown.

Examples:

// Create an arc out of three free points
var p1 = board.create('point', [2.0, 2.0]);
var p2 = board.create('point', [1.0, 0.5]);
var p3 = board.create('point', [3.5, 1.0]);

var a = board.create('arc', [p1, p2, p3]);
board.create('text',[1,6,function(){return 'arclength: '+Math.round(a.Value()*100)/100}])

```

```

var t = board.create('transform', [2, 1.5], {type: 'scale'});
var a1 = board.create('arc', [[1, 1], [0, 1], [1, 0]], {strokeColor: 'red'});
var a2 = board.create('curve', [a1, t], {strokeColor: 'red'});

```

```

Attribute Detail

{[../symbols/Point.html](../symbols/Point.html)Point}
**anglePoint**

Attributes for angle point.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

{[../symbols/Point.html](../symbols/Point.html)Point}
**center**

Attributes for center point.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

{Boolean}
**hasInnerPoints**

If true, moving the mouse over inner points triggers hasPoint.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/JXG.GeometryElement.html#hasPoint](../symbols/JXG.GeometryElement.html#hasPoint)JXG.GeometryElement#hasPoint

Default Value:

false

{[../symbols/Point.html](../symbols/Point.html)Point}
**radiusPoint**

Attributes for radius point.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

{String}
**selection**

Type of arc. Possible values are 'minor', 'major', and 'auto'.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

Default Value:

'auto'

<private>

{Boolean}
**useDirection**

If true, there is a fourth parent point, i.e. the parents are [center, p1, p2, p3].
p1 is still the radius point, p2 the angle point. The arc will be that part of the
the circle with center 'center' which starts at p1, ends at the ray between center
and p2, and passes p3.

This attribute is immutable (by purpose).
This attribute is necessary for circumCircleArcs

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

Default Value:

false

Field Detail

{[../symbols/JXG.Point.html](../symbols/JXG.Point.html)JXG.Point}
**anglepoint**

The point defining the arc's angle.

{Number}
**L**

Arc length.

See:

[../symbols/Arc.html#Value](../symbols/Arc.html#Value)Arc#Value

{[../symbols/JXG.Point.html](../symbols/JXG.Point.html)JXG.Point}
**radiuspoint**

Point defining the arc's radius.

Method Detail

{Number}
**getRadius**()

Deprecated:

Use [../symbols/Arc.html#Radius](../symbols/Arc.html#Radius)Arc#Radius

Returns:

{Number}

{Boolean}
**hasPointSector**(x, y)

Checks whether (x,y) is within the sector defined by the arc.

Parameters:

{Number} **x**

Coordinate in x direction, screen coordinates.

{Number} **y**

Coordinate in y direction, screen coordinates.

Returns:

{Boolean} True if (x,y) is within the sector defined by the arc, False otherwise.

{Number}
**Radius**()

Determines the arc's current radius. I.e. the distance between [../symbols/Arc.html#center](../symbols/Arc.html#center)Arc#center and [../symbols/Arc.html#radiuspoint](../symbols/Arc.html#radiuspoint)Arc#radiuspoint.

Returns:

{Number} The arc's radius

{Number}
**Value**(unit, rad)

Returns the length of the arc or the value of the angle spanned by the arc.

Parameters:

{String} **unit**
*Optional, Default: 'length'*

Unit of the returned values. Possible units are

-  'length' (default): length of the arc line

-  'radians': angle spanned by the arc in radians

-  'degrees': angle spanned by the arc in degrees

-  'semicircle': angle spanned by the arc in radians as a multiple of &pi;, e.g. if the angle is 1.5&pi;, 1.5 will be returned.

-  'circle': angle spanned by the arc in radians as a multiple of 2&pi;

It is sufficient to supply the first three characters of the unit, e.g. 'len'.

{Number} **rad**
*Optional, Default: undefined*

Value of angle which can be used instead of the generic one.

Returns:

{Number} The arc length or the angle value in various units.

Attributes borrowed from other Elements

Attributes borrowed from class [../symbols/Curve.html](../symbols/Curve.html)Curve: [../symbols/Curve.html#curveType](../symbols/Curve.html#curveType)curveType, [../symbols/Curve.html#doAdvancedPlot](../symbols/Curve.html#doAdvancedPlot)doAdvancedPlot, [../symbols/Curve.html#doAdvancedPlotOld](../symbols/Curve.html#doAdvancedPlotOld)doAdvancedPlotOld, [../symbols/Curve.html#firstArrow](../symbols/Curve.html#firstArrow)firstArrow, [../symbols/Curve.html#handDrawing](../symbols/Curve.html#handDrawing)handDrawing, [../symbols/Curve.html#label](../symbols/Curve.html#label)label, [../symbols/Curve.html#lastArrow](../symbols/Curve.html#lastArrow)lastArrow, [../symbols/Curve.html#numberPointsHigh](../symbols/Curve.html#numberPointsHigh)numberPointsHigh, [../symbols/Curve.html#numberPointsLow](../symbols/Curve.html#numberPointsLow)numberPointsLow, [../symbols/Curve.html#plotVersion](../symbols/Curve.html#plotVersion)plotVersion, [../symbols/Curve.html#recursionDepthHigh](../symbols/Curve.html#recursionDepthHigh)recursionDepthHigh, [../symbols/Curve.html#recursionDepthLow](../symbols/Curve.html#recursionDepthLow)recursionDepthLow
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

Documentation generated by [https://www.npmjs.com/package/jsdoc-toolkit](https://www.npmjs.com/package/jsdoc-toolkit)JsDoc Toolkit 2.4.0 on Wed Nov 19 2025 13:52:16 GMT+0100 (Mitteleuropäische Normalzeit)