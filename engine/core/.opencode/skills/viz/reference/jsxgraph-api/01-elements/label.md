#

Element Label

**[../symbols/JXG.CoordsElement.html](../symbols/JXG.CoordsElement.html)JXG.CoordsElement,JXG.GeometryElement**
↳ **[../symbols/JXG.Text.html](../symbols/JXG.Text.html)JXG.Text**
↳ **Label**

Labels are text objects tied to other elements like points, lines and curves.
Labels are handled internally by JSXGraph, only. There is NO constructor "board.create('label', ...)".

*Defined in: * [../symbols/src/src_base_text.js.html](../symbols/src/src_base_text.js.html)text.js.

Extends
[../symbols/JXG.Text.html](../symbols/JXG.Text.html)JXG.Text.

Element Summary

Constructor Attributes
Constructor Name and Description

**[../symbols/Label.html#constructor](../symbols/Label.html#constructor)Label**

Labels for points are positioned with the attributes [../symbols/Text.html#anchorX](../symbols/Text.html#anchorX)Text#anchorX, [../symbols/Text.html#anchorX](../symbols/Text.html#anchorX)Text#anchorX and [../symbols/Label.html#offset](../symbols/Label.html#offset)Label#offset.

Attributes Summary

Field Attributes
Field Name and Description

**[../symbols/Label.html#autoPosition](../symbols/Label.html#autoPosition)autoPosition**

Automatic position of label text.

**[../symbols/Label.html#autoPositionMaxDistance](../symbols/Label.html#autoPositionMaxDistance)autoPositionMaxDistance**

The auto position algorithm tries to put a label to a conflict-free
position around it's anchor element.

**[../symbols/Label.html#autoPositionMinDistance](../symbols/Label.html#autoPositionMinDistance)autoPositionMinDistance**

The auto position algorithm tries to put a label to a conflict-free
position around it's anchor element.

**[../symbols/Label.html#autoPositionWhitelist](../symbols/Label.html#autoPositionWhitelist)autoPositionWhitelist**

List of object ids which should be ignored on setting automatic position of label text.

**[../symbols/Label.html#distance](../symbols/Label.html#distance)distance**

Distance of the label from a path element, like line, circle, curve.

**[../symbols/Label.html#offset](../symbols/Label.html#offset)offset**

Label offset from label anchor.

**[../symbols/Label.html#position](../symbols/Label.html#position)position**

Point labels are positioned by setting Point#anchorX, Point#anchorY
and [../symbols/Label.html#offset](../symbols/Label.html#offset)Label#offset.

Methods borrowed from class [../symbols/JXG.Text.html](../symbols/JXG.Text.html)JXG.Text: [../symbols/JXG.Text.html#_createFctUpdateText](../symbols/JXG.Text.html#_createFctUpdateText)_createFctUpdateText, [../symbols/JXG.Text.html#_setText](../symbols/JXG.Text.html#_setText)_setText, [../symbols/JXG.Text.html#bounds](../symbols/JXG.Text.html#bounds)bounds, [../symbols/JXG.Text.html#calculateScore](../symbols/JXG.Text.html#calculateScore)calculateScore, [../symbols/JXG.Text.html#checkForSizeUpdate](../symbols/JXG.Text.html#checkForSizeUpdate)checkForSizeUpdate, [../symbols/JXG.Text.html#convertGeonext2CSS](../symbols/JXG.Text.html#convertGeonext2CSS)convertGeonext2CSS, [../symbols/JXG.Text.html#convertGeonextAndSketchometry2CSS](../symbols/JXG.Text.html#convertGeonextAndSketchometry2CSS)convertGeonextAndSketchometry2CSS, [../symbols/JXG.Text.html#convertSketchometry2CSS](../symbols/JXG.Text.html#convertSketchometry2CSS)convertSketchometry2CSS, [../symbols/JXG.Text.html#crudeSizeEstimate](../symbols/JXG.Text.html#crudeSizeEstimate)crudeSizeEstimate, [../symbols/JXG.Text.html#escapeTicks](../symbols/JXG.Text.html#escapeTicks)escapeTicks, [../symbols/JXG.Text.html#expandShortMath](../symbols/JXG.Text.html#expandShortMath)expandShortMath, [../symbols/JXG.Text.html#generateTerm](../symbols/JXG.Text.html#generateTerm)generateTerm, [../symbols/JXG.Text.html#getAnchorX](../symbols/JXG.Text.html#getAnchorX)getAnchorX, [../symbols/JXG.Text.html#getAnchorY](../symbols/JXG.Text.html#getAnchorY)getAnchorY, [../symbols/JXG.Text.html#getNumberOfConflicts](../symbols/JXG.Text.html#getNumberOfConflicts)getNumberOfConflicts, [../symbols/JXG.Text.html#getSize](../symbols/JXG.Text.html#getSize)getSize, [../symbols/JXG.Text.html#hasPoint](../symbols/JXG.Text.html#hasPoint)hasPoint, [../symbols/JXG.Text.html#notifyParents](../symbols/JXG.Text.html#notifyParents)notifyParents, [../symbols/JXG.Text.html#poorMansTeX](../symbols/JXG.Text.html#poorMansTeX)poorMansTeX, [../symbols/JXG.Text.html#replaceSub](../symbols/JXG.Text.html#replaceSub)replaceSub, [../symbols/JXG.Text.html#replaceSup](../symbols/JXG.Text.html#replaceSup)replaceSup, [../symbols/JXG.Text.html#setAutoPosition](../symbols/JXG.Text.html#setAutoPosition)setAutoPosition, [../symbols/JXG.Text.html#setCoords](../symbols/JXG.Text.html#setCoords)setCoords, [../symbols/JXG.Text.html#setText](../symbols/JXG.Text.html#setText)setText, [../symbols/JXG.Text.html#setTextJessieCode](../symbols/JXG.Text.html#setTextJessieCode)setTextJessieCode, [../symbols/JXG.Text.html#unescapeTicks](../symbols/JXG.Text.html#unescapeTicks)unescapeTicks, [../symbols/JXG.Text.html#update](../symbols/JXG.Text.html#update)update, [../symbols/JXG.Text.html#updateRenderer](../symbols/JXG.Text.html#updateRenderer)updateRenderer, [../symbols/JXG.Text.html#updateSize](../symbols/JXG.Text.html#updateSize)updateSize, [../symbols/JXG.Text.html#updateText](../symbols/JXG.Text.html#updateText)updateText, [../symbols/JXG.Text.html#utf8_decode](../symbols/JXG.Text.html#utf8_decode)utf8_decode, [../symbols/JXG.Text.html#valueTagToJessieCode](../symbols/JXG.Text.html#valueTagToJessieCode)valueTagToJessieCode
Methods borrowed from class [../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement: [../symbols/JXG.GeometryElement.html#_set](../symbols/JXG.GeometryElement.html#_set)_set, [../symbols/JXG.GeometryElement.html#addChild](../symbols/JXG.GeometryElement.html#addChild)addChild, [../symbols/JXG.GeometryElement.html#addDescendants](../symbols/JXG.GeometryElement.html#addDescendants)addDescendants, [../symbols/JXG.GeometryElement.html#addParents](../symbols/JXG.GeometryElement.html#addParents)addParents, [../symbols/JXG.GeometryElement.html#addParentsFromJCFunctions](../symbols/JXG.GeometryElement.html#addParentsFromJCFunctions)addParentsFromJCFunctions, [../symbols/JXG.GeometryElement.html#addRotation](../symbols/JXG.GeometryElement.html#addRotation)addRotation, [../symbols/JXG.GeometryElement.html#addTicks](../symbols/JXG.GeometryElement.html#addTicks)addTicks, [../symbols/JXG.GeometryElement.html#addTransform](../symbols/JXG.GeometryElement.html#addTransform)addTransform, [../symbols/JXG.GeometryElement.html#animate](../symbols/JXG.GeometryElement.html#animate)animate, [../symbols/JXG.GeometryElement.html#clearTrace](../symbols/JXG.GeometryElement.html#clearTrace)clearTrace, [../symbols/JXG.GeometryElement.html#cloneToBackground](../symbols/JXG.GeometryElement.html#cloneToBackground)cloneToBackground, [../symbols/JXG.GeometryElement.html#countChildren](../symbols/JXG.GeometryElement.html#countChildren)countChildren, [../symbols/JXG.GeometryElement.html#createGradient](../symbols/JXG.GeometryElement.html#createGradient)createGradient, [../symbols/JXG.GeometryElement.html#createLabel](../symbols/JXG.GeometryElement.html#createLabel)createLabel, [../symbols/JXG.GeometryElement.html#draggable](../symbols/JXG.GeometryElement.html#draggable)draggable, [../symbols/JXG.GeometryElement.html#eval](../symbols/JXG.GeometryElement.html#eval)eval, [../symbols/JXG.GeometryElement.html#evalVisProp](../symbols/JXG.GeometryElement.html#evalVisProp)evalVisProp, [../symbols/JXG.GeometryElement.html#formatNumberLocale](../symbols/JXG.GeometryElement.html#formatNumberLocale)formatNumberLocale, [../symbols/JXG.GeometryElement.html#fullUpdate](../symbols/JXG.GeometryElement.html#fullUpdate)fullUpdate, [../symbols/JXG.GeometryElement.html#generatePolynomial](../symbols/JXG.GeometryElement.html#generatePolynomial)generatePolynomial, [../symbols/JXG.GeometryElement.html#getAttribute](../symbols/JXG.GeometryElement.html#getAttribute)getAttribute, [../symbols/JXG.GeometryElement.html#getAttributes](../symbols/JXG.GeometryElement.html#getAttributes)getAttributes, [../symbols/JXG.GeometryElement.html#getLabelAnchor](../symbols/JXG.GeometryElement.html#getLabelAnchor)getLabelAnchor, [../symbols/JXG.GeometryElement.html#getName](../symbols/JXG.GeometryElement.html#getName)getName, [../symbols/JXG.GeometryElement.html#getParents](../symbols/JXG.GeometryElement.html#getParents)getParents, [../symbols/JXG.GeometryElement.html#getProperty](../symbols/JXG.GeometryElement.html#getProperty)getProperty, [../symbols/JXG.GeometryElement.html#getSnapSizes](../symbols/JXG.GeometryElement.html#getSnapSizes)getSnapSizes, [../symbols/JXG.GeometryElement.html#getTextAnchor](../symbols/JXG.GeometryElement.html#getTextAnchor)getTextAnchor, [../symbols/JXG.GeometryElement.html#getType](../symbols/JXG.GeometryElement.html#getType)getType, [../symbols/JXG.GeometryElement.html#handleSnapToGrid](../symbols/JXG.GeometryElement.html#handleSnapToGrid)handleSnapToGrid, [../symbols/JXG.GeometryElement.html#hide](../symbols/JXG.GeometryElement.html#hide)hide, [../symbols/JXG.GeometryElement.html#hideElement](../symbols/JXG.GeometryElement.html#hideElement)hideElement, [../symbols/JXG.GeometryElement.html#noHighlight](../symbols/JXG.GeometryElement.html#noHighlight)noHighlight, [../symbols/JXG.GeometryElement.html#normalize](../symbols/JXG.GeometryElement.html#normalize)normalize, [../symbols/JXG.GeometryElement.html#prepareUpdate](../symbols/JXG.GeometryElement.html#prepareUpdate)prepareUpdate, [../symbols/JXG.GeometryElement.html#remove](../symbols/JXG.GeometryElement.html#remove)remove, [../symbols/JXG.GeometryElement.html#removeAllTicks](../symbols/JXG.GeometryElement.html#removeAllTicks)removeAllTicks, [../symbols/JXG.GeometryElement.html#removeChild](../symbols/JXG.GeometryElement.html#removeChild)removeChild, [../symbols/JXG.GeometryElement.html#removeDescendants](../symbols/JXG.GeometryElement.html#removeDescendants)removeDescendants, [../symbols/JXG.GeometryElement.html#removeTicks](../symbols/JXG.GeometryElement.html#removeTicks)removeTicks, [../symbols/JXG.GeometryElement.html#resolveShortcuts](../symbols/JXG.GeometryElement.html#resolveShortcuts)resolveShortcuts, [../symbols/JXG.GeometryElement.html#setArrow](../symbols/JXG.GeometryElement.html#setArrow)setArrow, [../symbols/JXG.GeometryElement.html#setAttribute](../symbols/JXG.GeometryElement.html#setAttribute)setAttribute, [../symbols/JXG.GeometryElement.html#setDash](../symbols/JXG.GeometryElement.html#setDash)setDash, [../symbols/JXG.GeometryElement.html#setDisplayRendNode](../symbols/JXG.GeometryElement.html#setDisplayRendNode)setDisplayRendNode, [../symbols/JXG.GeometryElement.html#setLabel](../symbols/JXG.GeometryElement.html#setLabel)setLabel, [../symbols/JXG.GeometryElement.html#setLabelText](../symbols/JXG.GeometryElement.html#setLabelText)setLabelText, [../symbols/JXG.GeometryElement.html#setName](../symbols/JXG.GeometryElement.html#setName)setName, [../symbols/JXG.GeometryElement.html#setParents](../symbols/JXG.GeometryElement.html#setParents)setParents, [../symbols/JXG.GeometryElement.html#setPosition](../symbols/JXG.GeometryElement.html#setPosition)setPosition, [../symbols/JXG.GeometryElement.html#setPositionDirectly](../symbols/JXG.GeometryElement.html#setPositionDirectly)setPositionDirectly, [../symbols/JXG.GeometryElement.html#setProperty](../symbols/JXG.GeometryElement.html#setProperty)setProperty, [../symbols/JXG.GeometryElement.html#show](../symbols/JXG.GeometryElement.html#show)show, [../symbols/JXG.GeometryElement.html#showElement](../symbols/JXG.GeometryElement.html#showElement)showElement, [../symbols/JXG.GeometryElement.html#snapToPoints](../symbols/JXG.GeometryElement.html#snapToPoints)snapToPoints, [../symbols/JXG.GeometryElement.html#updateVisibility](../symbols/JXG.GeometryElement.html#updateVisibility)updateVisibility, [../symbols/JXG.GeometryElement.html#useLocale](../symbols/JXG.GeometryElement.html#useLocale)useLocale
Methods borrowed from class [../symbols/JXG.CoordsElement.html](../symbols/JXG.CoordsElement.html)JXG.CoordsElement: [../symbols/JXG.CoordsElement.html#_anim](../symbols/JXG.CoordsElement.html#_anim)_anim, [../symbols/JXG.CoordsElement.html#addAnchor](../symbols/JXG.CoordsElement.html#addAnchor)addAnchor, [../symbols/JXG.CoordsElement.html#addConstraint](../symbols/JXG.CoordsElement.html#addConstraint)addConstraint, [../symbols/JXG.CoordsElement.html#Coords](../symbols/JXG.CoordsElement.html#Coords)Coords, [../symbols/JXG.CoordsElement.html#Dist](../symbols/JXG.CoordsElement.html#Dist)Dist, [../symbols/JXG.CoordsElement.html#findClosestSnapValue](../symbols/JXG.CoordsElement.html#findClosestSnapValue)findClosestSnapValue, [../symbols/JXG.CoordsElement.html#free](../symbols/JXG.CoordsElement.html#free)free, [../symbols/JXG.CoordsElement.html#handleAttractors](../symbols/JXG.CoordsElement.html#handleAttractors)handleAttractors, [../symbols/JXG.CoordsElement.html#handleSnapToPoints](../symbols/JXG.CoordsElement.html#handleSnapToPoints)handleSnapToPoints, [../symbols/JXG.CoordsElement.html#makeGlider](../symbols/JXG.CoordsElement.html#makeGlider)makeGlider, [../symbols/JXG.CoordsElement.html#moveAlong](../symbols/JXG.CoordsElement.html#moveAlong)moveAlong, [../symbols/JXG.CoordsElement.html#moveAlongES6](../symbols/JXG.CoordsElement.html#moveAlongES6)moveAlongES6, [../symbols/JXG.CoordsElement.html#moveTo](../symbols/JXG.CoordsElement.html#moveTo)moveTo, [../symbols/JXG.CoordsElement.html#moveToES6](../symbols/JXG.CoordsElement.html#moveToES6)moveToES6, [../symbols/JXG.CoordsElement.html#popSlideObject](../symbols/JXG.CoordsElement.html#popSlideObject)popSlideObject, [../symbols/JXG.CoordsElement.html#setGliderPosition](../symbols/JXG.CoordsElement.html#setGliderPosition)setGliderPosition, [../symbols/JXG.CoordsElement.html#setPositionByTransform](../symbols/JXG.CoordsElement.html#setPositionByTransform)setPositionByTransform, [../symbols/JXG.CoordsElement.html#updateConstraint](../symbols/JXG.CoordsElement.html#updateConstraint)updateConstraint, [../symbols/JXG.CoordsElement.html#updateCoords](../symbols/JXG.CoordsElement.html#updateCoords)updateCoords, [../symbols/JXG.CoordsElement.html#updateGlider](../symbols/JXG.CoordsElement.html#updateGlider)updateGlider, [../symbols/JXG.CoordsElement.html#updateGliderFromParent](../symbols/JXG.CoordsElement.html#updateGliderFromParent)updateGliderFromParent, [../symbols/JXG.CoordsElement.html#updateTransform](../symbols/JXG.CoordsElement.html#updateTransform)updateTransform, [../symbols/JXG.CoordsElement.html#visit](../symbols/JXG.CoordsElement.html#visit)visit, [../symbols/JXG.CoordsElement.html#visitES6](../symbols/JXG.CoordsElement.html#visitES6)visitES6, [../symbols/JXG.CoordsElement.html#X](../symbols/JXG.CoordsElement.html#X)X, [../symbols/JXG.CoordsElement.html#XEval](../symbols/JXG.CoordsElement.html#XEval)XEval, [../symbols/JXG.CoordsElement.html#Y](../symbols/JXG.CoordsElement.html#Y)Y, [../symbols/JXG.CoordsElement.html#YEval](../symbols/JXG.CoordsElement.html#YEval)YEval, [../symbols/JXG.CoordsElement.html#Z](../symbols/JXG.CoordsElement.html#Z)Z, [../symbols/JXG.CoordsElement.html#ZEval](../symbols/JXG.CoordsElement.html#ZEval)ZEval

Events borrowed from class [../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement: [../symbols/JXG.GeometryElement.html#event:attribute](../symbols/JXG.GeometryElement.html#event:attribute)attribute, [../symbols/JXG.GeometryElement.html#event:attribute:key](../symbols/JXG.GeometryElement.html#event:attribute:key)attribute:key, [../symbols/JXG.GeometryElement.html#event:down](../symbols/JXG.GeometryElement.html#event:down)down, [../symbols/JXG.GeometryElement.html#event:drag](../symbols/JXG.GeometryElement.html#event:drag)drag, [../symbols/JXG.GeometryElement.html#event:keydrag](../symbols/JXG.GeometryElement.html#event:keydrag)keydrag, [../symbols/JXG.GeometryElement.html#event:mousedown](../symbols/JXG.GeometryElement.html#event:mousedown)mousedown, [../symbols/JXG.GeometryElement.html#event:mousedrag](../symbols/JXG.GeometryElement.html#event:mousedrag)mousedrag, [../symbols/JXG.GeometryElement.html#event:mousemove](../symbols/JXG.GeometryElement.html#event:mousemove)mousemove, [../symbols/JXG.GeometryElement.html#event:mouseout](../symbols/JXG.GeometryElement.html#event:mouseout)mouseout, [../symbols/JXG.GeometryElement.html#event:mouseover](../symbols/JXG.GeometryElement.html#event:mouseover)mouseover, [../symbols/JXG.GeometryElement.html#event:mouseup](../symbols/JXG.GeometryElement.html#event:mouseup)mouseup, [../symbols/JXG.GeometryElement.html#event:move](../symbols/JXG.GeometryElement.html#event:move)move, [../symbols/JXG.GeometryElement.html#event:out](../symbols/JXG.GeometryElement.html#event:out)out, [../symbols/JXG.GeometryElement.html#event:over](../symbols/JXG.GeometryElement.html#event:over)over, [../symbols/JXG.GeometryElement.html#event:pendown](../symbols/JXG.GeometryElement.html#event:pendown)pendown, [../symbols/JXG.GeometryElement.html#event:pendrag](../symbols/JXG.GeometryElement.html#event:pendrag)pendrag, [../symbols/JXG.GeometryElement.html#event:penup](../symbols/JXG.GeometryElement.html#event:penup)penup, [../symbols/JXG.GeometryElement.html#event:touchdown](../symbols/JXG.GeometryElement.html#event:touchdown)touchdown, [../symbols/JXG.GeometryElement.html#event:touchdrag](../symbols/JXG.GeometryElement.html#event:touchdrag)touchdrag, [../symbols/JXG.GeometryElement.html#event:touchup](../symbols/JXG.GeometryElement.html#event:touchup)touchup, [../symbols/JXG.GeometryElement.html#event:up](../symbols/JXG.GeometryElement.html#event:up)up

Element Detail

**Label**

Labels for points are positioned with the attributes [../symbols/Text.html#anchorX](../symbols/Text.html#anchorX)Text#anchorX, [../symbols/Text.html#anchorX](../symbols/Text.html#anchorX)Text#anchorX and [../symbols/Label.html#offset](../symbols/Label.html#offset)Label#offset.

Labels for lines, segments, curves and circles can be controlled additionally by the attributes [../symbols/Label.html#position](../symbols/Label.html#position)Label#position and
[../symbols/Label.html#distance](../symbols/Label.html#distance)Label#distance, i.e. for a segment [A, B] one could use the follwoing attributes:

-  "position": determines, where in the direction of the segment from A to B the label is placed

-  "distance": determines the (orthogonal) distance of the label from the line segment. It is a factor which is multiplied by the font-size.

-  "offset: [h, v]": a final correction in pixel (horizontally: h, vertically: v)

-  "anchorX" ('left', 'middle', 'right') and "anchorY" ('bottom', 'middle', 'top'): determines which part of the
label string is the anchor position that is positioned to the coordinates determined by "position", "distance" and "offset".

Attribute Detail

{Boolean}
**autoPosition**

Automatic position of label text. When called first, the positioning algorithm
starts at the position defined by offset.
The algorithm tries to find a position with the least number of
overlappings with other elements, while retaining the distance
to the anchor element.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

var p1 = board.create('point', [-2, 1], {id: 'A'});
var p2 = board.create('point', [-0.85, 1], {
name: 'B', id: 'B', label:{autoPosition: true, offset:[10, 10]}
});
var p3 = board.create('point', [-1, 1.2], {
name: 'C', id: 'C', label:{autoPosition: true, offset:[10, 10]}
});
var c = board.create('circle', [p1, p2]);
var l = board.create('line', [p1, p2]);

```

```

See:

[../symbols/Label.html#offset](../symbols/Label.html#offset)Label#offset

GeometryElement#ignoreForLabelAutoposition

[../symbols/Label.html#autoPositionMinDistance](../symbols/Label.html#autoPositionMinDistance)Label#autoPositionMinDistance

[../symbols/Label.html#autoPositionMaxDistance](../symbols/Label.html#autoPositionMaxDistance)Label#autoPositionMaxDistance

[../symbols/Label.html#autoPositionWhitelist](../symbols/Label.html#autoPositionWhitelist)Label#autoPositionWhitelist

Default Value:

false

{Number}
**autoPositionMaxDistance**

The auto position algorithm tries to put a label to a conflict-free
position around it's anchor element. For this, the algorithm tests 12 positions
around the anchor element up to a distance from the anchor
defined here (in pixel).

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/Label.html#autoPosition](../symbols/Label.html#autoPosition)Label#autoPosition

[../symbols/Label.html#autoPositionMinDistance](../symbols/Label.html#autoPositionMinDistance)Label#autoPositionMinDistance

[../symbols/Label.html#autoPositionWhitelist](../symbols/Label.html#autoPositionWhitelist)Label#autoPositionWhitelist

Default Value:

28

{Number}
**autoPositionMinDistance**

The auto position algorithm tries to put a label to a conflict-free
position around it's anchor element. For this, the algorithm tests 12 positions
around the anchor element starting at a distance from the anchor
defined here (in pixel).

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/Label.html#autoPosition](../symbols/Label.html#autoPosition)Label#autoPosition

[../symbols/Label.html#autoPositionMaxDistance](../symbols/Label.html#autoPositionMaxDistance)Label#autoPositionMaxDistance

[../symbols/Label.html#autoPositionWhitelist](../symbols/Label.html#autoPositionWhitelist)Label#autoPositionWhitelist

Default Value:

12

{Array}
**autoPositionWhitelist**

List of object ids which should be ignored on setting automatic position of label text.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/Label.html#autoPosition](../symbols/Label.html#autoPosition)Label#autoPosition

[../symbols/Label.html#autoPositionMinDistance](../symbols/Label.html#autoPositionMinDistance)Label#autoPositionMinDistance

[../symbols/Label.html#autoPositionMaxDistance](../symbols/Label.html#autoPositionMaxDistance)Label#autoPositionMaxDistance

Default Value:

[]

{Number}
**distance**

Distance of the label from a path element, like line, circle, curve.
The true distance is this value multiplied by 0.5 times the size of the bounding box of the label text.
That means, with a value of 1 the label will touch the path element.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/Label.html#position](../symbols/Label.html#position)Label#position

Default Value:

1.5

{Array}
**offset**

Label offset from label anchor.
The label anchor is determined by [../symbols/Label.html#position](../symbols/Label.html#position)Label#position

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/Label.html#position](../symbols/Label.html#position)Label#position

Default Value:

[10,10]

{String}
**position**

Point labels are positioned by setting Point#anchorX, Point#anchorY
and [../symbols/Label.html#offset](../symbols/Label.html#offset)Label#offset.
For line, circle and curve elements (and their derived objects)
there are two possibilities to position labels.

-  The first (old) possibility uses the [https://www.tug.org/metapost.html](https://www.tug.org/metapost.html)MetaPost system:
Possible string values for the position of a label for
label anchor points are:

-  'first' (lines only)

-  'last' (lines only)

-  'lft'

-  'rt'

-  'top'

-  'bot'

-  'ulft'

-  'urt'

-  'llft'

-  'lrt'

-  the second (preferred) possibility (since v1.9.0) is:
with position: 'len side' the label can be positioned exactly along the
element's path. Here,

-  'len' is an expression of the form

-  xfr, denoting a fraction of the whole. x is expected to be a number between 0 and 1.

-  x%, a percentage. x is expected to be a number between 0 and 100.

-  x, a number: only possible for line elements and circles. For lines, the label is positioned x
user units from the starting point. For circles, the number is interpreted as degree, e.g. 45°.
For everything else, 0 is taken instead.

-  xpx, a pixel value: only possible for line elements.
The label is positioned x pixels from the starting point.
For non-lines, 0% is taken instead.

If the domain of a curve is not connected, a position of the label close to the line
between the first and last point of the curve is chosen.

-  'side' is either 'left' or 'right'. The label is positioned to the left or right of the path, when moving from the
first point to the last. For circles, 'left' means inside of the circle, 'right' means outside of the circle.
The distance of the label from the path can be controlled by [../symbols/Label.html#distance](../symbols/Label.html#distance)Label#distance.

Recommended for this second possibility is to use anchorX: 'middle' and 'anchorY: 'middle'.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

var l1 = board.create('segment', [[-3, 2], [3, 2]], {
name: 'l_1',
withLabel: true,
point1: { visible: true, name: 'A', withLabel: true },
point2: { visible: true, name: 'B', withLabel: true },
label: {
anchorX: 'middle',
anchorY: 'middle',
offset: [0, 0],
distance: 1.2,
position: '0.2fr left'
}
});

```

```

var c1 = board.create('circle', [[0, 0], 3], {
name: 'c_1',
withLabel: true,
label: {
anchorX: 'middle',
anchorY: 'middle',
offset: [0, 0],
fontSize: 32,
distance: 1.5,
position: '50% right'
}
});

```

```

var cu1 = board.create('functiongraph', ['3 * sin(x)', -3, 3], {
name: 'cu_1',
withLabel: true,
label: {
anchorX: 'middle',
anchorY: 'middle',
offset: [0, 0],
distance: 2,
position: '0.8fr right'
}
});

```

```

var A = board.create('point', [-1, 4]);
var B = board.create('point', [-1, -4]);
var C = board.create('point', [1, 1]);
var cu2 = board.create('ellipse', [A, B, C], {
name: 'cu_2',
withLabel: true,
label: {
anchorX: 'middle',
anchorY: 'middle',
offset: [0, 0],
fontSize: 20,
distance: 1.5,
position: '75% right'
}
});

```

```

See:

[../symbols/Label.html#distance](../symbols/Label.html#distance)Label#distance

[../symbols/Label.html#offset](../symbols/Label.html#offset)Label#offset

Default Value:

'urt'

Attributes borrowed from other Elements

Attributes borrowed from class [../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement: [../symbols/JXG.GeometryElement.html#aria](../symbols/JXG.GeometryElement.html#aria)aria, [../symbols/JXG.GeometryElement.html#cssClass](../symbols/JXG.GeometryElement.html#cssClass)cssClass, [../symbols/JXG.GeometryElement.html#dash](../symbols/JXG.GeometryElement.html#dash)dash, [../symbols/JXG.GeometryElement.html#dashScale](../symbols/JXG.GeometryElement.html#dashScale)dashScale, [../symbols/JXG.GeometryElement.html#draft](../symbols/JXG.GeometryElement.html#draft)draft, [../symbols/JXG.GeometryElement.html#dragToTopOfLayer](../symbols/JXG.GeometryElement.html#dragToTopOfLayer)dragToTopOfLayer, [../symbols/JXG.GeometryElement.html#element3D](../symbols/JXG.GeometryElement.html#element3D)element3D, [../symbols/JXG.GeometryElement.html#fillColor](../symbols/JXG.GeometryElement.html#fillColor)fillColor, [../symbols/JXG.GeometryElement.html#fillOpacity](../symbols/JXG.GeometryElement.html#fillOpacity)fillOpacity, [../symbols/JXG.GeometryElement.html#fixed](../symbols/JXG.GeometryElement.html#fixed)fixed, [../symbols/JXG.GeometryElement.html#frozen](../symbols/JXG.GeometryElement.html#frozen)frozen, [../symbols/JXG.GeometryElement.html#gradient](../symbols/JXG.GeometryElement.html#gradient)gradient, [../symbols/JXG.GeometryElement.html#gradientAngle](../symbols/JXG.GeometryElement.html#gradientAngle)gradientAngle, [../symbols/JXG.GeometryElement.html#gradientCX](../symbols/JXG.GeometryElement.html#gradientCX)gradientCX, [../symbols/JXG.GeometryElement.html#gradientCY](../symbols/JXG.GeometryElement.html#gradientCY)gradientCY, [../symbols/JXG.GeometryElement.html#gradientEndOffset](../symbols/JXG.GeometryElement.html#gradientEndOffset)gradientEndOffset, [../symbols/JXG.GeometryElement.html#gradientFR](../symbols/JXG.GeometryElement.html#gradientFR)gradientFR, [../symbols/JXG.GeometryElement.html#gradientFX](../symbols/JXG.GeometryElement.html#gradientFX)gradientFX, [../symbols/JXG.GeometryElement.html#gradientFY](../symbols/JXG.GeometryElement.html#gradientFY)gradientFY, [../symbols/JXG.GeometryElement.html#gradientR](../symbols/JXG.GeometryElement.html#gradientR)gradientR, [../symbols/JXG.GeometryElement.html#gradientSecondColor](../symbols/JXG.GeometryElement.html#gradientSecondColor)gradientSecondColor, [../symbols/JXG.GeometryElement.html#gradientSecondOpacity](../symbols/JXG.GeometryElement.html#gradientSecondOpacity)gradientSecondOpacity, [../symbols/JXG.GeometryElement.html#gradientStartOffset](../symbols/JXG.GeometryElement.html#gradientStartOffset)gradientStartOffset, [../symbols/JXG.GeometryElement.html#highlight](../symbols/JXG.GeometryElement.html#highlight)highlight, [../symbols/JXG.GeometryElement.html#highlightCssClass](../symbols/JXG.GeometryElement.html#highlightCssClass)highlightCssClass, [../symbols/JXG.GeometryElement.html#highlightFillColor](../symbols/JXG.GeometryElement.html#highlightFillColor)highlightFillColor, [../symbols/JXG.GeometryElement.html#highlightFillOpacity](../symbols/JXG.GeometryElement.html#highlightFillOpacity)highlightFillOpacity, [../symbols/JXG.GeometryElement.html#highlightStrokeColor](../symbols/JXG.GeometryElement.html#highlightStrokeColor)highlightStrokeColor, [../symbols/JXG.GeometryElement.html#highlightStrokeOpacity](../symbols/JXG.GeometryElement.html#highlightStrokeOpacity)highlightStrokeOpacity, [../symbols/JXG.GeometryElement.html#highlightStrokeWidth](../symbols/JXG.GeometryElement.html#highlightStrokeWidth)highlightStrokeWidth, [../symbols/JXG.GeometryElement.html#ignoreForLabelAutoposition](../symbols/JXG.GeometryElement.html#ignoreForLabelAutoposition)ignoreForLabelAutoposition, [../symbols/JXG.GeometryElement.html#isLabel](../symbols/JXG.GeometryElement.html#isLabel)isLabel, [../symbols/JXG.GeometryElement.html#layer](../symbols/JXG.GeometryElement.html#layer)layer, [../symbols/JXG.GeometryElement.html#lineCap](../symbols/JXG.GeometryElement.html#lineCap)lineCap, [../symbols/JXG.GeometryElement.html#needsRegularUpdate](../symbols/JXG.GeometryElement.html#needsRegularUpdate)needsRegularUpdate, [../symbols/JXG.GeometryElement.html#nonnegativeOnly](../symbols/JXG.GeometryElement.html#nonnegativeOnly)nonnegativeOnly, [../symbols/JXG.GeometryElement.html#precision](../symbols/JXG.GeometryElement.html#precision)precision, [../symbols/JXG.GeometryElement.html#priv](../symbols/JXG.GeometryElement.html#priv)priv, [../symbols/JXG.GeometryElement.html#rotatable](../symbols/JXG.GeometryElement.html#rotatable)rotatable, [../symbols/JXG.GeometryElement.html#scalable](../symbols/JXG.GeometryElement.html#scalable)scalable, [../symbols/JXG.GeometryElement.html#shadow](../symbols/JXG.GeometryElement.html#shadow)shadow, [../symbols/JXG.GeometryElement.html#snapToGrid](../symbols/JXG.GeometryElement.html#snapToGrid)snapToGrid, [../symbols/JXG.GeometryElement.html#strokeColor](../symbols/JXG.GeometryElement.html#strokeColor)strokeColor, [../symbols/JXG.GeometryElement.html#strokeOpacity](../symbols/JXG.GeometryElement.html#strokeOpacity)strokeOpacity, [../symbols/JXG.GeometryElement.html#strokeWidth](../symbols/JXG.GeometryElement.html#strokeWidth)strokeWidth, [../symbols/JXG.GeometryElement.html#tabindex](../symbols/JXG.GeometryElement.html#tabindex)tabindex, [../symbols/JXG.GeometryElement.html#trace](../symbols/JXG.GeometryElement.html#trace)trace, [../symbols/JXG.GeometryElement.html#traceAttributes](../symbols/JXG.GeometryElement.html#traceAttributes)traceAttributes, [../symbols/JXG.GeometryElement.html#transitionDuration](../symbols/JXG.GeometryElement.html#transitionDuration)transitionDuration, [../symbols/JXG.GeometryElement.html#transitionProperties](../symbols/JXG.GeometryElement.html#transitionProperties)transitionProperties, [../symbols/JXG.GeometryElement.html#visible](../symbols/JXG.GeometryElement.html#visible)visible, [../symbols/JXG.GeometryElement.html#withLabel](../symbols/JXG.GeometryElement.html#withLabel)withLabel

Fields borrowed from other Elements

Fields borrowed from class [../symbols/JXG.Text.html](../symbols/JXG.Text.html)JXG.Text: [../symbols/JXG.Text.html#size](../symbols/JXG.Text.html#size)size
Fields borrowed from class [../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement: [../symbols/JXG.GeometryElement.html#_org_type](../symbols/JXG.GeometryElement.html#_org_type)_org_type, [../symbols/JXG.GeometryElement.html#_pos](../symbols/JXG.GeometryElement.html#_pos)_pos, [../symbols/JXG.GeometryElement.html#ancestors](../symbols/JXG.GeometryElement.html#ancestors)ancestors, [../symbols/JXG.GeometryElement.html#baseElement](../symbols/JXG.GeometryElement.html#baseElement)baseElement, [../symbols/JXG.GeometryElement.html#board](../symbols/JXG.GeometryElement.html#board)board, [../symbols/JXG.GeometryElement.html#childElements](../symbols/JXG.GeometryElement.html#childElements)childElements, [../symbols/JXG.GeometryElement.html#descendants](../symbols/JXG.GeometryElement.html#descendants)descendants, [../symbols/JXG.GeometryElement.html#dump](../symbols/JXG.GeometryElement.html#dump)dump, [../symbols/JXG.GeometryElement.html#elementClass](../symbols/JXG.GeometryElement.html#elementClass)elementClass, [../symbols/JXG.GeometryElement.html#elType](../symbols/JXG.GeometryElement.html#elType)elType, [../symbols/JXG.GeometryElement.html#hasLabel](../symbols/JXG.GeometryElement.html#hasLabel)hasLabel, [../symbols/JXG.GeometryElement.html#highlighted](../symbols/JXG.GeometryElement.html#highlighted)highlighted, [../symbols/JXG.GeometryElement.html#id](../symbols/JXG.GeometryElement.html#id)id, [../symbols/JXG.GeometryElement.html#inherits](../symbols/JXG.GeometryElement.html#inherits)inherits, [../symbols/JXG.GeometryElement.html#isDraggable](../symbols/JXG.GeometryElement.html#isDraggable)isDraggable, [../symbols/JXG.GeometryElement.html#isReal](../symbols/JXG.GeometryElement.html#isReal)isReal, [../symbols/JXG.GeometryElement.html#lastDragTime](../symbols/JXG.GeometryElement.html#lastDragTime)lastDragTime, [../symbols/JXG.GeometryElement.html#methodMap](../symbols/JXG.GeometryElement.html#methodMap)methodMap, [../symbols/JXG.GeometryElement.html#mouseover](../symbols/JXG.GeometryElement.html#mouseover)mouseover, [../symbols/JXG.GeometryElement.html#name](../symbols/JXG.GeometryElement.html#name)name, [../symbols/JXG.GeometryElement.html#needsUpdate](../symbols/JXG.GeometryElement.html#needsUpdate)needsUpdate, [../symbols/JXG.GeometryElement.html#notExistingParents](../symbols/JXG.GeometryElement.html#notExistingParents)notExistingParents, [../symbols/JXG.GeometryElement.html#numTraces](../symbols/JXG.GeometryElement.html#numTraces)numTraces, [../symbols/JXG.GeometryElement.html#parents](../symbols/JXG.GeometryElement.html#parents)parents, [../symbols/JXG.GeometryElement.html#quadraticform](../symbols/JXG.GeometryElement.html#quadraticform)quadraticform, [../symbols/JXG.GeometryElement.html#rendNode](../symbols/JXG.GeometryElement.html#rendNode)rendNode, [../symbols/JXG.GeometryElement.html#stdform](../symbols/JXG.GeometryElement.html#stdform)stdform, [../symbols/JXG.GeometryElement.html#subs](../symbols/JXG.GeometryElement.html#subs)subs, [../symbols/JXG.GeometryElement.html#symbolic](../symbols/JXG.GeometryElement.html#symbolic)symbolic, [../symbols/JXG.GeometryElement.html#traces](../symbols/JXG.GeometryElement.html#traces)traces, [../symbols/JXG.GeometryElement.html#transformations](../symbols/JXG.GeometryElement.html#transformations)transformations, [../symbols/JXG.GeometryElement.html#type](../symbols/JXG.GeometryElement.html#type)type, [../symbols/JXG.GeometryElement.html#visProp](../symbols/JXG.GeometryElement.html#visProp)visProp, [../symbols/JXG.GeometryElement.html#visPropCalc](../symbols/JXG.GeometryElement.html#visPropCalc)visPropCalc
Fields borrowed from class [../symbols/JXG.CoordsElement.html](../symbols/JXG.CoordsElement.html)JXG.CoordsElement: [../symbols/JXG.CoordsElement.html#coords](../symbols/JXG.CoordsElement.html#coords)coords, [../symbols/JXG.CoordsElement.html#groups](../symbols/JXG.CoordsElement.html#groups)groups, [../symbols/JXG.CoordsElement.html#isConstrained](../symbols/JXG.CoordsElement.html#isConstrained)isConstrained, [../symbols/JXG.CoordsElement.html#needsUpdateFromParent](../symbols/JXG.CoordsElement.html#needsUpdateFromParent)needsUpdateFromParent, [../symbols/JXG.CoordsElement.html#onPolygon](../symbols/JXG.CoordsElement.html#onPolygon)onPolygon, [../symbols/JXG.CoordsElement.html#slideObject](../symbols/JXG.CoordsElement.html#slideObject)slideObject, [../symbols/JXG.CoordsElement.html#slideObjects](../symbols/JXG.CoordsElement.html#slideObjects)slideObjects

Methods borrowed from other Elements

Methods borrowed from class [../symbols/JXG.Text.html](../symbols/JXG.Text.html)JXG.Text: [../symbols/JXG.Text.html#_createFctUpdateText](../symbols/JXG.Text.html#_createFctUpdateText)_createFctUpdateText, [../symbols/JXG.Text.html#_setText](../symbols/JXG.Text.html#_setText)_setText, [../symbols/JXG.Text.html#bounds](../symbols/JXG.Text.html#bounds)bounds, [../symbols/JXG.Text.html#calculateScore](../symbols/JXG.Text.html#calculateScore)calculateScore, [../symbols/JXG.Text.html#checkForSizeUpdate](../symbols/JXG.Text.html#checkForSizeUpdate)checkForSizeUpdate, [../symbols/JXG.Text.html#convertGeonext2CSS](../symbols/JXG.Text.html#convertGeonext2CSS)convertGeonext2CSS, [../symbols/JXG.Text.html#convertGeonextAndSketchometry2CSS](../symbols/JXG.Text.html#convertGeonextAndSketchometry2CSS)convertGeonextAndSketchometry2CSS, [../symbols/JXG.Text.html#convertSketchometry2CSS](../symbols/JXG.Text.html#convertSketchometry2CSS)convertSketchometry2CSS, [../symbols/JXG.Text.html#crudeSizeEstimate](../symbols/JXG.Text.html#crudeSizeEstimate)crudeSizeEstimate, [../symbols/JXG.Text.html#escapeTicks](../symbols/JXG.Text.html#escapeTicks)escapeTicks, [../symbols/JXG.Text.html#expandShortMath](../symbols/JXG.Text.html#expandShortMath)expandShortMath, [../symbols/JXG.Text.html#generateTerm](../symbols/JXG.Text.html#generateTerm)generateTerm, [../symbols/JXG.Text.html#getAnchorX](../symbols/JXG.Text.html#getAnchorX)getAnchorX, [../symbols/JXG.Text.html#getAnchorY](../symbols/JXG.Text.html#getAnchorY)getAnchorY, [../symbols/JXG.Text.html#getNumberOfConflicts](../symbols/JXG.Text.html#getNumberOfConflicts)getNumberOfConflicts, [../symbols/JXG.Text.html#getSize](../symbols/JXG.Text.html#getSize)getSize, [../symbols/JXG.Text.html#hasPoint](../symbols/JXG.Text.html#hasPoint)hasPoint, [../symbols/JXG.Text.html#notifyParents](../symbols/JXG.Text.html#notifyParents)notifyParents, [../symbols/JXG.Text.html#poorMansTeX](../symbols/JXG.Text.html#poorMansTeX)poorMansTeX, [../symbols/JXG.Text.html#replaceSub](../symbols/JXG.Text.html#replaceSub)replaceSub, [../symbols/JXG.Text.html#replaceSup](../symbols/JXG.Text.html#replaceSup)replaceSup, [../symbols/JXG.Text.html#setAutoPosition](../symbols/JXG.Text.html#setAutoPosition)setAutoPosition, [../symbols/JXG.Text.html#setCoords](../symbols/JXG.Text.html#setCoords)setCoords, [../symbols/JXG.Text.html#setText](../symbols/JXG.Text.html#setText)setText, [../symbols/JXG.Text.html#setTextJessieCode](../symbols/JXG.Text.html#setTextJessieCode)setTextJessieCode, [../symbols/JXG.Text.html#unescapeTicks](../symbols/JXG.Text.html#unescapeTicks)unescapeTicks, [../symbols/JXG.Text.html#update](../symbols/JXG.Text.html#update)update, [../symbols/JXG.Text.html#updateRenderer](../symbols/JXG.Text.html#updateRenderer)updateRenderer, [../symbols/JXG.Text.html#updateSize](../symbols/JXG.Text.html#updateSize)updateSize, [../symbols/JXG.Text.html#updateText](../symbols/JXG.Text.html#updateText)updateText, [../symbols/JXG.Text.html#utf8_decode](../symbols/JXG.Text.html#utf8_decode)utf8_decode, [../symbols/JXG.Text.html#valueTagToJessieCode](../symbols/JXG.Text.html#valueTagToJessieCode)valueTagToJessieCode
Methods borrowed from class [../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement: [../symbols/JXG.GeometryElement.html#_set](../symbols/JXG.GeometryElement.html#_set)_set, [../symbols/JXG.GeometryElement.html#addChild](../symbols/JXG.GeometryElement.html#addChild)addChild, [../symbols/JXG.GeometryElement.html#addDescendants](../symbols/JXG.GeometryElement.html#addDescendants)addDescendants, [../symbols/JXG.GeometryElement.html#addParents](../symbols/JXG.GeometryElement.html#addParents)addParents, [../symbols/JXG.GeometryElement.html#addParentsFromJCFunctions](../symbols/JXG.GeometryElement.html#addParentsFromJCFunctions)addParentsFromJCFunctions, [../symbols/JXG.GeometryElement.html#addRotation](../symbols/JXG.GeometryElement.html#addRotation)addRotation, [../symbols/JXG.GeometryElement.html#addTicks](../symbols/JXG.GeometryElement.html#addTicks)addTicks, [../symbols/JXG.GeometryElement.html#addTransform](../symbols/JXG.GeometryElement.html#addTransform)addTransform, [../symbols/JXG.GeometryElement.html#animate](../symbols/JXG.GeometryElement.html#animate)animate, [../symbols/JXG.GeometryElement.html#clearTrace](../symbols/JXG.GeometryElement.html#clearTrace)clearTrace, [../symbols/JXG.GeometryElement.html#cloneToBackground](../symbols/JXG.GeometryElement.html#cloneToBackground)cloneToBackground, [../symbols/JXG.GeometryElement.html#countChildren](../symbols/JXG.GeometryElement.html#countChildren)countChildren, [../symbols/JXG.GeometryElement.html#createGradient](../symbols/JXG.GeometryElement.html#createGradient)createGradient, [../symbols/JXG.GeometryElement.html#createLabel](../symbols/JXG.GeometryElement.html#createLabel)createLabel, [../symbols/JXG.GeometryElement.html#draggable](../symbols/JXG.GeometryElement.html#draggable)draggable, [../symbols/JXG.GeometryElement.html#eval](../symbols/JXG.GeometryElement.html#eval)eval, [../symbols/JXG.GeometryElement.html#evalVisProp](../symbols/JXG.GeometryElement.html#evalVisProp)evalVisProp, [../symbols/JXG.GeometryElement.html#formatNumberLocale](../symbols/JXG.GeometryElement.html#formatNumberLocale)formatNumberLocale, [../symbols/JXG.GeometryElement.html#fullUpdate](../symbols/JXG.GeometryElement.html#fullUpdate)fullUpdate, [../symbols/JXG.GeometryElement.html#generatePolynomial](../symbols/JXG.GeometryElement.html#generatePolynomial)generatePolynomial, [../symbols/JXG.GeometryElement.html#getAttribute](../symbols/JXG.GeometryElement.html#getAttribute)getAttribute, [../symbols/JXG.GeometryElement.html#getAttributes](../symbols/JXG.GeometryElement.html#getAttributes)getAttributes, [../symbols/JXG.GeometryElement.html#getLabelAnchor](../symbols/JXG.GeometryElement.html#getLabelAnchor)getLabelAnchor, [../symbols/JXG.GeometryElement.html#getName](../symbols/JXG.GeometryElement.html#getName)getName, [../symbols/JXG.GeometryElement.html#getParents](../symbols/JXG.GeometryElement.html#getParents)getParents, [../symbols/JXG.GeometryElement.html#getProperty](../symbols/JXG.GeometryElement.html#getProperty)getProperty, [../symbols/JXG.GeometryElement.html#getSnapSizes](../symbols/JXG.GeometryElement.html#getSnapSizes)getSnapSizes, [../symbols/JXG.GeometryElement.html#getTextAnchor](../symbols/JXG.GeometryElement.html#getTextAnchor)getTextAnchor, [../symbols/JXG.GeometryElement.html#getType](../symbols/JXG.GeometryElement.html#getType)getType, [../symbols/JXG.GeometryElement.html#handleSnapToGrid](../symbols/JXG.GeometryElement.html#handleSnapToGrid)handleSnapToGrid, [../symbols/JXG.GeometryElement.html#hide](../symbols/JXG.GeometryElement.html#hide)hide, [../symbols/JXG.GeometryElement.html#hideElement](../symbols/JXG.GeometryElement.html#hideElement)hideElement, [../symbols/JXG.GeometryElement.html#noHighlight](../symbols/JXG.GeometryElement.html#noHighlight)noHighlight, [../symbols/JXG.GeometryElement.html#normalize](../symbols/JXG.GeometryElement.html#normalize)normalize, [../symbols/JXG.GeometryElement.html#prepareUpdate](../symbols/JXG.GeometryElement.html#prepareUpdate)prepareUpdate, [../symbols/JXG.GeometryElement.html#remove](../symbols/JXG.GeometryElement.html#remove)remove, [../symbols/JXG.GeometryElement.html#removeAllTicks](../symbols/JXG.GeometryElement.html#removeAllTicks)removeAllTicks, [../symbols/JXG.GeometryElement.html#removeChild](../symbols/JXG.GeometryElement.html#removeChild)removeChild, [../symbols/JXG.GeometryElement.html#removeDescendants](../symbols/JXG.GeometryElement.html#removeDescendants)removeDescendants, [../symbols/JXG.GeometryElement.html#removeTicks](../symbols/JXG.GeometryElement.html#removeTicks)removeTicks, [../symbols/JXG.GeometryElement.html#resolveShortcuts](../symbols/JXG.GeometryElement.html#resolveShortcuts)resolveShortcuts, [../symbols/JXG.GeometryElement.html#setArrow](../symbols/JXG.GeometryElement.html#setArrow)setArrow, [../symbols/JXG.GeometryElement.html#setAttribute](../symbols/JXG.GeometryElement.html#setAttribute)setAttribute, [../symbols/JXG.GeometryElement.html#setDash](../symbols/JXG.GeometryElement.html#setDash)setDash, [../symbols/JXG.GeometryElement.html#setDisplayRendNode](../symbols/JXG.GeometryElement.html#setDisplayRendNode)setDisplayRendNode, [../symbols/JXG.GeometryElement.html#setLabel](../symbols/JXG.GeometryElement.html#setLabel)setLabel, [../symbols/JXG.GeometryElement.html#setLabelText](../symbols/JXG.GeometryElement.html#setLabelText)setLabelText, [../symbols/JXG.GeometryElement.html#setName](../symbols/JXG.GeometryElement.html#setName)setName, [../symbols/JXG.GeometryElement.html#setParents](../symbols/JXG.GeometryElement.html#setParents)setParents, [../symbols/JXG.GeometryElement.html#setPosition](../symbols/JXG.GeometryElement.html#setPosition)setPosition, [../symbols/JXG.GeometryElement.html#setPositionDirectly](../symbols/JXG.GeometryElement.html#setPositionDirectly)setPositionDirectly, [../symbols/JXG.GeometryElement.html#setProperty](../symbols/JXG.GeometryElement.html#setProperty)setProperty, [../symbols/JXG.GeometryElement.html#show](../symbols/JXG.GeometryElement.html#show)show, [../symbols/JXG.GeometryElement.html#showElement](../symbols/JXG.GeometryElement.html#showElement)showElement, [../symbols/JXG.GeometryElement.html#snapToPoints](../symbols/JXG.GeometryElement.html#snapToPoints)snapToPoints, [../symbols/JXG.GeometryElement.html#updateVisibility](../symbols/JXG.GeometryElement.html#updateVisibility)updateVisibility, [../symbols/JXG.GeometryElement.html#useLocale](../symbols/JXG.GeometryElement.html#useLocale)useLocale
Methods borrowed from class [../symbols/JXG.CoordsElement.html](../symbols/JXG.CoordsElement.html)JXG.CoordsElement: [../symbols/JXG.CoordsElement.html#_anim](../symbols/JXG.CoordsElement.html#_anim)_anim, [../symbols/JXG.CoordsElement.html#addAnchor](../symbols/JXG.CoordsElement.html#addAnchor)addAnchor, [../symbols/JXG.CoordsElement.html#addConstraint](../symbols/JXG.CoordsElement.html#addConstraint)addConstraint, [../symbols/JXG.CoordsElement.html#Coords](../symbols/JXG.CoordsElement.html#Coords)Coords, [../symbols/JXG.CoordsElement.html#Dist](../symbols/JXG.CoordsElement.html#Dist)Dist, [../symbols/JXG.CoordsElement.html#findClosestSnapValue](../symbols/JXG.CoordsElement.html#findClosestSnapValue)findClosestSnapValue, [../symbols/JXG.CoordsElement.html#free](../symbols/JXG.CoordsElement.html#free)free, [../symbols/JXG.CoordsElement.html#handleAttractors](../symbols/JXG.CoordsElement.html#handleAttractors)handleAttractors, [../symbols/JXG.CoordsElement.html#handleSnapToPoints](../symbols/JXG.CoordsElement.html#handleSnapToPoints)handleSnapToPoints, [../symbols/JXG.CoordsElement.html#makeGlider](../symbols/JXG.CoordsElement.html#makeGlider)makeGlider, [../symbols/JXG.CoordsElement.html#moveAlong](../symbols/JXG.CoordsElement.html#moveAlong)moveAlong, [../symbols/JXG.CoordsElement.html#moveAlongES6](../symbols/JXG.CoordsElement.html#moveAlongES6)moveAlongES6, [../symbols/JXG.CoordsElement.html#moveTo](../symbols/JXG.CoordsElement.html#moveTo)moveTo, [../symbols/JXG.CoordsElement.html#moveToES6](../symbols/JXG.CoordsElement.html#moveToES6)moveToES6, [../symbols/JXG.CoordsElement.html#popSlideObject](../symbols/JXG.CoordsElement.html#popSlideObject)popSlideObject, [../symbols/JXG.CoordsElement.html#setGliderPosition](../symbols/JXG.CoordsElement.html#setGliderPosition)setGliderPosition, [../symbols/JXG.CoordsElement.html#setPositionByTransform](../symbols/JXG.CoordsElement.html#setPositionByTransform)setPositionByTransform, [../symbols/JXG.CoordsElement.html#updateConstraint](../symbols/JXG.CoordsElement.html#updateConstraint)updateConstraint, [../symbols/JXG.CoordsElement.html#updateCoords](../symbols/JXG.CoordsElement.html#updateCoords)updateCoords, [../symbols/JXG.CoordsElement.html#updateGlider](../symbols/JXG.CoordsElement.html#updateGlider)updateGlider, [../symbols/JXG.CoordsElement.html#updateGliderFromParent](../symbols/JXG.CoordsElement.html#updateGliderFromParent)updateGliderFromParent, [../symbols/JXG.CoordsElement.html#updateTransform](../symbols/JXG.CoordsElement.html#updateTransform)updateTransform, [../symbols/JXG.CoordsElement.html#visit](../symbols/JXG.CoordsElement.html#visit)visit, [../symbols/JXG.CoordsElement.html#visitES6](../symbols/JXG.CoordsElement.html#visitES6)visitES6, [../symbols/JXG.CoordsElement.html#X](../symbols/JXG.CoordsElement.html#X)X, [../symbols/JXG.CoordsElement.html#XEval](../symbols/JXG.CoordsElement.html#XEval)XEval, [../symbols/JXG.CoordsElement.html#Y](../symbols/JXG.CoordsElement.html#Y)Y, [../symbols/JXG.CoordsElement.html#YEval](../symbols/JXG.CoordsElement.html#YEval)YEval, [../symbols/JXG.CoordsElement.html#Z](../symbols/JXG.CoordsElement.html#Z)Z, [../symbols/JXG.CoordsElement.html#ZEval](../symbols/JXG.CoordsElement.html#ZEval)ZEval

Events borrowed from other Elements

Events borrowed from class [../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement: [../symbols/JXG.GeometryElement.html#event:attribute](../symbols/JXG.GeometryElement.html#event:attribute)attribute, [../symbols/JXG.GeometryElement.html#event:attribute:key](../symbols/JXG.GeometryElement.html#event:attribute:key)attribute:key, [../symbols/JXG.GeometryElement.html#event:down](../symbols/JXG.GeometryElement.html#event:down)down, [../symbols/JXG.GeometryElement.html#event:drag](../symbols/JXG.GeometryElement.html#event:drag)drag, [../symbols/JXG.GeometryElement.html#event:keydrag](../symbols/JXG.GeometryElement.html#event:keydrag)keydrag, [../symbols/JXG.GeometryElement.html#event:mousedown](../symbols/JXG.GeometryElement.html#event:mousedown)mousedown, [../symbols/JXG.GeometryElement.html#event:mousedrag](../symbols/JXG.GeometryElement.html#event:mousedrag)mousedrag, [../symbols/JXG.GeometryElement.html#event:mousemove](../symbols/JXG.GeometryElement.html#event:mousemove)mousemove, [../symbols/JXG.GeometryElement.html#event:mouseout](../symbols/JXG.GeometryElement.html#event:mouseout)mouseout, [../symbols/JXG.GeometryElement.html#event:mouseover](../symbols/JXG.GeometryElement.html#event:mouseover)mouseover, [../symbols/JXG.GeometryElement.html#event:mouseup](../symbols/JXG.GeometryElement.html#event:mouseup)mouseup, [../symbols/JXG.GeometryElement.html#event:move](../symbols/JXG.GeometryElement.html#event:move)move, [../symbols/JXG.GeometryElement.html#event:out](../symbols/JXG.GeometryElement.html#event:out)out, [../symbols/JXG.GeometryElement.html#event:over](../symbols/JXG.GeometryElement.html#event:over)over, [../symbols/JXG.GeometryElement.html#event:pendown](../symbols/JXG.GeometryElement.html#event:pendown)pendown, [../symbols/JXG.GeometryElement.html#event:pendrag](../symbols/JXG.GeometryElement.html#event:pendrag)pendrag, [../symbols/JXG.GeometryElement.html#event:penup](../symbols/JXG.GeometryElement.html#event:penup)penup, [../symbols/JXG.GeometryElement.html#event:touchdown](../symbols/JXG.GeometryElement.html#event:touchdown)touchdown, [../symbols/JXG.GeometryElement.html#event:touchdrag](../symbols/JXG.GeometryElement.html#event:touchdrag)touchdrag, [../symbols/JXG.GeometryElement.html#event:touchup](../symbols/JXG.GeometryElement.html#event:touchup)touchup, [../symbols/JXG.GeometryElement.html#event:up](../symbols/JXG.GeometryElement.html#event:up)up

Documentation generated by [https://www.npmjs.com/package/jsdoc-toolkit](https://www.npmjs.com/package/jsdoc-toolkit)JsDoc Toolkit 2.4.0 on Wed Nov 19 2025 13:52:20 GMT+0100 (Mitteleuropäische Normalzeit)