#

Element Measurement

**[../symbols/JXG.CoordsElement.html](../symbols/JXG.CoordsElement.html)JXG.CoordsElement,JXG.GeometryElement**
↳ **[../symbols/JXG.Text.html](../symbols/JXG.Text.html)JXG.Text**
↳ **[../symbols/Text.html](../symbols/Text.html)Text**
↳ **Measurement**

Display measurements of geometric elements and the arithmetic operations of measurements.
Under the hood this is a text element which has a method Value. The text to be displayed
is the result of the evaluation of a prefix expression, see [../symbols/JXG.PrefixParser.html](../symbols/JXG.PrefixParser.html)JXG.PrefixParser.

The purpose of this element is to display values of measurements of geometric objects, like the radius of a circle,
as well as expressions consisting of measurements.

*Defined in: * [../symbols/src/src_element_measure.js.html](../symbols/src/src_element_measure.js.html)measure.js.

Extends
[../symbols/Text.html](../symbols/Text.html)Text.

Element Summary

Constructor Attributes
Constructor Name and Description

**[../symbols/Measurement.html#constructor](../symbols/Measurement.html#constructor)Measurement**

Attributes Summary

Field Attributes
Field Name and Description

**[../symbols/Measurement.html#baseUnit](../symbols/Measurement.html#baseUnit)baseUnit**

This specifies the unit of measurement in dimension 1 (e.g.

**[../symbols/Measurement.html#dim](../symbols/Measurement.html#dim)dim**

Dimension of the measured data.

**[../symbols/Measurement.html#formatCoords](../symbols/Measurement.html#formatCoords)formatCoords**

Function to format coordinates.

**[../symbols/Measurement.html#formatDirection](../symbols/Measurement.html#formatDirection)formatDirection**

Function to format direction vector.

**[../symbols/Measurement.html#prefix](../symbols/Measurement.html#prefix)prefix**

String that is displayed before the measurement and its unit.

**[../symbols/Measurement.html#showPrefix](../symbols/Measurement.html#showPrefix)showPrefix**

Determines whether a prefix is displayed before the measurement value and unit.

**[../symbols/Measurement.html#showSuffix](../symbols/Measurement.html#showSuffix)showSuffix**

Determines whether a suffix is displayed after the measurement value and unit.

**[../symbols/Measurement.html#suffix](../symbols/Measurement.html#suffix)suffix**

String that is displayed after the measurement and its unit.

**[../symbols/Measurement.html#units](../symbols/Measurement.html#units)units**

This attribute expects an object that has the dimension numbers as keys (as integer or in the form of 'dimxx')
and assigns a string to each dimension.

Methods borrowed from class [../symbols/JXG.Text.html](../symbols/JXG.Text.html)JXG.Text: [../symbols/JXG.Text.html#_createFctUpdateText](../symbols/JXG.Text.html#_createFctUpdateText)_createFctUpdateText, [../symbols/JXG.Text.html#_setText](../symbols/JXG.Text.html#_setText)_setText, [../symbols/JXG.Text.html#bounds](../symbols/JXG.Text.html#bounds)bounds, [../symbols/JXG.Text.html#calculateScore](../symbols/JXG.Text.html#calculateScore)calculateScore, [../symbols/JXG.Text.html#checkForSizeUpdate](../symbols/JXG.Text.html#checkForSizeUpdate)checkForSizeUpdate, [../symbols/JXG.Text.html#convertGeonext2CSS](../symbols/JXG.Text.html#convertGeonext2CSS)convertGeonext2CSS, [../symbols/JXG.Text.html#convertGeonextAndSketchometry2CSS](../symbols/JXG.Text.html#convertGeonextAndSketchometry2CSS)convertGeonextAndSketchometry2CSS, [../symbols/JXG.Text.html#convertSketchometry2CSS](../symbols/JXG.Text.html#convertSketchometry2CSS)convertSketchometry2CSS, [../symbols/JXG.Text.html#crudeSizeEstimate](../symbols/JXG.Text.html#crudeSizeEstimate)crudeSizeEstimate, [../symbols/JXG.Text.html#escapeTicks](../symbols/JXG.Text.html#escapeTicks)escapeTicks, [../symbols/JXG.Text.html#expandShortMath](../symbols/JXG.Text.html#expandShortMath)expandShortMath, [../symbols/JXG.Text.html#generateTerm](../symbols/JXG.Text.html#generateTerm)generateTerm, [../symbols/JXG.Text.html#getAnchorX](../symbols/JXG.Text.html#getAnchorX)getAnchorX, [../symbols/JXG.Text.html#getAnchorY](../symbols/JXG.Text.html#getAnchorY)getAnchorY, [../symbols/JXG.Text.html#getNumberOfConflicts](../symbols/JXG.Text.html#getNumberOfConflicts)getNumberOfConflicts, [../symbols/JXG.Text.html#getSize](../symbols/JXG.Text.html#getSize)getSize, [../symbols/JXG.Text.html#hasPoint](../symbols/JXG.Text.html#hasPoint)hasPoint, [../symbols/JXG.Text.html#notifyParents](../symbols/JXG.Text.html#notifyParents)notifyParents, [../symbols/JXG.Text.html#poorMansTeX](../symbols/JXG.Text.html#poorMansTeX)poorMansTeX, [../symbols/JXG.Text.html#replaceSub](../symbols/JXG.Text.html#replaceSub)replaceSub, [../symbols/JXG.Text.html#replaceSup](../symbols/JXG.Text.html#replaceSup)replaceSup, [../symbols/JXG.Text.html#setAutoPosition](../symbols/JXG.Text.html#setAutoPosition)setAutoPosition, [../symbols/JXG.Text.html#setCoords](../symbols/JXG.Text.html#setCoords)setCoords, [../symbols/JXG.Text.html#setText](../symbols/JXG.Text.html#setText)setText, [../symbols/JXG.Text.html#setTextJessieCode](../symbols/JXG.Text.html#setTextJessieCode)setTextJessieCode, [../symbols/JXG.Text.html#unescapeTicks](../symbols/JXG.Text.html#unescapeTicks)unescapeTicks, [../symbols/JXG.Text.html#update](../symbols/JXG.Text.html#update)update, [../symbols/JXG.Text.html#updateRenderer](../symbols/JXG.Text.html#updateRenderer)updateRenderer, [../symbols/JXG.Text.html#updateSize](../symbols/JXG.Text.html#updateSize)updateSize, [../symbols/JXG.Text.html#updateText](../symbols/JXG.Text.html#updateText)updateText, [../symbols/JXG.Text.html#utf8_decode](../symbols/JXG.Text.html#utf8_decode)utf8_decode, [../symbols/JXG.Text.html#valueTagToJessieCode](../symbols/JXG.Text.html#valueTagToJessieCode)valueTagToJessieCode
Methods borrowed from class [../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement: [../symbols/JXG.GeometryElement.html#_set](../symbols/JXG.GeometryElement.html#_set)_set, [../symbols/JXG.GeometryElement.html#addChild](../symbols/JXG.GeometryElement.html#addChild)addChild, [../symbols/JXG.GeometryElement.html#addDescendants](../symbols/JXG.GeometryElement.html#addDescendants)addDescendants, [../symbols/JXG.GeometryElement.html#addParents](../symbols/JXG.GeometryElement.html#addParents)addParents, [../symbols/JXG.GeometryElement.html#addParentsFromJCFunctions](../symbols/JXG.GeometryElement.html#addParentsFromJCFunctions)addParentsFromJCFunctions, [../symbols/JXG.GeometryElement.html#addRotation](../symbols/JXG.GeometryElement.html#addRotation)addRotation, [../symbols/JXG.GeometryElement.html#addTicks](../symbols/JXG.GeometryElement.html#addTicks)addTicks, [../symbols/JXG.GeometryElement.html#addTransform](../symbols/JXG.GeometryElement.html#addTransform)addTransform, [../symbols/JXG.GeometryElement.html#animate](../symbols/JXG.GeometryElement.html#animate)animate, [../symbols/JXG.GeometryElement.html#clearTrace](../symbols/JXG.GeometryElement.html#clearTrace)clearTrace, [../symbols/JXG.GeometryElement.html#cloneToBackground](../symbols/JXG.GeometryElement.html#cloneToBackground)cloneToBackground, [../symbols/JXG.GeometryElement.html#countChildren](../symbols/JXG.GeometryElement.html#countChildren)countChildren, [../symbols/JXG.GeometryElement.html#createGradient](../symbols/JXG.GeometryElement.html#createGradient)createGradient, [../symbols/JXG.GeometryElement.html#createLabel](../symbols/JXG.GeometryElement.html#createLabel)createLabel, [../symbols/JXG.GeometryElement.html#draggable](../symbols/JXG.GeometryElement.html#draggable)draggable, [../symbols/JXG.GeometryElement.html#eval](../symbols/JXG.GeometryElement.html#eval)eval, [../symbols/JXG.GeometryElement.html#evalVisProp](../symbols/JXG.GeometryElement.html#evalVisProp)evalVisProp, [../symbols/JXG.GeometryElement.html#formatNumberLocale](../symbols/JXG.GeometryElement.html#formatNumberLocale)formatNumberLocale, [../symbols/JXG.GeometryElement.html#fullUpdate](../symbols/JXG.GeometryElement.html#fullUpdate)fullUpdate, [../symbols/JXG.GeometryElement.html#generatePolynomial](../symbols/JXG.GeometryElement.html#generatePolynomial)generatePolynomial, [../symbols/JXG.GeometryElement.html#getAttribute](../symbols/JXG.GeometryElement.html#getAttribute)getAttribute, [../symbols/JXG.GeometryElement.html#getAttributes](../symbols/JXG.GeometryElement.html#getAttributes)getAttributes, [../symbols/JXG.GeometryElement.html#getLabelAnchor](../symbols/JXG.GeometryElement.html#getLabelAnchor)getLabelAnchor, [../symbols/JXG.GeometryElement.html#getName](../symbols/JXG.GeometryElement.html#getName)getName, [../symbols/JXG.GeometryElement.html#getParents](../symbols/JXG.GeometryElement.html#getParents)getParents, [../symbols/JXG.GeometryElement.html#getProperty](../symbols/JXG.GeometryElement.html#getProperty)getProperty, [../symbols/JXG.GeometryElement.html#getSnapSizes](../symbols/JXG.GeometryElement.html#getSnapSizes)getSnapSizes, [../symbols/JXG.GeometryElement.html#getTextAnchor](../symbols/JXG.GeometryElement.html#getTextAnchor)getTextAnchor, [../symbols/JXG.GeometryElement.html#getType](../symbols/JXG.GeometryElement.html#getType)getType, [../symbols/JXG.GeometryElement.html#handleSnapToGrid](../symbols/JXG.GeometryElement.html#handleSnapToGrid)handleSnapToGrid, [../symbols/JXG.GeometryElement.html#hide](../symbols/JXG.GeometryElement.html#hide)hide, [../symbols/JXG.GeometryElement.html#hideElement](../symbols/JXG.GeometryElement.html#hideElement)hideElement, [../symbols/JXG.GeometryElement.html#noHighlight](../symbols/JXG.GeometryElement.html#noHighlight)noHighlight, [../symbols/JXG.GeometryElement.html#normalize](../symbols/JXG.GeometryElement.html#normalize)normalize, [../symbols/JXG.GeometryElement.html#prepareUpdate](../symbols/JXG.GeometryElement.html#prepareUpdate)prepareUpdate, [../symbols/JXG.GeometryElement.html#remove](../symbols/JXG.GeometryElement.html#remove)remove, [../symbols/JXG.GeometryElement.html#removeAllTicks](../symbols/JXG.GeometryElement.html#removeAllTicks)removeAllTicks, [../symbols/JXG.GeometryElement.html#removeChild](../symbols/JXG.GeometryElement.html#removeChild)removeChild, [../symbols/JXG.GeometryElement.html#removeDescendants](../symbols/JXG.GeometryElement.html#removeDescendants)removeDescendants, [../symbols/JXG.GeometryElement.html#removeTicks](../symbols/JXG.GeometryElement.html#removeTicks)removeTicks, [../symbols/JXG.GeometryElement.html#resolveShortcuts](../symbols/JXG.GeometryElement.html#resolveShortcuts)resolveShortcuts, [../symbols/JXG.GeometryElement.html#setArrow](../symbols/JXG.GeometryElement.html#setArrow)setArrow, [../symbols/JXG.GeometryElement.html#setAttribute](../symbols/JXG.GeometryElement.html#setAttribute)setAttribute, [../symbols/JXG.GeometryElement.html#setDash](../symbols/JXG.GeometryElement.html#setDash)setDash, [../symbols/JXG.GeometryElement.html#setDisplayRendNode](../symbols/JXG.GeometryElement.html#setDisplayRendNode)setDisplayRendNode, [../symbols/JXG.GeometryElement.html#setLabel](../symbols/JXG.GeometryElement.html#setLabel)setLabel, [../symbols/JXG.GeometryElement.html#setLabelText](../symbols/JXG.GeometryElement.html#setLabelText)setLabelText, [../symbols/JXG.GeometryElement.html#setName](../symbols/JXG.GeometryElement.html#setName)setName, [../symbols/JXG.GeometryElement.html#setParents](../symbols/JXG.GeometryElement.html#setParents)setParents, [../symbols/JXG.GeometryElement.html#setPosition](../symbols/JXG.GeometryElement.html#setPosition)setPosition, [../symbols/JXG.GeometryElement.html#setPositionDirectly](../symbols/JXG.GeometryElement.html#setPositionDirectly)setPositionDirectly, [../symbols/JXG.GeometryElement.html#setProperty](../symbols/JXG.GeometryElement.html#setProperty)setProperty, [../symbols/JXG.GeometryElement.html#show](../symbols/JXG.GeometryElement.html#show)show, [../symbols/JXG.GeometryElement.html#showElement](../symbols/JXG.GeometryElement.html#showElement)showElement, [../symbols/JXG.GeometryElement.html#snapToPoints](../symbols/JXG.GeometryElement.html#snapToPoints)snapToPoints, [../symbols/JXG.GeometryElement.html#updateVisibility](../symbols/JXG.GeometryElement.html#updateVisibility)updateVisibility, [../symbols/JXG.GeometryElement.html#useLocale](../symbols/JXG.GeometryElement.html#useLocale)useLocale
Methods borrowed from class [../symbols/JXG.CoordsElement.html](../symbols/JXG.CoordsElement.html)JXG.CoordsElement: [../symbols/JXG.CoordsElement.html#_anim](../symbols/JXG.CoordsElement.html#_anim)_anim, [../symbols/JXG.CoordsElement.html#addAnchor](../symbols/JXG.CoordsElement.html#addAnchor)addAnchor, [../symbols/JXG.CoordsElement.html#addConstraint](../symbols/JXG.CoordsElement.html#addConstraint)addConstraint, [../symbols/JXG.CoordsElement.html#Coords](../symbols/JXG.CoordsElement.html#Coords)Coords, [../symbols/JXG.CoordsElement.html#Dist](../symbols/JXG.CoordsElement.html#Dist)Dist, [../symbols/JXG.CoordsElement.html#findClosestSnapValue](../symbols/JXG.CoordsElement.html#findClosestSnapValue)findClosestSnapValue, [../symbols/JXG.CoordsElement.html#free](../symbols/JXG.CoordsElement.html#free)free, [../symbols/JXG.CoordsElement.html#handleAttractors](../symbols/JXG.CoordsElement.html#handleAttractors)handleAttractors, [../symbols/JXG.CoordsElement.html#handleSnapToPoints](../symbols/JXG.CoordsElement.html#handleSnapToPoints)handleSnapToPoints, [../symbols/JXG.CoordsElement.html#makeGlider](../symbols/JXG.CoordsElement.html#makeGlider)makeGlider, [../symbols/JXG.CoordsElement.html#moveAlong](../symbols/JXG.CoordsElement.html#moveAlong)moveAlong, [../symbols/JXG.CoordsElement.html#moveAlongES6](../symbols/JXG.CoordsElement.html#moveAlongES6)moveAlongES6, [../symbols/JXG.CoordsElement.html#moveTo](../symbols/JXG.CoordsElement.html#moveTo)moveTo, [../symbols/JXG.CoordsElement.html#moveToES6](../symbols/JXG.CoordsElement.html#moveToES6)moveToES6, [../symbols/JXG.CoordsElement.html#popSlideObject](../symbols/JXG.CoordsElement.html#popSlideObject)popSlideObject, [../symbols/JXG.CoordsElement.html#setGliderPosition](../symbols/JXG.CoordsElement.html#setGliderPosition)setGliderPosition, [../symbols/JXG.CoordsElement.html#setPositionByTransform](../symbols/JXG.CoordsElement.html#setPositionByTransform)setPositionByTransform, [../symbols/JXG.CoordsElement.html#updateConstraint](../symbols/JXG.CoordsElement.html#updateConstraint)updateConstraint, [../symbols/JXG.CoordsElement.html#updateCoords](../symbols/JXG.CoordsElement.html#updateCoords)updateCoords, [../symbols/JXG.CoordsElement.html#updateGlider](../symbols/JXG.CoordsElement.html#updateGlider)updateGlider, [../symbols/JXG.CoordsElement.html#updateGliderFromParent](../symbols/JXG.CoordsElement.html#updateGliderFromParent)updateGliderFromParent, [../symbols/JXG.CoordsElement.html#updateTransform](../symbols/JXG.CoordsElement.html#updateTransform)updateTransform, [../symbols/JXG.CoordsElement.html#visit](../symbols/JXG.CoordsElement.html#visit)visit, [../symbols/JXG.CoordsElement.html#visitES6](../symbols/JXG.CoordsElement.html#visitES6)visitES6, [../symbols/JXG.CoordsElement.html#X](../symbols/JXG.CoordsElement.html#X)X, [../symbols/JXG.CoordsElement.html#XEval](../symbols/JXG.CoordsElement.html#XEval)XEval, [../symbols/JXG.CoordsElement.html#Y](../symbols/JXG.CoordsElement.html#Y)Y, [../symbols/JXG.CoordsElement.html#YEval](../symbols/JXG.CoordsElement.html#YEval)YEval, [../symbols/JXG.CoordsElement.html#Z](../symbols/JXG.CoordsElement.html#Z)Z, [../symbols/JXG.CoordsElement.html#ZEval](../symbols/JXG.CoordsElement.html#ZEval)ZEval

Events borrowed from class [../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement: [../symbols/JXG.GeometryElement.html#event:attribute](../symbols/JXG.GeometryElement.html#event:attribute)attribute, [../symbols/JXG.GeometryElement.html#event:attribute:key](../symbols/JXG.GeometryElement.html#event:attribute:key)attribute:key, [../symbols/JXG.GeometryElement.html#event:down](../symbols/JXG.GeometryElement.html#event:down)down, [../symbols/JXG.GeometryElement.html#event:drag](../symbols/JXG.GeometryElement.html#event:drag)drag, [../symbols/JXG.GeometryElement.html#event:keydrag](../symbols/JXG.GeometryElement.html#event:keydrag)keydrag, [../symbols/JXG.GeometryElement.html#event:mousedown](../symbols/JXG.GeometryElement.html#event:mousedown)mousedown, [../symbols/JXG.GeometryElement.html#event:mousedrag](../symbols/JXG.GeometryElement.html#event:mousedrag)mousedrag, [../symbols/JXG.GeometryElement.html#event:mousemove](../symbols/JXG.GeometryElement.html#event:mousemove)mousemove, [../symbols/JXG.GeometryElement.html#event:mouseout](../symbols/JXG.GeometryElement.html#event:mouseout)mouseout, [../symbols/JXG.GeometryElement.html#event:mouseover](../symbols/JXG.GeometryElement.html#event:mouseover)mouseover, [../symbols/JXG.GeometryElement.html#event:mouseup](../symbols/JXG.GeometryElement.html#event:mouseup)mouseup, [../symbols/JXG.GeometryElement.html#event:move](../symbols/JXG.GeometryElement.html#event:move)move, [../symbols/JXG.GeometryElement.html#event:out](../symbols/JXG.GeometryElement.html#event:out)out, [../symbols/JXG.GeometryElement.html#event:over](../symbols/JXG.GeometryElement.html#event:over)over, [../symbols/JXG.GeometryElement.html#event:pendown](../symbols/JXG.GeometryElement.html#event:pendown)pendown, [../symbols/JXG.GeometryElement.html#event:pendrag](../symbols/JXG.GeometryElement.html#event:pendrag)pendrag, [../symbols/JXG.GeometryElement.html#event:penup](../symbols/JXG.GeometryElement.html#event:penup)penup, [../symbols/JXG.GeometryElement.html#event:touchdown](../symbols/JXG.GeometryElement.html#event:touchdown)touchdown, [../symbols/JXG.GeometryElement.html#event:touchdrag](../symbols/JXG.GeometryElement.html#event:touchdrag)touchdrag, [../symbols/JXG.GeometryElement.html#event:touchup](../symbols/JXG.GeometryElement.html#event:touchup)touchup, [../symbols/JXG.GeometryElement.html#event:up](../symbols/JXG.GeometryElement.html#event:up)up

Element Detail

**Measurement**

This element has no direct constructor. To create an instance of this element you have to call [../symbols/JXG.Board.html#create](../symbols/JXG.Board.html#create)JXG.Board#create
with type "measurement".

Possible parent array combinations are:

{[../symbols/Point.html](../symbols/Point.html)Point|Array} **x**
{[../symbols/Point.html](../symbols/Point.html)Point|Array} **y**
{Array} **expression**

Here, expression is a prefix expression, see [../symbols/JXG.PrefixParser.html](../symbols/JXG.PrefixParser.html)JXG.PrefixParser.

Throws:

{Exception}  ****

If the element cannot be constructed with the given parent objects an exception is thrown.

Examples:

var p1 = board.create('point', [1, 1]);
var p2 = board.create('point', [1, 3]);
var ci1 = board.create('circle', [p1, p2]);

var m1 = board.create('measurement', [1, -2, ['Area', ci1]], {
visible: true,
prefix: 'area: ',
baseUnit: 'cm'
});

var m2 = board.create('measurement', [1, -4, ['Radius', ci1]], {
prefix: 'radius: ',
baseUnit: 'cm'
});

```

```

var p1 = board.create('point', [1, 1]);
var p2 = board.create('point', [1, 3]);
var ci1 = board.create('circle', [p1, p2]);
var seg = board.create('segment', [[-2,-3], [-2, 3]], { firstArrow: true, lastArrow: true});
var sli = board.create('slider', [[-4, 4], [-1.5, 4], [-10, 1, 10]], {name:'a'});

var m1 = board.create('measurement', [-6, -2, ['Radius', ci1]], {
prefix: 'm1: ',
baseUnit: 'cm'
});

var m2 = board.create('measurement', [-6, -4, ['L', seg]], {
prefix: 'm2: ',
baseUnit: 'cm'
});

var m3 = board.create('measurement', [-6, -6, ['V', sli]], {
prefix: 'm3: ',
baseUnit: 'cm',
dim: 1
});

var m4 = board.create('measurement', [2, -6,
['+', ['V', m1], ['V', m2], ['V', m3]]
], {
prefix: 'm4: ',
baseUnit: 'cm'
});

```

```

Attribute Detail

{String}
**baseUnit**

This specifies the unit of measurement in dimension 1 (e.g. length).
A power is automatically added to the string.
If you want to use different units for each dimension, see [../symbols/Measurement.html#units](../symbols/Measurement.html#units)Measurement#units.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

var p1 = board.create("point", [0,1]),
p2 = board.create("point", [3,1]),
c = board.create("circle", [p1, p2]);

board.create("measurement", [-2, -3, ["Perimeter", c]], {
baseUnit: " m"
});
board.create("measurement", [1, -3, ["Area", c]], {
baseUnit: " m"
});

```

```

See:

[../symbols/Measurement.html#units](../symbols/Measurement.html#units)Measurement#units

Default Value:

''

{Number|'coords'|'direction'}
**dim**

Dimension of the measured data. This measurement can only be combined with a measurement of a suitable dimension.
Overwrites the dimension returned by the Dimension() method.
Normally, the default value null is used here to automatically determine the dimension.

However, if the coordinates or a direction vector are measured, the value is usually returned as an array.
To tell the measurement that the function [../symbols/Measurement.html#formatCoords](../symbols/Measurement.html#formatCoords)Measurement#formatCoords or [../symbols/Measurement.html#formatDirection](../symbols/Measurement.html#formatDirection)Measurement#formatDirection should be used
to display the array properly, 'coords' or 'direction' must be specified here.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/Measurement.html#formatCoords](../symbols/Measurement.html#formatCoords)Measurement#formatCoords

[../symbols/Measurement.html#formatDirection](../symbols/Measurement.html#formatDirection)Measurement#formatDirection

Default Value:

null

{Function}
**formatCoords**

Function to format coordinates. Does only have an effect, if [../symbols/Measurement.html#dim](../symbols/Measurement.html#dim)Measurement#dim is set to 'coords'.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

var p = board.create("point", [-2, 0]);

board.create("measurement", [0, -3, ["Coords", p]], {
dim: 'coords',
formatCoords: function (_,x,y,z) {
if (parseFloat(z) !== 1)
return 'Infinit coords';
else
return '(' + x + ' | ' + y + ')';
}
});

```

```

See:

[../symbols/Measurement.html#dim](../symbols/Measurement.html#dim)Measurement#dim

{Function}
**formatDirection**

Function to format direction vector. Does only have an effect, if [../symbols/Measurement.html#dim](../symbols/Measurement.html#dim)Measurement#dim is set to 'direction'.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

var p1 = board.create("point", [0,1]),
p2 = board.create("point", [3,1]),
s = board.create("segment", [p1, p2]);

board.create("measurement", [0, -2, ["Direction", s]], {
dim: 'direction',
formatDirection: function (self,x,y) {
return '\\[\\frac{' + x + '}{' + y + '} = ' +
(!isFinite(x/y) ? '\\infty' : JXG.toFixed(x/y, self.visProp.digits)) +
'\\]';
},
useMathJax: true
});

```

```

{String}
**prefix**

String that is displayed before the measurement and its unit.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/Measurement.html#showPrefix](../symbols/Measurement.html#showPrefix)Measurement#showPrefix

Default Value:

''

{Boolean}
**showPrefix**

Determines whether a prefix is displayed before the measurement value and unit.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/Measurement.html#prefix](../symbols/Measurement.html#prefix)Measurement#prefix

Default Value:

true

{Boolean}
**showSuffix**

Determines whether a suffix is displayed after the measurement value and unit.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/Measurement.html#suffix](../symbols/Measurement.html#suffix)Measurement#suffix

Default Value:

true

{String}
**suffix**

String that is displayed after the measurement and its unit.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/Measurement.html#showSuffix](../symbols/Measurement.html#showSuffix)Measurement#showSuffix

Default Value:

''

{Object}
**units**

This attribute expects an object that has the dimension numbers as keys (as integer or in the form of 'dimxx')
and assigns a string to each dimension.
If a dimension has no specification, [../symbols/Measurement.html#baseUnit](../symbols/Measurement.html#baseUnit)Measurement#baseUnit is used.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

var p1 = board.create("point", [0,1]),
p2 = board.create("point", [3,1]),
c = board.create("circle", [p1, p2]);

board.create("measurement", [-3, -3, ["Perimeter", c]], {
baseUnit: " m",
units: {
1: " length unit",
2: " area unit"
},
});
board.create("measurement", [1, -3, ["Area", c]], {
baseUnit: " m",
units: {
dim1: " length unit",
dim2: " area unit"
},
});

```

```

See:

[../symbols/Measurement.html#baseUnit](../symbols/Measurement.html#baseUnit)Measurement#baseUnit

Attributes borrowed from other Elements

Attributes borrowed from class [../symbols/Text.html](../symbols/Text.html)Text: [../symbols/Text.html#anchor](../symbols/Text.html#anchor)anchor, [../symbols/Text.html#anchorX](../symbols/Text.html#anchorX)anchorX, [../symbols/Text.html#anchorY](../symbols/Text.html#anchorY)anchorY, [../symbols/Text.html#attractors](../symbols/Text.html#attractors)attractors, [../symbols/Text.html#cssClass](../symbols/Text.html#cssClass)cssClass, [../symbols/Text.html#cssDefaultStyle](../symbols/Text.html#cssDefaultStyle)cssDefaultStyle, [../symbols/Text.html#cssStyle](../symbols/Text.html#cssStyle)cssStyle, [../symbols/Text.html#digits](../symbols/Text.html#digits)digits, [../symbols/Text.html#display](../symbols/Text.html#display)display, [../symbols/Text.html#dragArea](../symbols/Text.html#dragArea)dragArea, [../symbols/Text.html#fontSize](../symbols/Text.html#fontSize)fontSize, [../symbols/Text.html#fontUnit](../symbols/Text.html#fontUnit)fontUnit, [../symbols/Text.html#formatNumber](../symbols/Text.html#formatNumber)formatNumber, [../symbols/Text.html#highlightCssClass](../symbols/Text.html#highlightCssClass)highlightCssClass, [../symbols/Text.html#highlightCssDefaultStyle](../symbols/Text.html#highlightCssDefaultStyle)highlightCssDefaultStyle, [../symbols/Text.html#highlightCssStyle](../symbols/Text.html#highlightCssStyle)highlightCssStyle, [../symbols/Text.html#intl](../symbols/Text.html#intl)intl, [../symbols/Text.html#isLabel](../symbols/Text.html#isLabel)isLabel, [../symbols/Text.html#katexMacros](../symbols/Text.html#katexMacros)katexMacros, [../symbols/Text.html#parse](../symbols/Text.html#parse)parse, [../symbols/Text.html#rotate](../symbols/Text.html#rotate)rotate, [../symbols/Text.html#snapSizeX](../symbols/Text.html#snapSizeX)snapSizeX, [../symbols/Text.html#snapSizeY](../symbols/Text.html#snapSizeY)snapSizeY, [../symbols/Text.html#toFraction](../symbols/Text.html#toFraction)toFraction, [../symbols/Text.html#useASCIIMathML](../symbols/Text.html#useASCIIMathML)useASCIIMathML, [../symbols/Text.html#useCaja](../symbols/Text.html#useCaja)useCaja, [../symbols/Text.html#useKatex](../symbols/Text.html#useKatex)useKatex, [../symbols/Text.html#useMathJax](../symbols/Text.html#useMathJax)useMathJax, [../symbols/Text.html#visible](../symbols/Text.html#visible)visible
Attributes borrowed from class [../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement: [../symbols/JXG.GeometryElement.html#aria](../symbols/JXG.GeometryElement.html#aria)aria, [../symbols/JXG.GeometryElement.html#dash](../symbols/JXG.GeometryElement.html#dash)dash, [../symbols/JXG.GeometryElement.html#dashScale](../symbols/JXG.GeometryElement.html#dashScale)dashScale, [../symbols/JXG.GeometryElement.html#draft](../symbols/JXG.GeometryElement.html#draft)draft, [../symbols/JXG.GeometryElement.html#dragToTopOfLayer](../symbols/JXG.GeometryElement.html#dragToTopOfLayer)dragToTopOfLayer, [../symbols/JXG.GeometryElement.html#element3D](../symbols/JXG.GeometryElement.html#element3D)element3D, [../symbols/JXG.GeometryElement.html#fillColor](../symbols/JXG.GeometryElement.html#fillColor)fillColor, [../symbols/JXG.GeometryElement.html#fillOpacity](../symbols/JXG.GeometryElement.html#fillOpacity)fillOpacity, [../symbols/JXG.GeometryElement.html#fixed](../symbols/JXG.GeometryElement.html#fixed)fixed, [../symbols/JXG.GeometryElement.html#frozen](../symbols/JXG.GeometryElement.html#frozen)frozen, [../symbols/JXG.GeometryElement.html#gradient](../symbols/JXG.GeometryElement.html#gradient)gradient, [../symbols/JXG.GeometryElement.html#gradientAngle](../symbols/JXG.GeometryElement.html#gradientAngle)gradientAngle, [../symbols/JXG.GeometryElement.html#gradientCX](../symbols/JXG.GeometryElement.html#gradientCX)gradientCX, [../symbols/JXG.GeometryElement.html#gradientCY](../symbols/JXG.GeometryElement.html#gradientCY)gradientCY, [../symbols/JXG.GeometryElement.html#gradientEndOffset](../symbols/JXG.GeometryElement.html#gradientEndOffset)gradientEndOffset, [../symbols/JXG.GeometryElement.html#gradientFR](../symbols/JXG.GeometryElement.html#gradientFR)gradientFR, [../symbols/JXG.GeometryElement.html#gradientFX](../symbols/JXG.GeometryElement.html#gradientFX)gradientFX, [../symbols/JXG.GeometryElement.html#gradientFY](../symbols/JXG.GeometryElement.html#gradientFY)gradientFY, [../symbols/JXG.GeometryElement.html#gradientR](../symbols/JXG.GeometryElement.html#gradientR)gradientR, [../symbols/JXG.GeometryElement.html#gradientSecondColor](../symbols/JXG.GeometryElement.html#gradientSecondColor)gradientSecondColor, [../symbols/JXG.GeometryElement.html#gradientSecondOpacity](../symbols/JXG.GeometryElement.html#gradientSecondOpacity)gradientSecondOpacity, [../symbols/JXG.GeometryElement.html#gradientStartOffset](../symbols/JXG.GeometryElement.html#gradientStartOffset)gradientStartOffset, [../symbols/JXG.GeometryElement.html#highlight](../symbols/JXG.GeometryElement.html#highlight)highlight, [../symbols/JXG.GeometryElement.html#highlightFillColor](../symbols/JXG.GeometryElement.html#highlightFillColor)highlightFillColor, [../symbols/JXG.GeometryElement.html#highlightFillOpacity](../symbols/JXG.GeometryElement.html#highlightFillOpacity)highlightFillOpacity, [../symbols/JXG.GeometryElement.html#highlightStrokeColor](../symbols/JXG.GeometryElement.html#highlightStrokeColor)highlightStrokeColor, [../symbols/JXG.GeometryElement.html#highlightStrokeOpacity](../symbols/JXG.GeometryElement.html#highlightStrokeOpacity)highlightStrokeOpacity, [../symbols/JXG.GeometryElement.html#highlightStrokeWidth](../symbols/JXG.GeometryElement.html#highlightStrokeWidth)highlightStrokeWidth, [../symbols/JXG.GeometryElement.html#ignoreForLabelAutoposition](../symbols/JXG.GeometryElement.html#ignoreForLabelAutoposition)ignoreForLabelAutoposition, [../symbols/JXG.GeometryElement.html#layer](../symbols/JXG.GeometryElement.html#layer)layer, [../symbols/JXG.GeometryElement.html#lineCap](../symbols/JXG.GeometryElement.html#lineCap)lineCap, [../symbols/JXG.GeometryElement.html#needsRegularUpdate](../symbols/JXG.GeometryElement.html#needsRegularUpdate)needsRegularUpdate, [../symbols/JXG.GeometryElement.html#nonnegativeOnly](../symbols/JXG.GeometryElement.html#nonnegativeOnly)nonnegativeOnly, [../symbols/JXG.GeometryElement.html#precision](../symbols/JXG.GeometryElement.html#precision)precision, [../symbols/JXG.GeometryElement.html#priv](../symbols/JXG.GeometryElement.html#priv)priv, [../symbols/JXG.GeometryElement.html#rotatable](../symbols/JXG.GeometryElement.html#rotatable)rotatable, [../symbols/JXG.GeometryElement.html#scalable](../symbols/JXG.GeometryElement.html#scalable)scalable, [../symbols/JXG.GeometryElement.html#shadow](../symbols/JXG.GeometryElement.html#shadow)shadow, [../symbols/JXG.GeometryElement.html#snapToGrid](../symbols/JXG.GeometryElement.html#snapToGrid)snapToGrid, [../symbols/JXG.GeometryElement.html#strokeColor](../symbols/JXG.GeometryElement.html#strokeColor)strokeColor, [../symbols/JXG.GeometryElement.html#strokeOpacity](../symbols/JXG.GeometryElement.html#strokeOpacity)strokeOpacity, [../symbols/JXG.GeometryElement.html#strokeWidth](../symbols/JXG.GeometryElement.html#strokeWidth)strokeWidth, [../symbols/JXG.GeometryElement.html#tabindex](../symbols/JXG.GeometryElement.html#tabindex)tabindex, [../symbols/JXG.GeometryElement.html#trace](../symbols/JXG.GeometryElement.html#trace)trace, [../symbols/JXG.GeometryElement.html#traceAttributes](../symbols/JXG.GeometryElement.html#traceAttributes)traceAttributes, [../symbols/JXG.GeometryElement.html#transitionDuration](../symbols/JXG.GeometryElement.html#transitionDuration)transitionDuration, [../symbols/JXG.GeometryElement.html#transitionProperties](../symbols/JXG.GeometryElement.html#transitionProperties)transitionProperties, [../symbols/JXG.GeometryElement.html#withLabel](../symbols/JXG.GeometryElement.html#withLabel)withLabel

Fields borrowed from other Elements

Fields borrowed from class [../symbols/JXG.Text.html](../symbols/JXG.Text.html)JXG.Text: [../symbols/JXG.Text.html#size](../symbols/JXG.Text.html#size)size
Fields borrowed from class [../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement: [../symbols/JXG.GeometryElement.html#_org_type](../symbols/JXG.GeometryElement.html#_org_type)_org_type, [../symbols/JXG.GeometryElement.html#_pos](../symbols/JXG.GeometryElement.html#_pos)_pos, [../symbols/JXG.GeometryElement.html#ancestors](../symbols/JXG.GeometryElement.html#ancestors)ancestors, [../symbols/JXG.GeometryElement.html#baseElement](../symbols/JXG.GeometryElement.html#baseElement)baseElement, [../symbols/JXG.GeometryElement.html#board](../symbols/JXG.GeometryElement.html#board)board, [../symbols/JXG.GeometryElement.html#childElements](../symbols/JXG.GeometryElement.html#childElements)childElements, [../symbols/JXG.GeometryElement.html#descendants](../symbols/JXG.GeometryElement.html#descendants)descendants, [../symbols/JXG.GeometryElement.html#dump](../symbols/JXG.GeometryElement.html#dump)dump, [../symbols/JXG.GeometryElement.html#elementClass](../symbols/JXG.GeometryElement.html#elementClass)elementClass, [../symbols/JXG.GeometryElement.html#elType](../symbols/JXG.GeometryElement.html#elType)elType, [../symbols/JXG.GeometryElement.html#hasLabel](../symbols/JXG.GeometryElement.html#hasLabel)hasLabel, [../symbols/JXG.GeometryElement.html#highlighted](../symbols/JXG.GeometryElement.html#highlighted)highlighted, [../symbols/JXG.GeometryElement.html#id](../symbols/JXG.GeometryElement.html#id)id, [../symbols/JXG.GeometryElement.html#inherits](../symbols/JXG.GeometryElement.html#inherits)inherits, [../symbols/JXG.GeometryElement.html#isDraggable](../symbols/JXG.GeometryElement.html#isDraggable)isDraggable, [../symbols/JXG.GeometryElement.html#isReal](../symbols/JXG.GeometryElement.html#isReal)isReal, [../symbols/JXG.GeometryElement.html#lastDragTime](../symbols/JXG.GeometryElement.html#lastDragTime)lastDragTime, [../symbols/JXG.GeometryElement.html#methodMap](../symbols/JXG.GeometryElement.html#methodMap)methodMap, [../symbols/JXG.GeometryElement.html#mouseover](../symbols/JXG.GeometryElement.html#mouseover)mouseover, [../symbols/JXG.GeometryElement.html#name](../symbols/JXG.GeometryElement.html#name)name, [../symbols/JXG.GeometryElement.html#needsUpdate](../symbols/JXG.GeometryElement.html#needsUpdate)needsUpdate, [../symbols/JXG.GeometryElement.html#notExistingParents](../symbols/JXG.GeometryElement.html#notExistingParents)notExistingParents, [../symbols/JXG.GeometryElement.html#numTraces](../symbols/JXG.GeometryElement.html#numTraces)numTraces, [../symbols/JXG.GeometryElement.html#parents](../symbols/JXG.GeometryElement.html#parents)parents, [../symbols/JXG.GeometryElement.html#quadraticform](../symbols/JXG.GeometryElement.html#quadraticform)quadraticform, [../symbols/JXG.GeometryElement.html#rendNode](../symbols/JXG.GeometryElement.html#rendNode)rendNode, [../symbols/JXG.GeometryElement.html#stdform](../symbols/JXG.GeometryElement.html#stdform)stdform, [../symbols/JXG.GeometryElement.html#subs](../symbols/JXG.GeometryElement.html#subs)subs, [../symbols/JXG.GeometryElement.html#symbolic](../symbols/JXG.GeometryElement.html#symbolic)symbolic, [../symbols/JXG.GeometryElement.html#traces](../symbols/JXG.GeometryElement.html#traces)traces, [../symbols/JXG.GeometryElement.html#transformations](../symbols/JXG.GeometryElement.html#transformations)transformations, [../symbols/JXG.GeometryElement.html#type](../symbols/JXG.GeometryElement.html#type)type, [../symbols/JXG.GeometryElement.html#visProp](../symbols/JXG.GeometryElement.html#visProp)visProp, [../symbols/JXG.GeometryElement.html#visPropCalc](../symbols/JXG.GeometryElement.html#visPropCalc)visPropCalc
Fields borrowed from class [../symbols/JXG.CoordsElement.html](../symbols/JXG.CoordsElement.html)JXG.CoordsElement: [../symbols/JXG.CoordsElement.html#coords](../symbols/JXG.CoordsElement.html#coords)coords, [../symbols/JXG.CoordsElement.html#groups](../symbols/JXG.CoordsElement.html#groups)groups, [../symbols/JXG.CoordsElement.html#isConstrained](../symbols/JXG.CoordsElement.html#isConstrained)isConstrained, [../symbols/JXG.CoordsElement.html#needsUpdateFromParent](../symbols/JXG.CoordsElement.html#needsUpdateFromParent)needsUpdateFromParent, [../symbols/JXG.CoordsElement.html#onPolygon](../symbols/JXG.CoordsElement.html#onPolygon)onPolygon, [../symbols/JXG.CoordsElement.html#position](../symbols/JXG.CoordsElement.html#position)position, [../symbols/JXG.CoordsElement.html#slideObject](../symbols/JXG.CoordsElement.html#slideObject)slideObject, [../symbols/JXG.CoordsElement.html#slideObjects](../symbols/JXG.CoordsElement.html#slideObjects)slideObjects

Methods borrowed from other Elements

Methods borrowed from class [../symbols/JXG.Text.html](../symbols/JXG.Text.html)JXG.Text: [../symbols/JXG.Text.html#_createFctUpdateText](../symbols/JXG.Text.html#_createFctUpdateText)_createFctUpdateText, [../symbols/JXG.Text.html#_setText](../symbols/JXG.Text.html#_setText)_setText, [../symbols/JXG.Text.html#bounds](../symbols/JXG.Text.html#bounds)bounds, [../symbols/JXG.Text.html#calculateScore](../symbols/JXG.Text.html#calculateScore)calculateScore, [../symbols/JXG.Text.html#checkForSizeUpdate](../symbols/JXG.Text.html#checkForSizeUpdate)checkForSizeUpdate, [../symbols/JXG.Text.html#convertGeonext2CSS](../symbols/JXG.Text.html#convertGeonext2CSS)convertGeonext2CSS, [../symbols/JXG.Text.html#convertGeonextAndSketchometry2CSS](../symbols/JXG.Text.html#convertGeonextAndSketchometry2CSS)convertGeonextAndSketchometry2CSS, [../symbols/JXG.Text.html#convertSketchometry2CSS](../symbols/JXG.Text.html#convertSketchometry2CSS)convertSketchometry2CSS, [../symbols/JXG.Text.html#crudeSizeEstimate](../symbols/JXG.Text.html#crudeSizeEstimate)crudeSizeEstimate, [../symbols/JXG.Text.html#escapeTicks](../symbols/JXG.Text.html#escapeTicks)escapeTicks, [../symbols/JXG.Text.html#expandShortMath](../symbols/JXG.Text.html#expandShortMath)expandShortMath, [../symbols/JXG.Text.html#generateTerm](../symbols/JXG.Text.html#generateTerm)generateTerm, [../symbols/JXG.Text.html#getAnchorX](../symbols/JXG.Text.html#getAnchorX)getAnchorX, [../symbols/JXG.Text.html#getAnchorY](../symbols/JXG.Text.html#getAnchorY)getAnchorY, [../symbols/JXG.Text.html#getNumberOfConflicts](../symbols/JXG.Text.html#getNumberOfConflicts)getNumberOfConflicts, [../symbols/JXG.Text.html#getSize](../symbols/JXG.Text.html#getSize)getSize, [../symbols/JXG.Text.html#hasPoint](../symbols/JXG.Text.html#hasPoint)hasPoint, [../symbols/JXG.Text.html#notifyParents](../symbols/JXG.Text.html#notifyParents)notifyParents, [../symbols/JXG.Text.html#poorMansTeX](../symbols/JXG.Text.html#poorMansTeX)poorMansTeX, [../symbols/JXG.Text.html#replaceSub](../symbols/JXG.Text.html#replaceSub)replaceSub, [../symbols/JXG.Text.html#replaceSup](../symbols/JXG.Text.html#replaceSup)replaceSup, [../symbols/JXG.Text.html#setAutoPosition](../symbols/JXG.Text.html#setAutoPosition)setAutoPosition, [../symbols/JXG.Text.html#setCoords](../symbols/JXG.Text.html#setCoords)setCoords, [../symbols/JXG.Text.html#setText](../symbols/JXG.Text.html#setText)setText, [../symbols/JXG.Text.html#setTextJessieCode](../symbols/JXG.Text.html#setTextJessieCode)setTextJessieCode, [../symbols/JXG.Text.html#unescapeTicks](../symbols/JXG.Text.html#unescapeTicks)unescapeTicks, [../symbols/JXG.Text.html#update](../symbols/JXG.Text.html#update)update, [../symbols/JXG.Text.html#updateRenderer](../symbols/JXG.Text.html#updateRenderer)updateRenderer, [../symbols/JXG.Text.html#updateSize](../symbols/JXG.Text.html#updateSize)updateSize, [../symbols/JXG.Text.html#updateText](../symbols/JXG.Text.html#updateText)updateText, [../symbols/JXG.Text.html#utf8_decode](../symbols/JXG.Text.html#utf8_decode)utf8_decode, [../symbols/JXG.Text.html#valueTagToJessieCode](../symbols/JXG.Text.html#valueTagToJessieCode)valueTagToJessieCode
Methods borrowed from class [../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement: [../symbols/JXG.GeometryElement.html#_set](../symbols/JXG.GeometryElement.html#_set)_set, [../symbols/JXG.GeometryElement.html#addChild](../symbols/JXG.GeometryElement.html#addChild)addChild, [../symbols/JXG.GeometryElement.html#addDescendants](../symbols/JXG.GeometryElement.html#addDescendants)addDescendants, [../symbols/JXG.GeometryElement.html#addParents](../symbols/JXG.GeometryElement.html#addParents)addParents, [../symbols/JXG.GeometryElement.html#addParentsFromJCFunctions](../symbols/JXG.GeometryElement.html#addParentsFromJCFunctions)addParentsFromJCFunctions, [../symbols/JXG.GeometryElement.html#addRotation](../symbols/JXG.GeometryElement.html#addRotation)addRotation, [../symbols/JXG.GeometryElement.html#addTicks](../symbols/JXG.GeometryElement.html#addTicks)addTicks, [../symbols/JXG.GeometryElement.html#addTransform](../symbols/JXG.GeometryElement.html#addTransform)addTransform, [../symbols/JXG.GeometryElement.html#animate](../symbols/JXG.GeometryElement.html#animate)animate, [../symbols/JXG.GeometryElement.html#clearTrace](../symbols/JXG.GeometryElement.html#clearTrace)clearTrace, [../symbols/JXG.GeometryElement.html#cloneToBackground](../symbols/JXG.GeometryElement.html#cloneToBackground)cloneToBackground, [../symbols/JXG.GeometryElement.html#countChildren](../symbols/JXG.GeometryElement.html#countChildren)countChildren, [../symbols/JXG.GeometryElement.html#createGradient](../symbols/JXG.GeometryElement.html#createGradient)createGradient, [../symbols/JXG.GeometryElement.html#createLabel](../symbols/JXG.GeometryElement.html#createLabel)createLabel, [../symbols/JXG.GeometryElement.html#draggable](../symbols/JXG.GeometryElement.html#draggable)draggable, [../symbols/JXG.GeometryElement.html#eval](../symbols/JXG.GeometryElement.html#eval)eval, [../symbols/JXG.GeometryElement.html#evalVisProp](../symbols/JXG.GeometryElement.html#evalVisProp)evalVisProp, [../symbols/JXG.GeometryElement.html#formatNumberLocale](../symbols/JXG.GeometryElement.html#formatNumberLocale)formatNumberLocale, [../symbols/JXG.GeometryElement.html#fullUpdate](../symbols/JXG.GeometryElement.html#fullUpdate)fullUpdate, [../symbols/JXG.GeometryElement.html#generatePolynomial](../symbols/JXG.GeometryElement.html#generatePolynomial)generatePolynomial, [../symbols/JXG.GeometryElement.html#getAttribute](../symbols/JXG.GeometryElement.html#getAttribute)getAttribute, [../symbols/JXG.GeometryElement.html#getAttributes](../symbols/JXG.GeometryElement.html#getAttributes)getAttributes, [../symbols/JXG.GeometryElement.html#getLabelAnchor](../symbols/JXG.GeometryElement.html#getLabelAnchor)getLabelAnchor, [../symbols/JXG.GeometryElement.html#getName](../symbols/JXG.GeometryElement.html#getName)getName, [../symbols/JXG.GeometryElement.html#getParents](../symbols/JXG.GeometryElement.html#getParents)getParents, [../symbols/JXG.GeometryElement.html#getProperty](../symbols/JXG.GeometryElement.html#getProperty)getProperty, [../symbols/JXG.GeometryElement.html#getSnapSizes](../symbols/JXG.GeometryElement.html#getSnapSizes)getSnapSizes, [../symbols/JXG.GeometryElement.html#getTextAnchor](../symbols/JXG.GeometryElement.html#getTextAnchor)getTextAnchor, [../symbols/JXG.GeometryElement.html#getType](../symbols/JXG.GeometryElement.html#getType)getType, [../symbols/JXG.GeometryElement.html#handleSnapToGrid](../symbols/JXG.GeometryElement.html#handleSnapToGrid)handleSnapToGrid, [../symbols/JXG.GeometryElement.html#hide](../symbols/JXG.GeometryElement.html#hide)hide, [../symbols/JXG.GeometryElement.html#hideElement](../symbols/JXG.GeometryElement.html#hideElement)hideElement, [../symbols/JXG.GeometryElement.html#noHighlight](../symbols/JXG.GeometryElement.html#noHighlight)noHighlight, [../symbols/JXG.GeometryElement.html#normalize](../symbols/JXG.GeometryElement.html#normalize)normalize, [../symbols/JXG.GeometryElement.html#prepareUpdate](../symbols/JXG.GeometryElement.html#prepareUpdate)prepareUpdate, [../symbols/JXG.GeometryElement.html#remove](../symbols/JXG.GeometryElement.html#remove)remove, [../symbols/JXG.GeometryElement.html#removeAllTicks](../symbols/JXG.GeometryElement.html#removeAllTicks)removeAllTicks, [../symbols/JXG.GeometryElement.html#removeChild](../symbols/JXG.GeometryElement.html#removeChild)removeChild, [../symbols/JXG.GeometryElement.html#removeDescendants](../symbols/JXG.GeometryElement.html#removeDescendants)removeDescendants, [../symbols/JXG.GeometryElement.html#removeTicks](../symbols/JXG.GeometryElement.html#removeTicks)removeTicks, [../symbols/JXG.GeometryElement.html#resolveShortcuts](../symbols/JXG.GeometryElement.html#resolveShortcuts)resolveShortcuts, [../symbols/JXG.GeometryElement.html#setArrow](../symbols/JXG.GeometryElement.html#setArrow)setArrow, [../symbols/JXG.GeometryElement.html#setAttribute](../symbols/JXG.GeometryElement.html#setAttribute)setAttribute, [../symbols/JXG.GeometryElement.html#setDash](../symbols/JXG.GeometryElement.html#setDash)setDash, [../symbols/JXG.GeometryElement.html#setDisplayRendNode](../symbols/JXG.GeometryElement.html#setDisplayRendNode)setDisplayRendNode, [../symbols/JXG.GeometryElement.html#setLabel](../symbols/JXG.GeometryElement.html#setLabel)setLabel, [../symbols/JXG.GeometryElement.html#setLabelText](../symbols/JXG.GeometryElement.html#setLabelText)setLabelText, [../symbols/JXG.GeometryElement.html#setName](../symbols/JXG.GeometryElement.html#setName)setName, [../symbols/JXG.GeometryElement.html#setParents](../symbols/JXG.GeometryElement.html#setParents)setParents, [../symbols/JXG.GeometryElement.html#setPosition](../symbols/JXG.GeometryElement.html#setPosition)setPosition, [../symbols/JXG.GeometryElement.html#setPositionDirectly](../symbols/JXG.GeometryElement.html#setPositionDirectly)setPositionDirectly, [../symbols/JXG.GeometryElement.html#setProperty](../symbols/JXG.GeometryElement.html#setProperty)setProperty, [../symbols/JXG.GeometryElement.html#show](../symbols/JXG.GeometryElement.html#show)show, [../symbols/JXG.GeometryElement.html#showElement](../symbols/JXG.GeometryElement.html#showElement)showElement, [../symbols/JXG.GeometryElement.html#snapToPoints](../symbols/JXG.GeometryElement.html#snapToPoints)snapToPoints, [../symbols/JXG.GeometryElement.html#updateVisibility](../symbols/JXG.GeometryElement.html#updateVisibility)updateVisibility, [../symbols/JXG.GeometryElement.html#useLocale](../symbols/JXG.GeometryElement.html#useLocale)useLocale
Methods borrowed from class [../symbols/JXG.CoordsElement.html](../symbols/JXG.CoordsElement.html)JXG.CoordsElement: [../symbols/JXG.CoordsElement.html#_anim](../symbols/JXG.CoordsElement.html#_anim)_anim, [../symbols/JXG.CoordsElement.html#addAnchor](../symbols/JXG.CoordsElement.html#addAnchor)addAnchor, [../symbols/JXG.CoordsElement.html#addConstraint](../symbols/JXG.CoordsElement.html#addConstraint)addConstraint, [../symbols/JXG.CoordsElement.html#Coords](../symbols/JXG.CoordsElement.html#Coords)Coords, [../symbols/JXG.CoordsElement.html#Dist](../symbols/JXG.CoordsElement.html#Dist)Dist, [../symbols/JXG.CoordsElement.html#findClosestSnapValue](../symbols/JXG.CoordsElement.html#findClosestSnapValue)findClosestSnapValue, [../symbols/JXG.CoordsElement.html#free](../symbols/JXG.CoordsElement.html#free)free, [../symbols/JXG.CoordsElement.html#handleAttractors](../symbols/JXG.CoordsElement.html#handleAttractors)handleAttractors, [../symbols/JXG.CoordsElement.html#handleSnapToPoints](../symbols/JXG.CoordsElement.html#handleSnapToPoints)handleSnapToPoints, [../symbols/JXG.CoordsElement.html#makeGlider](../symbols/JXG.CoordsElement.html#makeGlider)makeGlider, [../symbols/JXG.CoordsElement.html#moveAlong](../symbols/JXG.CoordsElement.html#moveAlong)moveAlong, [../symbols/JXG.CoordsElement.html#moveAlongES6](../symbols/JXG.CoordsElement.html#moveAlongES6)moveAlongES6, [../symbols/JXG.CoordsElement.html#moveTo](../symbols/JXG.CoordsElement.html#moveTo)moveTo, [../symbols/JXG.CoordsElement.html#moveToES6](../symbols/JXG.CoordsElement.html#moveToES6)moveToES6, [../symbols/JXG.CoordsElement.html#popSlideObject](../symbols/JXG.CoordsElement.html#popSlideObject)popSlideObject, [../symbols/JXG.CoordsElement.html#setGliderPosition](../symbols/JXG.CoordsElement.html#setGliderPosition)setGliderPosition, [../symbols/JXG.CoordsElement.html#setPositionByTransform](../symbols/JXG.CoordsElement.html#setPositionByTransform)setPositionByTransform, [../symbols/JXG.CoordsElement.html#updateConstraint](../symbols/JXG.CoordsElement.html#updateConstraint)updateConstraint, [../symbols/JXG.CoordsElement.html#updateCoords](../symbols/JXG.CoordsElement.html#updateCoords)updateCoords, [../symbols/JXG.CoordsElement.html#updateGlider](../symbols/JXG.CoordsElement.html#updateGlider)updateGlider, [../symbols/JXG.CoordsElement.html#updateGliderFromParent](../symbols/JXG.CoordsElement.html#updateGliderFromParent)updateGliderFromParent, [../symbols/JXG.CoordsElement.html#updateTransform](../symbols/JXG.CoordsElement.html#updateTransform)updateTransform, [../symbols/JXG.CoordsElement.html#visit](../symbols/JXG.CoordsElement.html#visit)visit, [../symbols/JXG.CoordsElement.html#visitES6](../symbols/JXG.CoordsElement.html#visitES6)visitES6, [../symbols/JXG.CoordsElement.html#X](../symbols/JXG.CoordsElement.html#X)X, [../symbols/JXG.CoordsElement.html#XEval](../symbols/JXG.CoordsElement.html#XEval)XEval, [../symbols/JXG.CoordsElement.html#Y](../symbols/JXG.CoordsElement.html#Y)Y, [../symbols/JXG.CoordsElement.html#YEval](../symbols/JXG.CoordsElement.html#YEval)YEval, [../symbols/JXG.CoordsElement.html#Z](../symbols/JXG.CoordsElement.html#Z)Z, [../symbols/JXG.CoordsElement.html#ZEval](../symbols/JXG.CoordsElement.html#ZEval)ZEval

Events borrowed from other Elements

Events borrowed from class [../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement: [../symbols/JXG.GeometryElement.html#event:attribute](../symbols/JXG.GeometryElement.html#event:attribute)attribute, [../symbols/JXG.GeometryElement.html#event:attribute:key](../symbols/JXG.GeometryElement.html#event:attribute:key)attribute:key, [../symbols/JXG.GeometryElement.html#event:down](../symbols/JXG.GeometryElement.html#event:down)down, [../symbols/JXG.GeometryElement.html#event:drag](../symbols/JXG.GeometryElement.html#event:drag)drag, [../symbols/JXG.GeometryElement.html#event:keydrag](../symbols/JXG.GeometryElement.html#event:keydrag)keydrag, [../symbols/JXG.GeometryElement.html#event:mousedown](../symbols/JXG.GeometryElement.html#event:mousedown)mousedown, [../symbols/JXG.GeometryElement.html#event:mousedrag](../symbols/JXG.GeometryElement.html#event:mousedrag)mousedrag, [../symbols/JXG.GeometryElement.html#event:mousemove](../symbols/JXG.GeometryElement.html#event:mousemove)mousemove, [../symbols/JXG.GeometryElement.html#event:mouseout](../symbols/JXG.GeometryElement.html#event:mouseout)mouseout, [../symbols/JXG.GeometryElement.html#event:mouseover](../symbols/JXG.GeometryElement.html#event:mouseover)mouseover, [../symbols/JXG.GeometryElement.html#event:mouseup](../symbols/JXG.GeometryElement.html#event:mouseup)mouseup, [../symbols/JXG.GeometryElement.html#event:move](../symbols/JXG.GeometryElement.html#event:move)move, [../symbols/JXG.GeometryElement.html#event:out](../symbols/JXG.GeometryElement.html#event:out)out, [../symbols/JXG.GeometryElement.html#event:over](../symbols/JXG.GeometryElement.html#event:over)over, [../symbols/JXG.GeometryElement.html#event:pendown](../symbols/JXG.GeometryElement.html#event:pendown)pendown, [../symbols/JXG.GeometryElement.html#event:pendrag](../symbols/JXG.GeometryElement.html#event:pendrag)pendrag, [../symbols/JXG.GeometryElement.html#event:penup](../symbols/JXG.GeometryElement.html#event:penup)penup, [../symbols/JXG.GeometryElement.html#event:touchdown](../symbols/JXG.GeometryElement.html#event:touchdown)touchdown, [../symbols/JXG.GeometryElement.html#event:touchdrag](../symbols/JXG.GeometryElement.html#event:touchdrag)touchdrag, [../symbols/JXG.GeometryElement.html#event:touchup](../symbols/JXG.GeometryElement.html#event:touchup)touchup, [../symbols/JXG.GeometryElement.html#event:up](../symbols/JXG.GeometryElement.html#event:up)up

Documentation generated by [https://www.npmjs.com/package/jsdoc-toolkit](https://www.npmjs.com/package/jsdoc-toolkit)JsDoc Toolkit 2.4.0 on Wed Nov 19 2025 13:52:20 GMT+0100 (Mitteleuropäische Normalzeit)