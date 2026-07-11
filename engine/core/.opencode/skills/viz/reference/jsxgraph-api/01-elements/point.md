#

Element Point

**[../symbols/JXG.CoordsElement.html](../symbols/JXG.CoordsElement.html)JXG.CoordsElement,JXG.GeometryElement**
↳ **[../symbols/JXG.Point.html](../symbols/JXG.Point.html)JXG.Point**
↳ **Point**

Construct a free or a fixed point. A free point is created if the given parent elements are all numbers
and the property fixed is not set or set to false. If one or more parent elements is not a number but a string containing a GEONExT
constraint or a function the point will be considered as constrained). That means that the user won't be able to change the point's
position directly.

*Defined in: * [../symbols/src/src_base_point.js.html](../symbols/src/src_base_point.js.html)point.js.

Extends
[../symbols/JXG.Point.html](../symbols/JXG.Point.html)JXG.Point.

Element Summary

Constructor Attributes
Constructor Name and Description

**[../symbols/Point.html#constructor](../symbols/Point.html#constructor)Point**

Attributes Summary

Field Attributes
Field Name and Description

**[../symbols/Point.html#attractorDistance](../symbols/Point.html#attractorDistance)attractorDistance**

If the distance of the point to one of its attractors is less
than this number the point will be a glider on this
attracting element.

**[../symbols/Point.html#attractors](../symbols/Point.html#attractors)attractors**

List of attractor elements.

**[../symbols/Point.html#attractorUnit](../symbols/Point.html#attractorUnit)attractorUnit**

Unit for attractorDistance and snatchDistance, used for magnetized points and for snapToPoints.

**[../symbols/Point.html#attractToGrid](../symbols/Point.html#attractToGrid)attractToGrid**

If set to true, the point will only snap to (possibly invisibly) grid points
when within [../symbols/Point.html#attractorDistance](../symbols/Point.html#attractorDistance)Point#attractorDistance of such a grid point.

**[../symbols/Point.html#face](../symbols/Point.html#face)face**

There are different point styles which differ in appearance.

**[../symbols/Point.html#ignoredSnapToPoints](../symbols/Point.html#ignoredSnapToPoints)ignoredSnapToPoints**

List of elements which are ignored by snapToPoints.

**[../symbols/Point.html#infoboxDigits](../symbols/Point.html#infoboxDigits)infoboxDigits**

Truncating rule for the digits in the infobox.

**[../symbols/Point.html#showInfobox](../symbols/Point.html#showInfobox)showInfobox**

If true, the infobox is shown on mouse/pen over, if false not.

**[../symbols/Point.html#size](../symbols/Point.html#size)size**

Size of a point, either in pixel or user coordinates.

**[../symbols/Point.html#sizeUnit](../symbols/Point.html#sizeUnit)sizeUnit**

Unit for size.

**[../symbols/Point.html#snapSizeX](../symbols/Point.html#snapSizeX)snapSizeX**

Defines together with [../symbols/Point.html#snapSizeY](../symbols/Point.html#snapSizeY)Point#snapSizeY the grid the point snaps on to.

**[../symbols/Point.html#snapSizeY](../symbols/Point.html#snapSizeY)snapSizeY**

Defines together with [../symbols/Point.html#snapSizeX](../symbols/Point.html#snapSizeX)Point#snapSizeX the grid the point snaps on to.

**[../symbols/Point.html#snapToGrid](../symbols/Point.html#snapToGrid)snapToGrid**

If set to true, the point will snap to a grid of integer multiples of
[../symbols/Point.html#snapSizeX](../symbols/Point.html#snapSizeX)Point#snapSizeX and [../symbols/Point.html#snapSizeY](../symbols/Point.html#snapSizeY)Point#snapSizeY (in user coordinates).

**[../symbols/Point.html#snapToPoints](../symbols/Point.html#snapToPoints)snapToPoints**

If set to true, the point will snap to the nearest point in distance of
[../symbols/Point.html#attractorDistance](../symbols/Point.html#attractorDistance)Point#attractorDistance.

**[../symbols/Point.html#snatchDistance](../symbols/Point.html#snatchDistance)snatchDistance**

If the distance of the point to one of its attractors is at least
this number the point will be released from being a glider on the
attracting element.

**[../symbols/Point.html#style](../symbols/Point.html#style)style**

This attribute was used to determined the point layout.

**[../symbols/Point.html#zoom](../symbols/Point.html#zoom)zoom**

If true, the point size changes on zoom events.

Methods borrowed from class [../symbols/JXG.Point.html](../symbols/JXG.Point.html)JXG.Point: [../symbols/JXG.Point.html#hasPoint](../symbols/JXG.Point.html#hasPoint)hasPoint, [../symbols/JXG.Point.html#isOn](../symbols/JXG.Point.html#isOn)isOn, [../symbols/JXG.Point.html#makeIntersection](../symbols/JXG.Point.html#makeIntersection)makeIntersection, [../symbols/JXG.Point.html#normalizeFace](../symbols/JXG.Point.html#normalizeFace)normalizeFace, [../symbols/JXG.Point.html#setStyle](../symbols/JXG.Point.html#setStyle)setStyle, [../symbols/JXG.Point.html#update](../symbols/JXG.Point.html#update)update, [../symbols/JXG.Point.html#updateRenderer](../symbols/JXG.Point.html#updateRenderer)updateRenderer, [../symbols/JXG.Point.html#updateTransform](../symbols/JXG.Point.html#updateTransform)updateTransform
Methods borrowed from class [../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement: [../symbols/JXG.GeometryElement.html#_set](../symbols/JXG.GeometryElement.html#_set)_set, [../symbols/JXG.GeometryElement.html#addChild](../symbols/JXG.GeometryElement.html#addChild)addChild, [../symbols/JXG.GeometryElement.html#addDescendants](../symbols/JXG.GeometryElement.html#addDescendants)addDescendants, [../symbols/JXG.GeometryElement.html#addParents](../symbols/JXG.GeometryElement.html#addParents)addParents, [../symbols/JXG.GeometryElement.html#addParentsFromJCFunctions](../symbols/JXG.GeometryElement.html#addParentsFromJCFunctions)addParentsFromJCFunctions, [../symbols/JXG.GeometryElement.html#addRotation](../symbols/JXG.GeometryElement.html#addRotation)addRotation, [../symbols/JXG.GeometryElement.html#addTicks](../symbols/JXG.GeometryElement.html#addTicks)addTicks, [../symbols/JXG.GeometryElement.html#addTransform](../symbols/JXG.GeometryElement.html#addTransform)addTransform, [../symbols/JXG.GeometryElement.html#animate](../symbols/JXG.GeometryElement.html#animate)animate, [../symbols/JXG.GeometryElement.html#bounds](../symbols/JXG.GeometryElement.html#bounds)bounds, [../symbols/JXG.GeometryElement.html#clearTrace](../symbols/JXG.GeometryElement.html#clearTrace)clearTrace, [../symbols/JXG.GeometryElement.html#cloneToBackground](../symbols/JXG.GeometryElement.html#cloneToBackground)cloneToBackground, [../symbols/JXG.GeometryElement.html#countChildren](../symbols/JXG.GeometryElement.html#countChildren)countChildren, [../symbols/JXG.GeometryElement.html#createGradient](../symbols/JXG.GeometryElement.html#createGradient)createGradient, [../symbols/JXG.GeometryElement.html#createLabel](../symbols/JXG.GeometryElement.html#createLabel)createLabel, [../symbols/JXG.GeometryElement.html#draggable](../symbols/JXG.GeometryElement.html#draggable)draggable, [../symbols/JXG.GeometryElement.html#eval](../symbols/JXG.GeometryElement.html#eval)eval, [../symbols/JXG.GeometryElement.html#evalVisProp](../symbols/JXG.GeometryElement.html#evalVisProp)evalVisProp, [../symbols/JXG.GeometryElement.html#formatNumberLocale](../symbols/JXG.GeometryElement.html#formatNumberLocale)formatNumberLocale, [../symbols/JXG.GeometryElement.html#fullUpdate](../symbols/JXG.GeometryElement.html#fullUpdate)fullUpdate, [../symbols/JXG.GeometryElement.html#generatePolynomial](../symbols/JXG.GeometryElement.html#generatePolynomial)generatePolynomial, [../symbols/JXG.GeometryElement.html#getAttribute](../symbols/JXG.GeometryElement.html#getAttribute)getAttribute, [../symbols/JXG.GeometryElement.html#getAttributes](../symbols/JXG.GeometryElement.html#getAttributes)getAttributes, [../symbols/JXG.GeometryElement.html#getLabelAnchor](../symbols/JXG.GeometryElement.html#getLabelAnchor)getLabelAnchor, [../symbols/JXG.GeometryElement.html#getName](../symbols/JXG.GeometryElement.html#getName)getName, [../symbols/JXG.GeometryElement.html#getParents](../symbols/JXG.GeometryElement.html#getParents)getParents, [../symbols/JXG.GeometryElement.html#getProperty](../symbols/JXG.GeometryElement.html#getProperty)getProperty, [../symbols/JXG.GeometryElement.html#getSnapSizes](../symbols/JXG.GeometryElement.html#getSnapSizes)getSnapSizes, [../symbols/JXG.GeometryElement.html#getTextAnchor](../symbols/JXG.GeometryElement.html#getTextAnchor)getTextAnchor, [../symbols/JXG.GeometryElement.html#getType](../symbols/JXG.GeometryElement.html#getType)getType, [../symbols/JXG.GeometryElement.html#handleSnapToGrid](../symbols/JXG.GeometryElement.html#handleSnapToGrid)handleSnapToGrid, [../symbols/JXG.GeometryElement.html#hide](../symbols/JXG.GeometryElement.html#hide)hide, [../symbols/JXG.GeometryElement.html#hideElement](../symbols/JXG.GeometryElement.html#hideElement)hideElement, [../symbols/JXG.GeometryElement.html#noHighlight](../symbols/JXG.GeometryElement.html#noHighlight)noHighlight, [../symbols/JXG.GeometryElement.html#normalize](../symbols/JXG.GeometryElement.html#normalize)normalize, [../symbols/JXG.GeometryElement.html#prepareUpdate](../symbols/JXG.GeometryElement.html#prepareUpdate)prepareUpdate, [../symbols/JXG.GeometryElement.html#remove](../symbols/JXG.GeometryElement.html#remove)remove, [../symbols/JXG.GeometryElement.html#removeAllTicks](../symbols/JXG.GeometryElement.html#removeAllTicks)removeAllTicks, [../symbols/JXG.GeometryElement.html#removeChild](../symbols/JXG.GeometryElement.html#removeChild)removeChild, [../symbols/JXG.GeometryElement.html#removeDescendants](../symbols/JXG.GeometryElement.html#removeDescendants)removeDescendants, [../symbols/JXG.GeometryElement.html#removeTicks](../symbols/JXG.GeometryElement.html#removeTicks)removeTicks, [../symbols/JXG.GeometryElement.html#resolveShortcuts](../symbols/JXG.GeometryElement.html#resolveShortcuts)resolveShortcuts, [../symbols/JXG.GeometryElement.html#setArrow](../symbols/JXG.GeometryElement.html#setArrow)setArrow, [../symbols/JXG.GeometryElement.html#setAttribute](../symbols/JXG.GeometryElement.html#setAttribute)setAttribute, [../symbols/JXG.GeometryElement.html#setDash](../symbols/JXG.GeometryElement.html#setDash)setDash, [../symbols/JXG.GeometryElement.html#setDisplayRendNode](../symbols/JXG.GeometryElement.html#setDisplayRendNode)setDisplayRendNode, [../symbols/JXG.GeometryElement.html#setLabel](../symbols/JXG.GeometryElement.html#setLabel)setLabel, [../symbols/JXG.GeometryElement.html#setLabelText](../symbols/JXG.GeometryElement.html#setLabelText)setLabelText, [../symbols/JXG.GeometryElement.html#setName](../symbols/JXG.GeometryElement.html#setName)setName, [../symbols/JXG.GeometryElement.html#setParents](../symbols/JXG.GeometryElement.html#setParents)setParents, [../symbols/JXG.GeometryElement.html#setPosition](../symbols/JXG.GeometryElement.html#setPosition)setPosition, [../symbols/JXG.GeometryElement.html#setPositionDirectly](../symbols/JXG.GeometryElement.html#setPositionDirectly)setPositionDirectly, [../symbols/JXG.GeometryElement.html#setProperty](../symbols/JXG.GeometryElement.html#setProperty)setProperty, [../symbols/JXG.GeometryElement.html#show](../symbols/JXG.GeometryElement.html#show)show, [../symbols/JXG.GeometryElement.html#showElement](../symbols/JXG.GeometryElement.html#showElement)showElement, [../symbols/JXG.GeometryElement.html#updateVisibility](../symbols/JXG.GeometryElement.html#updateVisibility)updateVisibility, [../symbols/JXG.GeometryElement.html#useLocale](../symbols/JXG.GeometryElement.html#useLocale)useLocale
Methods borrowed from class [../symbols/JXG.CoordsElement.html](../symbols/JXG.CoordsElement.html)JXG.CoordsElement: [../symbols/JXG.CoordsElement.html#_anim](../symbols/JXG.CoordsElement.html#_anim)_anim, [../symbols/JXG.CoordsElement.html#addAnchor](../symbols/JXG.CoordsElement.html#addAnchor)addAnchor, [../symbols/JXG.CoordsElement.html#addConstraint](../symbols/JXG.CoordsElement.html#addConstraint)addConstraint, [../symbols/JXG.CoordsElement.html#Coords](../symbols/JXG.CoordsElement.html#Coords)Coords, [../symbols/JXG.CoordsElement.html#Dist](../symbols/JXG.CoordsElement.html#Dist)Dist, [../symbols/JXG.CoordsElement.html#findClosestSnapValue](../symbols/JXG.CoordsElement.html#findClosestSnapValue)findClosestSnapValue, [../symbols/JXG.CoordsElement.html#free](../symbols/JXG.CoordsElement.html#free)free, [../symbols/JXG.CoordsElement.html#handleAttractors](../symbols/JXG.CoordsElement.html#handleAttractors)handleAttractors, [../symbols/JXG.CoordsElement.html#handleSnapToPoints](../symbols/JXG.CoordsElement.html#handleSnapToPoints)handleSnapToPoints, [../symbols/JXG.CoordsElement.html#makeGlider](../symbols/JXG.CoordsElement.html#makeGlider)makeGlider, [../symbols/JXG.CoordsElement.html#moveAlong](../symbols/JXG.CoordsElement.html#moveAlong)moveAlong, [../symbols/JXG.CoordsElement.html#moveAlongES6](../symbols/JXG.CoordsElement.html#moveAlongES6)moveAlongES6, [../symbols/JXG.CoordsElement.html#moveTo](../symbols/JXG.CoordsElement.html#moveTo)moveTo, [../symbols/JXG.CoordsElement.html#moveToES6](../symbols/JXG.CoordsElement.html#moveToES6)moveToES6, [../symbols/JXG.CoordsElement.html#popSlideObject](../symbols/JXG.CoordsElement.html#popSlideObject)popSlideObject, [../symbols/JXG.CoordsElement.html#setGliderPosition](../symbols/JXG.CoordsElement.html#setGliderPosition)setGliderPosition, [../symbols/JXG.CoordsElement.html#setPositionByTransform](../symbols/JXG.CoordsElement.html#setPositionByTransform)setPositionByTransform, [../symbols/JXG.CoordsElement.html#updateConstraint](../symbols/JXG.CoordsElement.html#updateConstraint)updateConstraint, [../symbols/JXG.CoordsElement.html#updateCoords](../symbols/JXG.CoordsElement.html#updateCoords)updateCoords, [../symbols/JXG.CoordsElement.html#updateGlider](../symbols/JXG.CoordsElement.html#updateGlider)updateGlider, [../symbols/JXG.CoordsElement.html#updateGliderFromParent](../symbols/JXG.CoordsElement.html#updateGliderFromParent)updateGliderFromParent, [../symbols/JXG.CoordsElement.html#visit](../symbols/JXG.CoordsElement.html#visit)visit, [../symbols/JXG.CoordsElement.html#visitES6](../symbols/JXG.CoordsElement.html#visitES6)visitES6, [../symbols/JXG.CoordsElement.html#X](../symbols/JXG.CoordsElement.html#X)X, [../symbols/JXG.CoordsElement.html#XEval](../symbols/JXG.CoordsElement.html#XEval)XEval, [../symbols/JXG.CoordsElement.html#Y](../symbols/JXG.CoordsElement.html#Y)Y, [../symbols/JXG.CoordsElement.html#YEval](../symbols/JXG.CoordsElement.html#YEval)YEval, [../symbols/JXG.CoordsElement.html#Z](../symbols/JXG.CoordsElement.html#Z)Z, [../symbols/JXG.CoordsElement.html#ZEval](../symbols/JXG.CoordsElement.html#ZEval)ZEval

Events borrowed from class [../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement: [../symbols/JXG.GeometryElement.html#event:attribute](../symbols/JXG.GeometryElement.html#event:attribute)attribute, [../symbols/JXG.GeometryElement.html#event:attribute:key](../symbols/JXG.GeometryElement.html#event:attribute:key)attribute:key, [../symbols/JXG.GeometryElement.html#event:down](../symbols/JXG.GeometryElement.html#event:down)down, [../symbols/JXG.GeometryElement.html#event:drag](../symbols/JXG.GeometryElement.html#event:drag)drag, [../symbols/JXG.GeometryElement.html#event:keydrag](../symbols/JXG.GeometryElement.html#event:keydrag)keydrag, [../symbols/JXG.GeometryElement.html#event:mousedown](../symbols/JXG.GeometryElement.html#event:mousedown)mousedown, [../symbols/JXG.GeometryElement.html#event:mousedrag](../symbols/JXG.GeometryElement.html#event:mousedrag)mousedrag, [../symbols/JXG.GeometryElement.html#event:mousemove](../symbols/JXG.GeometryElement.html#event:mousemove)mousemove, [../symbols/JXG.GeometryElement.html#event:mouseout](../symbols/JXG.GeometryElement.html#event:mouseout)mouseout, [../symbols/JXG.GeometryElement.html#event:mouseover](../symbols/JXG.GeometryElement.html#event:mouseover)mouseover, [../symbols/JXG.GeometryElement.html#event:mouseup](../symbols/JXG.GeometryElement.html#event:mouseup)mouseup, [../symbols/JXG.GeometryElement.html#event:move](../symbols/JXG.GeometryElement.html#event:move)move, [../symbols/JXG.GeometryElement.html#event:out](../symbols/JXG.GeometryElement.html#event:out)out, [../symbols/JXG.GeometryElement.html#event:over](../symbols/JXG.GeometryElement.html#event:over)over, [../symbols/JXG.GeometryElement.html#event:pendown](../symbols/JXG.GeometryElement.html#event:pendown)pendown, [../symbols/JXG.GeometryElement.html#event:pendrag](../symbols/JXG.GeometryElement.html#event:pendrag)pendrag, [../symbols/JXG.GeometryElement.html#event:penup](../symbols/JXG.GeometryElement.html#event:penup)penup, [../symbols/JXG.GeometryElement.html#event:touchdown](../symbols/JXG.GeometryElement.html#event:touchdown)touchdown, [../symbols/JXG.GeometryElement.html#event:touchdrag](../symbols/JXG.GeometryElement.html#event:touchdrag)touchdrag, [../symbols/JXG.GeometryElement.html#event:touchup](../symbols/JXG.GeometryElement.html#event:touchup)touchup, [../symbols/JXG.GeometryElement.html#event:up](../symbols/JXG.GeometryElement.html#event:up)up

Element Detail

**Point**

This element has no direct constructor. To create an instance of this element you have to call [../symbols/JXG.Board.html#create](../symbols/JXG.Board.html#create)JXG.Board#create
with type "point".

Possible parent array combinations are:

{Number|string|function} **z**   *Optional*
{Number|string|function} **x**
{Number|string|function} **y**

Parent elements can be two or three elements of type number, a string containing a GEONExT
constraint, or a function which takes no parameter and returns a number. Every parent element determines one coordinate. If a coordinate is
given by a number, the number determines the initial position of a free point. If given by a string or a function that coordinate will be constrained
that means the user won't be able to change the point's position directly by mouse because it will be calculated automatically depending on the string
or the function's return value. If two parent elements are given the coordinates will be interpreted as 2D affine Euclidean coordinates, if three such
parent elements are given they will be interpreted as homogeneous coordinates.

A point can also be created providing a transformation or an array of transformations.
The resulting point is a clone of the base point transformed by the given Transformation. {@see JXG.Transformation}.

Throws:

{Exception}  ****

If the element cannot be constructed with the given parent objects an exception is thrown.

See:

[../symbols/Glider.html](../symbols/Glider.html)Glider for a non-free point that is attached to another geometric element.

Examples:

// Create a free point using affine Euclidean coordinates
var p1 = board.create('point', [3.5, 2.0]);

```

```

// Create a constrained point using anonymous function
var p2 = board.create('point', [3.5, function () { return p1.X(); }]);

```

```

// Create a point using transformations
var trans = board.create('transform', [2, 0.5], {type:'scale'});
var p3 = board.create('point', [p2, trans]);

```

```

Attribute Detail

{Number}
**attractorDistance**

If the distance of the point to one of its attractors is less
than this number the point will be a glider on this
attracting element.
If set to zero nothing happens.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

Default Value:

0.0

{Array}
**attractors**

List of attractor elements. If the distance of the point is less than
attractorDistance the point is made to glider of this element.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

Default Value:

empty

{String}
**attractorUnit**

Unit for attractorDistance and snatchDistance, used for magnetized points and for snapToPoints.
Possible values are 'screen' and 'user'.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/Point.html#attractorDistance](../symbols/Point.html#attractorDistance)Point#attractorDistance

[../symbols/Point.html#snatchDistance](../symbols/Point.html#snatchDistance)Point#snatchDistance

[../symbols/Point.html#snapToPoints](../symbols/Point.html#snapToPoints)Point#snapToPoints

[../symbols/Point.html#attractors](../symbols/Point.html#attractors)Point#attractors

Default Value:

'user'

{Boolean}
**attractToGrid**

If set to true, the point will only snap to (possibly invisibly) grid points
when within [../symbols/Point.html#attractorDistance](../symbols/Point.html#attractorDistance)Point#attractorDistance of such a grid point.

The coordinates of the grid points are either integer multiples of snapSizeX and snapSizeY
(given in user coordinates, not pixels) or are the intersection points
of the major ticks of the boards default axes in case that snapSizeX, snapSizeY are negative.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

board.create('point', [3, 3], { attractToGrid: true, attractorDistance: 10, attractorunit: 'screen' });

```

```

See:

[../symbols/Point.html#attractorDistance](../symbols/Point.html#attractorDistance)Point#attractorDistance

[../symbols/Point.html#attractorUnit](../symbols/Point.html#attractorUnit)Point#attractorUnit

[../symbols/Point.html#snapToGrid](../symbols/Point.html#snapToGrid)Point#snapToGrid

[../symbols/Point.html#snapSizeX](../symbols/Point.html#snapSizeX)Point#snapSizeX

[../symbols/Point.html#snapSizeY](../symbols/Point.html#snapSizeY)Point#snapSizeY

Default Value:

false

{String}
**face**

There are different point styles which differ in appearance.
Posssible values are

Input  Output

cross  x

circle  o

square, []  []

plus  +

minus  -

divide  |

diamond  <>

diamond2  <> (bigger)

triangleup  ^, a, A

triangledown  v

triangleleft  <

triangleright  >

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/JXG.Point.html#setStyle](../symbols/JXG.Point.html#setStyle)JXG.Point#setStyle

Default Value:

circle

{Array}
**ignoredSnapToPoints**

List of elements which are ignored by snapToPoints.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

Default Value:

empty

{String| Number}
**infoboxDigits**

Truncating rule for the digits in the infobox.

- 'auto': done automatically by JXG.autoDigits()

- 'none': no truncation

- number: truncate after "number digits" with JXG.toFixed()

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

JXG#autoDigits

JXG#toFixed

Default Value:

'auto'

{Boolean|String}
**showInfobox**

If true, the infobox is shown on mouse/pen over, if false not.
If the value is 'inherit', the value of
[../symbols/JXG.Board.html#showInfobox](../symbols/JXG.Board.html#showInfobox)JXG.Board#showInfobox is taken.
true | false | 'inherit'

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/JXG.Board.html#showInfobox](../symbols/JXG.Board.html#showInfobox)JXG.Board#showInfobox

Default Value:

true

{Number}
**size**

Size of a point, either in pixel or user coordinates.
Means radius resp. half the width of a point (depending on the face).

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/Point.html#face](../symbols/Point.html#face)Point#face

[../symbols/JXG.Point.html#setStyle](../symbols/JXG.Point.html#setStyle)JXG.Point#setStyle

[../symbols/Point.html#sizeUnit](../symbols/Point.html#sizeUnit)Point#sizeUnit

Default Value:

3

{String}
**sizeUnit**

Unit for size.
Possible values are 'screen' and 'user.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/Point.html#size](../symbols/Point.html#size)Point#size

Default Value:

'screen'

{Number}
**snapSizeX**

Defines together with [../symbols/Point.html#snapSizeY](../symbols/Point.html#snapSizeY)Point#snapSizeY the grid the point snaps on to.
It is given in user coordinates, not in pixels.
The point will only snap on integer multiples to snapSizeX in x and snapSizeY in y direction.
If this value is equal to or less than 0, it will use the grid displayed by the major ticks
of the default ticks of the default x axes of the board.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/Point.html#snapToGrid](../symbols/Point.html#snapToGrid)Point#snapToGrid

[../symbols/Point.html#snapSizeY](../symbols/Point.html#snapSizeY)Point#snapSizeY

[../symbols/JXG.Board.html#defaultAxes](../symbols/JXG.Board.html#defaultAxes)JXG.Board#defaultAxes

Default Value:

1

{Number}
**snapSizeY**

Defines together with [../symbols/Point.html#snapSizeX](../symbols/Point.html#snapSizeX)Point#snapSizeX the grid the point snaps on to.
It is given in user coordinates, not in pixels.
The point will only snap on integer multiples to snapSizeX in x and snapSizeY in y direction.
If this value is equal to or less than 0, it will use the grid displayed by the major ticks
of the default ticks of the default y axes of the board.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/Point.html#snapToGrid](../symbols/Point.html#snapToGrid)Point#snapToGrid

[../symbols/Point.html#snapSizeX](../symbols/Point.html#snapSizeX)Point#snapSizeX

[../symbols/JXG.Board.html#defaultAxes](../symbols/JXG.Board.html#defaultAxes)JXG.Board#defaultAxes

Default Value:

1

{Boolean}
**snapToGrid**

If set to true, the point will snap to a grid of integer multiples of
[../symbols/Point.html#snapSizeX](../symbols/Point.html#snapSizeX)Point#snapSizeX and [../symbols/Point.html#snapSizeY](../symbols/Point.html#snapSizeY)Point#snapSizeY (in user coordinates).

The coordinates of the grid points are either integer multiples of snapSizeX and snapSizeY
(given in user coordinates, not pixels) or are the intersection points
of the major ticks of the boards default axes in case that snapSizeX, snapSizeY are negative.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/Point.html#snapSizeX](../symbols/Point.html#snapSizeX)Point#snapSizeX

[../symbols/Point.html#snapSizeY](../symbols/Point.html#snapSizeY)Point#snapSizeY

Default Value:

false

{Boolean}
**snapToPoints**

If set to true, the point will snap to the nearest point in distance of
[../symbols/Point.html#attractorDistance](../symbols/Point.html#attractorDistance)Point#attractorDistance.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/Point.html#attractorDistance](../symbols/Point.html#attractorDistance)Point#attractorDistance

Default Value:

false

{Number}
**snatchDistance**

If the distance of the point to one of its attractors is at least
this number the point will be released from being a glider on the
attracting element.
If set to zero nothing happens.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

Default Value:

0.0

{Number}
**style**

This attribute was used to determined the point layout. It was derived from GEONExT and was
replaced by [../symbols/Point.html#face](../symbols/Point.html#face)Point#face and [../symbols/Point.html#size](../symbols/Point.html#size)Point#size.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/Point.html#face](../symbols/Point.html#face)Point#face

[../symbols/Point.html#size](../symbols/Point.html#size)Point#size

Default Value:

5

{Boolean}
**zoom**

If true, the point size changes on zoom events.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

Default Value:

false

Attributes borrowed from other Elements

Attributes borrowed from class [../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement: [../symbols/JXG.GeometryElement.html#aria](../symbols/JXG.GeometryElement.html#aria)aria, [../symbols/JXG.GeometryElement.html#cssClass](../symbols/JXG.GeometryElement.html#cssClass)cssClass, [../symbols/JXG.GeometryElement.html#dash](../symbols/JXG.GeometryElement.html#dash)dash, [../symbols/JXG.GeometryElement.html#dashScale](../symbols/JXG.GeometryElement.html#dashScale)dashScale, [../symbols/JXG.GeometryElement.html#draft](../symbols/JXG.GeometryElement.html#draft)draft, [../symbols/JXG.GeometryElement.html#dragToTopOfLayer](../symbols/JXG.GeometryElement.html#dragToTopOfLayer)dragToTopOfLayer, [../symbols/JXG.GeometryElement.html#element3D](../symbols/JXG.GeometryElement.html#element3D)element3D, [../symbols/JXG.GeometryElement.html#fillColor](../symbols/JXG.GeometryElement.html#fillColor)fillColor, [../symbols/JXG.GeometryElement.html#fillOpacity](../symbols/JXG.GeometryElement.html#fillOpacity)fillOpacity, [../symbols/JXG.GeometryElement.html#fixed](../symbols/JXG.GeometryElement.html#fixed)fixed, [../symbols/JXG.GeometryElement.html#frozen](../symbols/JXG.GeometryElement.html#frozen)frozen, [../symbols/JXG.GeometryElement.html#gradient](../symbols/JXG.GeometryElement.html#gradient)gradient, [../symbols/JXG.GeometryElement.html#gradientAngle](../symbols/JXG.GeometryElement.html#gradientAngle)gradientAngle, [../symbols/JXG.GeometryElement.html#gradientCX](../symbols/JXG.GeometryElement.html#gradientCX)gradientCX, [../symbols/JXG.GeometryElement.html#gradientCY](../symbols/JXG.GeometryElement.html#gradientCY)gradientCY, [../symbols/JXG.GeometryElement.html#gradientEndOffset](../symbols/JXG.GeometryElement.html#gradientEndOffset)gradientEndOffset, [../symbols/JXG.GeometryElement.html#gradientFR](../symbols/JXG.GeometryElement.html#gradientFR)gradientFR, [../symbols/JXG.GeometryElement.html#gradientFX](../symbols/JXG.GeometryElement.html#gradientFX)gradientFX, [../symbols/JXG.GeometryElement.html#gradientFY](../symbols/JXG.GeometryElement.html#gradientFY)gradientFY, [../symbols/JXG.GeometryElement.html#gradientR](../symbols/JXG.GeometryElement.html#gradientR)gradientR, [../symbols/JXG.GeometryElement.html#gradientSecondColor](../symbols/JXG.GeometryElement.html#gradientSecondColor)gradientSecondColor, [../symbols/JXG.GeometryElement.html#gradientSecondOpacity](../symbols/JXG.GeometryElement.html#gradientSecondOpacity)gradientSecondOpacity, [../symbols/JXG.GeometryElement.html#gradientStartOffset](../symbols/JXG.GeometryElement.html#gradientStartOffset)gradientStartOffset, [../symbols/JXG.GeometryElement.html#highlight](../symbols/JXG.GeometryElement.html#highlight)highlight, [../symbols/JXG.GeometryElement.html#highlightCssClass](../symbols/JXG.GeometryElement.html#highlightCssClass)highlightCssClass, [../symbols/JXG.GeometryElement.html#highlightFillColor](../symbols/JXG.GeometryElement.html#highlightFillColor)highlightFillColor, [../symbols/JXG.GeometryElement.html#highlightFillOpacity](../symbols/JXG.GeometryElement.html#highlightFillOpacity)highlightFillOpacity, [../symbols/JXG.GeometryElement.html#highlightStrokeColor](../symbols/JXG.GeometryElement.html#highlightStrokeColor)highlightStrokeColor, [../symbols/JXG.GeometryElement.html#highlightStrokeOpacity](../symbols/JXG.GeometryElement.html#highlightStrokeOpacity)highlightStrokeOpacity, [../symbols/JXG.GeometryElement.html#highlightStrokeWidth](../symbols/JXG.GeometryElement.html#highlightStrokeWidth)highlightStrokeWidth, [../symbols/JXG.GeometryElement.html#ignoreForLabelAutoposition](../symbols/JXG.GeometryElement.html#ignoreForLabelAutoposition)ignoreForLabelAutoposition, [../symbols/JXG.GeometryElement.html#isLabel](../symbols/JXG.GeometryElement.html#isLabel)isLabel, [../symbols/JXG.GeometryElement.html#layer](../symbols/JXG.GeometryElement.html#layer)layer, [../symbols/JXG.GeometryElement.html#lineCap](../symbols/JXG.GeometryElement.html#lineCap)lineCap, [../symbols/JXG.GeometryElement.html#needsRegularUpdate](../symbols/JXG.GeometryElement.html#needsRegularUpdate)needsRegularUpdate, [../symbols/JXG.GeometryElement.html#nonnegativeOnly](../symbols/JXG.GeometryElement.html#nonnegativeOnly)nonnegativeOnly, [../symbols/JXG.GeometryElement.html#precision](../symbols/JXG.GeometryElement.html#precision)precision, [../symbols/JXG.GeometryElement.html#priv](../symbols/JXG.GeometryElement.html#priv)priv, [../symbols/JXG.GeometryElement.html#rotatable](../symbols/JXG.GeometryElement.html#rotatable)rotatable, [../symbols/JXG.GeometryElement.html#scalable](../symbols/JXG.GeometryElement.html#scalable)scalable, [../symbols/JXG.GeometryElement.html#shadow](../symbols/JXG.GeometryElement.html#shadow)shadow, [../symbols/JXG.GeometryElement.html#strokeColor](../symbols/JXG.GeometryElement.html#strokeColor)strokeColor, [../symbols/JXG.GeometryElement.html#strokeOpacity](../symbols/JXG.GeometryElement.html#strokeOpacity)strokeOpacity, [../symbols/JXG.GeometryElement.html#strokeWidth](../symbols/JXG.GeometryElement.html#strokeWidth)strokeWidth, [../symbols/JXG.GeometryElement.html#tabindex](../symbols/JXG.GeometryElement.html#tabindex)tabindex, [../symbols/JXG.GeometryElement.html#trace](../symbols/JXG.GeometryElement.html#trace)trace, [../symbols/JXG.GeometryElement.html#traceAttributes](../symbols/JXG.GeometryElement.html#traceAttributes)traceAttributes, [../symbols/JXG.GeometryElement.html#transitionDuration](../symbols/JXG.GeometryElement.html#transitionDuration)transitionDuration, [../symbols/JXG.GeometryElement.html#transitionProperties](../symbols/JXG.GeometryElement.html#transitionProperties)transitionProperties, [../symbols/JXG.GeometryElement.html#visible](../symbols/JXG.GeometryElement.html#visible)visible, [../symbols/JXG.GeometryElement.html#withLabel](../symbols/JXG.GeometryElement.html#withLabel)withLabel

Fields borrowed from other Elements

Fields borrowed from class [../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement: [../symbols/JXG.GeometryElement.html#_org_type](../symbols/JXG.GeometryElement.html#_org_type)_org_type, [../symbols/JXG.GeometryElement.html#_pos](../symbols/JXG.GeometryElement.html#_pos)_pos, [../symbols/JXG.GeometryElement.html#ancestors](../symbols/JXG.GeometryElement.html#ancestors)ancestors, [../symbols/JXG.GeometryElement.html#baseElement](../symbols/JXG.GeometryElement.html#baseElement)baseElement, [../symbols/JXG.GeometryElement.html#board](../symbols/JXG.GeometryElement.html#board)board, [../symbols/JXG.GeometryElement.html#childElements](../symbols/JXG.GeometryElement.html#childElements)childElements, [../symbols/JXG.GeometryElement.html#descendants](../symbols/JXG.GeometryElement.html#descendants)descendants, [../symbols/JXG.GeometryElement.html#dump](../symbols/JXG.GeometryElement.html#dump)dump, [../symbols/JXG.GeometryElement.html#elementClass](../symbols/JXG.GeometryElement.html#elementClass)elementClass, [../symbols/JXG.GeometryElement.html#elType](../symbols/JXG.GeometryElement.html#elType)elType, [../symbols/JXG.GeometryElement.html#hasLabel](../symbols/JXG.GeometryElement.html#hasLabel)hasLabel, [../symbols/JXG.GeometryElement.html#highlighted](../symbols/JXG.GeometryElement.html#highlighted)highlighted, [../symbols/JXG.GeometryElement.html#id](../symbols/JXG.GeometryElement.html#id)id, [../symbols/JXG.GeometryElement.html#inherits](../symbols/JXG.GeometryElement.html#inherits)inherits, [../symbols/JXG.GeometryElement.html#isDraggable](../symbols/JXG.GeometryElement.html#isDraggable)isDraggable, [../symbols/JXG.GeometryElement.html#isReal](../symbols/JXG.GeometryElement.html#isReal)isReal, [../symbols/JXG.GeometryElement.html#lastDragTime](../symbols/JXG.GeometryElement.html#lastDragTime)lastDragTime, [../symbols/JXG.GeometryElement.html#methodMap](../symbols/JXG.GeometryElement.html#methodMap)methodMap, [../symbols/JXG.GeometryElement.html#mouseover](../symbols/JXG.GeometryElement.html#mouseover)mouseover, [../symbols/JXG.GeometryElement.html#name](../symbols/JXG.GeometryElement.html#name)name, [../symbols/JXG.GeometryElement.html#needsUpdate](../symbols/JXG.GeometryElement.html#needsUpdate)needsUpdate, [../symbols/JXG.GeometryElement.html#notExistingParents](../symbols/JXG.GeometryElement.html#notExistingParents)notExistingParents, [../symbols/JXG.GeometryElement.html#numTraces](../symbols/JXG.GeometryElement.html#numTraces)numTraces, [../symbols/JXG.GeometryElement.html#parents](../symbols/JXG.GeometryElement.html#parents)parents, [../symbols/JXG.GeometryElement.html#quadraticform](../symbols/JXG.GeometryElement.html#quadraticform)quadraticform, [../symbols/JXG.GeometryElement.html#rendNode](../symbols/JXG.GeometryElement.html#rendNode)rendNode, [../symbols/JXG.GeometryElement.html#stdform](../symbols/JXG.GeometryElement.html#stdform)stdform, [../symbols/JXG.GeometryElement.html#subs](../symbols/JXG.GeometryElement.html#subs)subs, [../symbols/JXG.GeometryElement.html#symbolic](../symbols/JXG.GeometryElement.html#symbolic)symbolic, [../symbols/JXG.GeometryElement.html#traces](../symbols/JXG.GeometryElement.html#traces)traces, [../symbols/JXG.GeometryElement.html#transformations](../symbols/JXG.GeometryElement.html#transformations)transformations, [../symbols/JXG.GeometryElement.html#type](../symbols/JXG.GeometryElement.html#type)type, [../symbols/JXG.GeometryElement.html#visProp](../symbols/JXG.GeometryElement.html#visProp)visProp, [../symbols/JXG.GeometryElement.html#visPropCalc](../symbols/JXG.GeometryElement.html#visPropCalc)visPropCalc
Fields borrowed from class [../symbols/JXG.CoordsElement.html](../symbols/JXG.CoordsElement.html)JXG.CoordsElement: [../symbols/JXG.CoordsElement.html#coords](../symbols/JXG.CoordsElement.html#coords)coords, [../symbols/JXG.CoordsElement.html#groups](../symbols/JXG.CoordsElement.html#groups)groups, [../symbols/JXG.CoordsElement.html#isConstrained](../symbols/JXG.CoordsElement.html#isConstrained)isConstrained, [../symbols/JXG.CoordsElement.html#needsUpdateFromParent](../symbols/JXG.CoordsElement.html#needsUpdateFromParent)needsUpdateFromParent, [../symbols/JXG.CoordsElement.html#onPolygon](../symbols/JXG.CoordsElement.html#onPolygon)onPolygon, [../symbols/JXG.CoordsElement.html#position](../symbols/JXG.CoordsElement.html#position)position, [../symbols/JXG.CoordsElement.html#slideObject](../symbols/JXG.CoordsElement.html#slideObject)slideObject, [../symbols/JXG.CoordsElement.html#slideObjects](../symbols/JXG.CoordsElement.html#slideObjects)slideObjects

Methods borrowed from other Elements

Methods borrowed from class [../symbols/JXG.Point.html](../symbols/JXG.Point.html)JXG.Point: [../symbols/JXG.Point.html#hasPoint](../symbols/JXG.Point.html#hasPoint)hasPoint, [../symbols/JXG.Point.html#isOn](../symbols/JXG.Point.html#isOn)isOn, [../symbols/JXG.Point.html#makeIntersection](../symbols/JXG.Point.html#makeIntersection)makeIntersection, [../symbols/JXG.Point.html#normalizeFace](../symbols/JXG.Point.html#normalizeFace)normalizeFace, [../symbols/JXG.Point.html#setStyle](../symbols/JXG.Point.html#setStyle)setStyle, [../symbols/JXG.Point.html#update](../symbols/JXG.Point.html#update)update, [../symbols/JXG.Point.html#updateRenderer](../symbols/JXG.Point.html#updateRenderer)updateRenderer, [../symbols/JXG.Point.html#updateTransform](../symbols/JXG.Point.html#updateTransform)updateTransform
Methods borrowed from class [../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement: [../symbols/JXG.GeometryElement.html#_set](../symbols/JXG.GeometryElement.html#_set)_set, [../symbols/JXG.GeometryElement.html#addChild](../symbols/JXG.GeometryElement.html#addChild)addChild, [../symbols/JXG.GeometryElement.html#addDescendants](../symbols/JXG.GeometryElement.html#addDescendants)addDescendants, [../symbols/JXG.GeometryElement.html#addParents](../symbols/JXG.GeometryElement.html#addParents)addParents, [../symbols/JXG.GeometryElement.html#addParentsFromJCFunctions](../symbols/JXG.GeometryElement.html#addParentsFromJCFunctions)addParentsFromJCFunctions, [../symbols/JXG.GeometryElement.html#addRotation](../symbols/JXG.GeometryElement.html#addRotation)addRotation, [../symbols/JXG.GeometryElement.html#addTicks](../symbols/JXG.GeometryElement.html#addTicks)addTicks, [../symbols/JXG.GeometryElement.html#addTransform](../symbols/JXG.GeometryElement.html#addTransform)addTransform, [../symbols/JXG.GeometryElement.html#animate](../symbols/JXG.GeometryElement.html#animate)animate, [../symbols/JXG.GeometryElement.html#bounds](../symbols/JXG.GeometryElement.html#bounds)bounds, [../symbols/JXG.GeometryElement.html#clearTrace](../symbols/JXG.GeometryElement.html#clearTrace)clearTrace, [../symbols/JXG.GeometryElement.html#cloneToBackground](../symbols/JXG.GeometryElement.html#cloneToBackground)cloneToBackground, [../symbols/JXG.GeometryElement.html#countChildren](../symbols/JXG.GeometryElement.html#countChildren)countChildren, [../symbols/JXG.GeometryElement.html#createGradient](../symbols/JXG.GeometryElement.html#createGradient)createGradient, [../symbols/JXG.GeometryElement.html#createLabel](../symbols/JXG.GeometryElement.html#createLabel)createLabel, [../symbols/JXG.GeometryElement.html#draggable](../symbols/JXG.GeometryElement.html#draggable)draggable, [../symbols/JXG.GeometryElement.html#eval](../symbols/JXG.GeometryElement.html#eval)eval, [../symbols/JXG.GeometryElement.html#evalVisProp](../symbols/JXG.GeometryElement.html#evalVisProp)evalVisProp, [../symbols/JXG.GeometryElement.html#formatNumberLocale](../symbols/JXG.GeometryElement.html#formatNumberLocale)formatNumberLocale, [../symbols/JXG.GeometryElement.html#fullUpdate](../symbols/JXG.GeometryElement.html#fullUpdate)fullUpdate, [../symbols/JXG.GeometryElement.html#generatePolynomial](../symbols/JXG.GeometryElement.html#generatePolynomial)generatePolynomial, [../symbols/JXG.GeometryElement.html#getAttribute](../symbols/JXG.GeometryElement.html#getAttribute)getAttribute, [../symbols/JXG.GeometryElement.html#getAttributes](../symbols/JXG.GeometryElement.html#getAttributes)getAttributes, [../symbols/JXG.GeometryElement.html#getLabelAnchor](../symbols/JXG.GeometryElement.html#getLabelAnchor)getLabelAnchor, [../symbols/JXG.GeometryElement.html#getName](../symbols/JXG.GeometryElement.html#getName)getName, [../symbols/JXG.GeometryElement.html#getParents](../symbols/JXG.GeometryElement.html#getParents)getParents, [../symbols/JXG.GeometryElement.html#getProperty](../symbols/JXG.GeometryElement.html#getProperty)getProperty, [../symbols/JXG.GeometryElement.html#getSnapSizes](../symbols/JXG.GeometryElement.html#getSnapSizes)getSnapSizes, [../symbols/JXG.GeometryElement.html#getTextAnchor](../symbols/JXG.GeometryElement.html#getTextAnchor)getTextAnchor, [../symbols/JXG.GeometryElement.html#getType](../symbols/JXG.GeometryElement.html#getType)getType, [../symbols/JXG.GeometryElement.html#handleSnapToGrid](../symbols/JXG.GeometryElement.html#handleSnapToGrid)handleSnapToGrid, [../symbols/JXG.GeometryElement.html#hide](../symbols/JXG.GeometryElement.html#hide)hide, [../symbols/JXG.GeometryElement.html#hideElement](../symbols/JXG.GeometryElement.html#hideElement)hideElement, [../symbols/JXG.GeometryElement.html#noHighlight](../symbols/JXG.GeometryElement.html#noHighlight)noHighlight, [../symbols/JXG.GeometryElement.html#normalize](../symbols/JXG.GeometryElement.html#normalize)normalize, [../symbols/JXG.GeometryElement.html#prepareUpdate](../symbols/JXG.GeometryElement.html#prepareUpdate)prepareUpdate, [../symbols/JXG.GeometryElement.html#remove](../symbols/JXG.GeometryElement.html#remove)remove, [../symbols/JXG.GeometryElement.html#removeAllTicks](../symbols/JXG.GeometryElement.html#removeAllTicks)removeAllTicks, [../symbols/JXG.GeometryElement.html#removeChild](../symbols/JXG.GeometryElement.html#removeChild)removeChild, [../symbols/JXG.GeometryElement.html#removeDescendants](../symbols/JXG.GeometryElement.html#removeDescendants)removeDescendants, [../symbols/JXG.GeometryElement.html#removeTicks](../symbols/JXG.GeometryElement.html#removeTicks)removeTicks, [../symbols/JXG.GeometryElement.html#resolveShortcuts](../symbols/JXG.GeometryElement.html#resolveShortcuts)resolveShortcuts, [../symbols/JXG.GeometryElement.html#setArrow](../symbols/JXG.GeometryElement.html#setArrow)setArrow, [../symbols/JXG.GeometryElement.html#setAttribute](../symbols/JXG.GeometryElement.html#setAttribute)setAttribute, [../symbols/JXG.GeometryElement.html#setDash](../symbols/JXG.GeometryElement.html#setDash)setDash, [../symbols/JXG.GeometryElement.html#setDisplayRendNode](../symbols/JXG.GeometryElement.html#setDisplayRendNode)setDisplayRendNode, [../symbols/JXG.GeometryElement.html#setLabel](../symbols/JXG.GeometryElement.html#setLabel)setLabel, [../symbols/JXG.GeometryElement.html#setLabelText](../symbols/JXG.GeometryElement.html#setLabelText)setLabelText, [../symbols/JXG.GeometryElement.html#setName](../symbols/JXG.GeometryElement.html#setName)setName, [../symbols/JXG.GeometryElement.html#setParents](../symbols/JXG.GeometryElement.html#setParents)setParents, [../symbols/JXG.GeometryElement.html#setPosition](../symbols/JXG.GeometryElement.html#setPosition)setPosition, [../symbols/JXG.GeometryElement.html#setPositionDirectly](../symbols/JXG.GeometryElement.html#setPositionDirectly)setPositionDirectly, [../symbols/JXG.GeometryElement.html#setProperty](../symbols/JXG.GeometryElement.html#setProperty)setProperty, [../symbols/JXG.GeometryElement.html#show](../symbols/JXG.GeometryElement.html#show)show, [../symbols/JXG.GeometryElement.html#showElement](../symbols/JXG.GeometryElement.html#showElement)showElement, [../symbols/JXG.GeometryElement.html#updateVisibility](../symbols/JXG.GeometryElement.html#updateVisibility)updateVisibility, [../symbols/JXG.GeometryElement.html#useLocale](../symbols/JXG.GeometryElement.html#useLocale)useLocale
Methods borrowed from class [../symbols/JXG.CoordsElement.html](../symbols/JXG.CoordsElement.html)JXG.CoordsElement: [../symbols/JXG.CoordsElement.html#_anim](../symbols/JXG.CoordsElement.html#_anim)_anim, [../symbols/JXG.CoordsElement.html#addAnchor](../symbols/JXG.CoordsElement.html#addAnchor)addAnchor, [../symbols/JXG.CoordsElement.html#addConstraint](../symbols/JXG.CoordsElement.html#addConstraint)addConstraint, [../symbols/JXG.CoordsElement.html#Coords](../symbols/JXG.CoordsElement.html#Coords)Coords, [../symbols/JXG.CoordsElement.html#Dist](../symbols/JXG.CoordsElement.html#Dist)Dist, [../symbols/JXG.CoordsElement.html#findClosestSnapValue](../symbols/JXG.CoordsElement.html#findClosestSnapValue)findClosestSnapValue, [../symbols/JXG.CoordsElement.html#free](../symbols/JXG.CoordsElement.html#free)free, [../symbols/JXG.CoordsElement.html#handleAttractors](../symbols/JXG.CoordsElement.html#handleAttractors)handleAttractors, [../symbols/JXG.CoordsElement.html#handleSnapToPoints](../symbols/JXG.CoordsElement.html#handleSnapToPoints)handleSnapToPoints, [../symbols/JXG.CoordsElement.html#makeGlider](../symbols/JXG.CoordsElement.html#makeGlider)makeGlider, [../symbols/JXG.CoordsElement.html#moveAlong](../symbols/JXG.CoordsElement.html#moveAlong)moveAlong, [../symbols/JXG.CoordsElement.html#moveAlongES6](../symbols/JXG.CoordsElement.html#moveAlongES6)moveAlongES6, [../symbols/JXG.CoordsElement.html#moveTo](../symbols/JXG.CoordsElement.html#moveTo)moveTo, [../symbols/JXG.CoordsElement.html#moveToES6](../symbols/JXG.CoordsElement.html#moveToES6)moveToES6, [../symbols/JXG.CoordsElement.html#popSlideObject](../symbols/JXG.CoordsElement.html#popSlideObject)popSlideObject, [../symbols/JXG.CoordsElement.html#setGliderPosition](../symbols/JXG.CoordsElement.html#setGliderPosition)setGliderPosition, [../symbols/JXG.CoordsElement.html#setPositionByTransform](../symbols/JXG.CoordsElement.html#setPositionByTransform)setPositionByTransform, [../symbols/JXG.CoordsElement.html#updateConstraint](../symbols/JXG.CoordsElement.html#updateConstraint)updateConstraint, [../symbols/JXG.CoordsElement.html#updateCoords](../symbols/JXG.CoordsElement.html#updateCoords)updateCoords, [../symbols/JXG.CoordsElement.html#updateGlider](../symbols/JXG.CoordsElement.html#updateGlider)updateGlider, [../symbols/JXG.CoordsElement.html#updateGliderFromParent](../symbols/JXG.CoordsElement.html#updateGliderFromParent)updateGliderFromParent, [../symbols/JXG.CoordsElement.html#visit](../symbols/JXG.CoordsElement.html#visit)visit, [../symbols/JXG.CoordsElement.html#visitES6](../symbols/JXG.CoordsElement.html#visitES6)visitES6, [../symbols/JXG.CoordsElement.html#X](../symbols/JXG.CoordsElement.html#X)X, [../symbols/JXG.CoordsElement.html#XEval](../symbols/JXG.CoordsElement.html#XEval)XEval, [../symbols/JXG.CoordsElement.html#Y](../symbols/JXG.CoordsElement.html#Y)Y, [../symbols/JXG.CoordsElement.html#YEval](../symbols/JXG.CoordsElement.html#YEval)YEval, [../symbols/JXG.CoordsElement.html#Z](../symbols/JXG.CoordsElement.html#Z)Z, [../symbols/JXG.CoordsElement.html#ZEval](../symbols/JXG.CoordsElement.html#ZEval)ZEval

Events borrowed from other Elements

Events borrowed from class [../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement: [../symbols/JXG.GeometryElement.html#event:attribute](../symbols/JXG.GeometryElement.html#event:attribute)attribute, [../symbols/JXG.GeometryElement.html#event:attribute:key](../symbols/JXG.GeometryElement.html#event:attribute:key)attribute:key, [../symbols/JXG.GeometryElement.html#event:down](../symbols/JXG.GeometryElement.html#event:down)down, [../symbols/JXG.GeometryElement.html#event:drag](../symbols/JXG.GeometryElement.html#event:drag)drag, [../symbols/JXG.GeometryElement.html#event:keydrag](../symbols/JXG.GeometryElement.html#event:keydrag)keydrag, [../symbols/JXG.GeometryElement.html#event:mousedown](../symbols/JXG.GeometryElement.html#event:mousedown)mousedown, [../symbols/JXG.GeometryElement.html#event:mousedrag](../symbols/JXG.GeometryElement.html#event:mousedrag)mousedrag, [../symbols/JXG.GeometryElement.html#event:mousemove](../symbols/JXG.GeometryElement.html#event:mousemove)mousemove, [../symbols/JXG.GeometryElement.html#event:mouseout](../symbols/JXG.GeometryElement.html#event:mouseout)mouseout, [../symbols/JXG.GeometryElement.html#event:mouseover](../symbols/JXG.GeometryElement.html#event:mouseover)mouseover, [../symbols/JXG.GeometryElement.html#event:mouseup](../symbols/JXG.GeometryElement.html#event:mouseup)mouseup, [../symbols/JXG.GeometryElement.html#event:move](../symbols/JXG.GeometryElement.html#event:move)move, [../symbols/JXG.GeometryElement.html#event:out](../symbols/JXG.GeometryElement.html#event:out)out, [../symbols/JXG.GeometryElement.html#event:over](../symbols/JXG.GeometryElement.html#event:over)over, [../symbols/JXG.GeometryElement.html#event:pendown](../symbols/JXG.GeometryElement.html#event:pendown)pendown, [../symbols/JXG.GeometryElement.html#event:pendrag](../symbols/JXG.GeometryElement.html#event:pendrag)pendrag, [../symbols/JXG.GeometryElement.html#event:penup](../symbols/JXG.GeometryElement.html#event:penup)penup, [../symbols/JXG.GeometryElement.html#event:touchdown](../symbols/JXG.GeometryElement.html#event:touchdown)touchdown, [../symbols/JXG.GeometryElement.html#event:touchdrag](../symbols/JXG.GeometryElement.html#event:touchdrag)touchdrag, [../symbols/JXG.GeometryElement.html#event:touchup](../symbols/JXG.GeometryElement.html#event:touchup)touchup, [../symbols/JXG.GeometryElement.html#event:up](../symbols/JXG.GeometryElement.html#event:up)up

Documentation generated by [https://www.npmjs.com/package/jsdoc-toolkit](https://www.npmjs.com/package/jsdoc-toolkit)JsDoc Toolkit 2.4.0 on Wed Nov 19 2025 13:52:20 GMT+0100 (Mitteleuropäische Normalzeit)