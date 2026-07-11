#

Element Slider

**[../symbols/JXG.CoordsElement.html](../symbols/JXG.CoordsElement.html)JXG.CoordsElement,JXG.GeometryElement**
↳ **[../symbols/JXG.Point.html](../symbols/JXG.Point.html)JXG.Point**
↳ **[../symbols/Glider.html](../symbols/Glider.html)Glider**
↳ **Slider**

A slider can be used to choose values from a given range of numbers.

*Defined in: * [../symbols/src/src_element_slider.js.html](../symbols/src/src_element_slider.js.html)slider.js.

Extends
[../symbols/Glider.html](../symbols/Glider.html)Glider.

Element Summary

Constructor Attributes
Constructor Name and Description

**[../symbols/Slider.html#constructor](../symbols/Slider.html#constructor)Slider**

Attributes Summary

Field Attributes
Field Name and Description

**[../symbols/Slider.html#baseline](../symbols/Slider.html#baseline)baseline**

Attributes for the base line of the slider.

**[../symbols/Slider.html#digits](../symbols/Slider.html#digits)digits**

The number of digits of the slider value displayed in the optional text.

**[../symbols/Slider.html#highline](../symbols/Slider.html#highline)highline**

Attributes for the highlighting line of the slider.

**[../symbols/Slider.html#intl](../symbols/Slider.html#intl)intl**

Internationalization support for slider labels.

**[../symbols/Slider.html#label](../symbols/Slider.html#label)label**

Attributes for the slider label.

**[../symbols/Slider.html#moveOnUp](../symbols/Slider.html#moveOnUp)moveOnUp**

If true, 'up' events on the baseline will trigger slider moves.

**[../symbols/Slider.html#point1](../symbols/Slider.html#point1)point1**

Attributes for first (left) helper point defining the slider position.

**[../symbols/Slider.html#point2](../symbols/Slider.html#point2)point2**

Attributes for second (right) helper point defining the slider position.

**[../symbols/Slider.html#postLabel](../symbols/Slider.html#postLabel)postLabel**

If not null, this is appended to the value and to unitLabel in the slider label.

**[../symbols/Slider.html#precision](../symbols/Slider.html#precision)precision**

The precision of the slider value displayed in the optional text.

**[../symbols/Slider.html#size](../symbols/Slider.html#size)size**

Size of slider point.

**[../symbols/Slider.html#snapValueDistance](../symbols/Slider.html#snapValueDistance)snapValueDistance**

If the difference between the slider value and one of the elements of snapValues is less
than this number (in user coordinate units), the slider will snap to that value.

**[../symbols/Slider.html#snapValues](../symbols/Slider.html#snapValues)snapValues**

List of values to snap to.

**[../symbols/Slider.html#snapWidth](../symbols/Slider.html#snapWidth)snapWidth**

The slider only returns integer multiples of this value, e.g.

**[../symbols/Slider.html#suffixLabel](../symbols/Slider.html#suffixLabel)suffixLabel**

If not null, this replaces the part "name = " in the slider label.

**[../symbols/Slider.html#ticks](../symbols/Slider.html#ticks)ticks**

Attributes for the ticks of the base line of the slider.

**[../symbols/Slider.html#unitLabel](../symbols/Slider.html#unitLabel)unitLabel**

If not null, this is appended to the value in the slider label.

**[../symbols/Slider.html#withLabel](../symbols/Slider.html#withLabel)withLabel**

Show slider label.

**[../symbols/Slider.html#withTicks](../symbols/Slider.html#withTicks)withTicks**

Show slider ticks.

Field Summary

Field Attributes
Field Name and Description

**[../symbols/Slider.html#_smax](../symbols/Slider.html#_smax)_smax**

End value of the slider range.

**[../symbols/Slider.html#_smin](../symbols/Slider.html#_smin)_smin**

Start value of the slider range.

Method Summary

Method Attributes
Method Name and Description

**[../symbols/Slider.html#setMax](../symbols/Slider.html#setMax)setMax**(val)

Sets the maximum value of the slider.

**[../symbols/Slider.html#setMin](../symbols/Slider.html#setMin)setMin**(val)

Sets the minimum value of the slider.

**[../symbols/Slider.html#setValue](../symbols/Slider.html#setValue)setValue**(val)

Sets the value of the slider.

**[../symbols/Slider.html#Value](../symbols/Slider.html#Value)Value**()

Returns the current slider value.

Methods borrowed from class [../symbols/Glider.html](../symbols/Glider.html)Glider: [../symbols/Glider.html#startAnimation](../symbols/Glider.html#startAnimation)startAnimation, [../symbols/Glider.html#stopAnimation](../symbols/Glider.html#stopAnimation)stopAnimation
Methods borrowed from class [../symbols/JXG.Point.html](../symbols/JXG.Point.html)JXG.Point: [../symbols/JXG.Point.html#face](../symbols/JXG.Point.html#face)face, [../symbols/JXG.Point.html#hasPoint](../symbols/JXG.Point.html#hasPoint)hasPoint, [../symbols/JXG.Point.html#isOn](../symbols/JXG.Point.html#isOn)isOn, [../symbols/JXG.Point.html#makeIntersection](../symbols/JXG.Point.html#makeIntersection)makeIntersection, [../symbols/JXG.Point.html#normalizeFace](../symbols/JXG.Point.html#normalizeFace)normalizeFace, [../symbols/JXG.Point.html#setStyle](../symbols/JXG.Point.html#setStyle)setStyle, [../symbols/JXG.Point.html#update](../symbols/JXG.Point.html#update)update, [../symbols/JXG.Point.html#updateRenderer](../symbols/JXG.Point.html#updateRenderer)updateRenderer, [../symbols/JXG.Point.html#updateTransform](../symbols/JXG.Point.html#updateTransform)updateTransform
Methods borrowed from class [../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement: [../symbols/JXG.GeometryElement.html#_set](../symbols/JXG.GeometryElement.html#_set)_set, [../symbols/JXG.GeometryElement.html#addChild](../symbols/JXG.GeometryElement.html#addChild)addChild, [../symbols/JXG.GeometryElement.html#addDescendants](../symbols/JXG.GeometryElement.html#addDescendants)addDescendants, [../symbols/JXG.GeometryElement.html#addParents](../symbols/JXG.GeometryElement.html#addParents)addParents, [../symbols/JXG.GeometryElement.html#addParentsFromJCFunctions](../symbols/JXG.GeometryElement.html#addParentsFromJCFunctions)addParentsFromJCFunctions, [../symbols/JXG.GeometryElement.html#addRotation](../symbols/JXG.GeometryElement.html#addRotation)addRotation, [../symbols/JXG.GeometryElement.html#addTicks](../symbols/JXG.GeometryElement.html#addTicks)addTicks, [../symbols/JXG.GeometryElement.html#addTransform](../symbols/JXG.GeometryElement.html#addTransform)addTransform, [../symbols/JXG.GeometryElement.html#animate](../symbols/JXG.GeometryElement.html#animate)animate, [../symbols/JXG.GeometryElement.html#bounds](../symbols/JXG.GeometryElement.html#bounds)bounds, [../symbols/JXG.GeometryElement.html#clearTrace](../symbols/JXG.GeometryElement.html#clearTrace)clearTrace, [../symbols/JXG.GeometryElement.html#cloneToBackground](../symbols/JXG.GeometryElement.html#cloneToBackground)cloneToBackground, [../symbols/JXG.GeometryElement.html#countChildren](../symbols/JXG.GeometryElement.html#countChildren)countChildren, [../symbols/JXG.GeometryElement.html#createGradient](../symbols/JXG.GeometryElement.html#createGradient)createGradient, [../symbols/JXG.GeometryElement.html#createLabel](../symbols/JXG.GeometryElement.html#createLabel)createLabel, [../symbols/JXG.GeometryElement.html#draggable](../symbols/JXG.GeometryElement.html#draggable)draggable, [../symbols/JXG.GeometryElement.html#eval](../symbols/JXG.GeometryElement.html#eval)eval, [../symbols/JXG.GeometryElement.html#evalVisProp](../symbols/JXG.GeometryElement.html#evalVisProp)evalVisProp, [../symbols/JXG.GeometryElement.html#formatNumberLocale](../symbols/JXG.GeometryElement.html#formatNumberLocale)formatNumberLocale, [../symbols/JXG.GeometryElement.html#fullUpdate](../symbols/JXG.GeometryElement.html#fullUpdate)fullUpdate, [../symbols/JXG.GeometryElement.html#generatePolynomial](../symbols/JXG.GeometryElement.html#generatePolynomial)generatePolynomial, [../symbols/JXG.GeometryElement.html#getAttribute](../symbols/JXG.GeometryElement.html#getAttribute)getAttribute, [../symbols/JXG.GeometryElement.html#getAttributes](../symbols/JXG.GeometryElement.html#getAttributes)getAttributes, [../symbols/JXG.GeometryElement.html#getLabelAnchor](../symbols/JXG.GeometryElement.html#getLabelAnchor)getLabelAnchor, [../symbols/JXG.GeometryElement.html#getName](../symbols/JXG.GeometryElement.html#getName)getName, [../symbols/JXG.GeometryElement.html#getParents](../symbols/JXG.GeometryElement.html#getParents)getParents, [../symbols/JXG.GeometryElement.html#getProperty](../symbols/JXG.GeometryElement.html#getProperty)getProperty, [../symbols/JXG.GeometryElement.html#getSnapSizes](../symbols/JXG.GeometryElement.html#getSnapSizes)getSnapSizes, [../symbols/JXG.GeometryElement.html#getTextAnchor](../symbols/JXG.GeometryElement.html#getTextAnchor)getTextAnchor, [../symbols/JXG.GeometryElement.html#getType](../symbols/JXG.GeometryElement.html#getType)getType, [../symbols/JXG.GeometryElement.html#handleSnapToGrid](../symbols/JXG.GeometryElement.html#handleSnapToGrid)handleSnapToGrid, [../symbols/JXG.GeometryElement.html#hide](../symbols/JXG.GeometryElement.html#hide)hide, [../symbols/JXG.GeometryElement.html#hideElement](../symbols/JXG.GeometryElement.html#hideElement)hideElement, [../symbols/JXG.GeometryElement.html#noHighlight](../symbols/JXG.GeometryElement.html#noHighlight)noHighlight, [../symbols/JXG.GeometryElement.html#normalize](../symbols/JXG.GeometryElement.html#normalize)normalize, [../symbols/JXG.GeometryElement.html#prepareUpdate](../symbols/JXG.GeometryElement.html#prepareUpdate)prepareUpdate, [../symbols/JXG.GeometryElement.html#remove](../symbols/JXG.GeometryElement.html#remove)remove, [../symbols/JXG.GeometryElement.html#removeAllTicks](../symbols/JXG.GeometryElement.html#removeAllTicks)removeAllTicks, [../symbols/JXG.GeometryElement.html#removeChild](../symbols/JXG.GeometryElement.html#removeChild)removeChild, [../symbols/JXG.GeometryElement.html#removeDescendants](../symbols/JXG.GeometryElement.html#removeDescendants)removeDescendants, [../symbols/JXG.GeometryElement.html#removeTicks](../symbols/JXG.GeometryElement.html#removeTicks)removeTicks, [../symbols/JXG.GeometryElement.html#resolveShortcuts](../symbols/JXG.GeometryElement.html#resolveShortcuts)resolveShortcuts, [../symbols/JXG.GeometryElement.html#setArrow](../symbols/JXG.GeometryElement.html#setArrow)setArrow, [../symbols/JXG.GeometryElement.html#setAttribute](../symbols/JXG.GeometryElement.html#setAttribute)setAttribute, [../symbols/JXG.GeometryElement.html#setDash](../symbols/JXG.GeometryElement.html#setDash)setDash, [../symbols/JXG.GeometryElement.html#setDisplayRendNode](../symbols/JXG.GeometryElement.html#setDisplayRendNode)setDisplayRendNode, [../symbols/JXG.GeometryElement.html#setLabel](../symbols/JXG.GeometryElement.html#setLabel)setLabel, [../symbols/JXG.GeometryElement.html#setLabelText](../symbols/JXG.GeometryElement.html#setLabelText)setLabelText, [../symbols/JXG.GeometryElement.html#setName](../symbols/JXG.GeometryElement.html#setName)setName, [../symbols/JXG.GeometryElement.html#setParents](../symbols/JXG.GeometryElement.html#setParents)setParents, [../symbols/JXG.GeometryElement.html#setPosition](../symbols/JXG.GeometryElement.html#setPosition)setPosition, [../symbols/JXG.GeometryElement.html#setPositionDirectly](../symbols/JXG.GeometryElement.html#setPositionDirectly)setPositionDirectly, [../symbols/JXG.GeometryElement.html#setProperty](../symbols/JXG.GeometryElement.html#setProperty)setProperty, [../symbols/JXG.GeometryElement.html#show](../symbols/JXG.GeometryElement.html#show)show, [../symbols/JXG.GeometryElement.html#showElement](../symbols/JXG.GeometryElement.html#showElement)showElement, [../symbols/JXG.GeometryElement.html#snapToPoints](../symbols/JXG.GeometryElement.html#snapToPoints)snapToPoints, [../symbols/JXG.GeometryElement.html#updateVisibility](../symbols/JXG.GeometryElement.html#updateVisibility)updateVisibility, [../symbols/JXG.GeometryElement.html#useLocale](../symbols/JXG.GeometryElement.html#useLocale)useLocale
Methods borrowed from class [../symbols/JXG.CoordsElement.html](../symbols/JXG.CoordsElement.html)JXG.CoordsElement: [../symbols/JXG.CoordsElement.html#_anim](../symbols/JXG.CoordsElement.html#_anim)_anim, [../symbols/JXG.CoordsElement.html#addAnchor](../symbols/JXG.CoordsElement.html#addAnchor)addAnchor, [../symbols/JXG.CoordsElement.html#addConstraint](../symbols/JXG.CoordsElement.html#addConstraint)addConstraint, [../symbols/JXG.CoordsElement.html#Coords](../symbols/JXG.CoordsElement.html#Coords)Coords, [../symbols/JXG.CoordsElement.html#Dist](../symbols/JXG.CoordsElement.html#Dist)Dist, [../symbols/JXG.CoordsElement.html#findClosestSnapValue](../symbols/JXG.CoordsElement.html#findClosestSnapValue)findClosestSnapValue, [../symbols/JXG.CoordsElement.html#free](../symbols/JXG.CoordsElement.html#free)free, [../symbols/JXG.CoordsElement.html#handleAttractors](../symbols/JXG.CoordsElement.html#handleAttractors)handleAttractors, [../symbols/JXG.CoordsElement.html#handleSnapToPoints](../symbols/JXG.CoordsElement.html#handleSnapToPoints)handleSnapToPoints, [../symbols/JXG.CoordsElement.html#makeGlider](../symbols/JXG.CoordsElement.html#makeGlider)makeGlider, [../symbols/JXG.CoordsElement.html#moveAlong](../symbols/JXG.CoordsElement.html#moveAlong)moveAlong, [../symbols/JXG.CoordsElement.html#moveAlongES6](../symbols/JXG.CoordsElement.html#moveAlongES6)moveAlongES6, [../symbols/JXG.CoordsElement.html#moveTo](../symbols/JXG.CoordsElement.html#moveTo)moveTo, [../symbols/JXG.CoordsElement.html#moveToES6](../symbols/JXG.CoordsElement.html#moveToES6)moveToES6, [../symbols/JXG.CoordsElement.html#popSlideObject](../symbols/JXG.CoordsElement.html#popSlideObject)popSlideObject, [../symbols/JXG.CoordsElement.html#setGliderPosition](../symbols/JXG.CoordsElement.html#setGliderPosition)setGliderPosition, [../symbols/JXG.CoordsElement.html#setPositionByTransform](../symbols/JXG.CoordsElement.html#setPositionByTransform)setPositionByTransform, [../symbols/JXG.CoordsElement.html#updateConstraint](../symbols/JXG.CoordsElement.html#updateConstraint)updateConstraint, [../symbols/JXG.CoordsElement.html#updateCoords](../symbols/JXG.CoordsElement.html#updateCoords)updateCoords, [../symbols/JXG.CoordsElement.html#updateGlider](../symbols/JXG.CoordsElement.html#updateGlider)updateGlider, [../symbols/JXG.CoordsElement.html#updateGliderFromParent](../symbols/JXG.CoordsElement.html#updateGliderFromParent)updateGliderFromParent, [../symbols/JXG.CoordsElement.html#visit](../symbols/JXG.CoordsElement.html#visit)visit, [../symbols/JXG.CoordsElement.html#visitES6](../symbols/JXG.CoordsElement.html#visitES6)visitES6, [../symbols/JXG.CoordsElement.html#X](../symbols/JXG.CoordsElement.html#X)X, [../symbols/JXG.CoordsElement.html#XEval](../symbols/JXG.CoordsElement.html#XEval)XEval, [../symbols/JXG.CoordsElement.html#Y](../symbols/JXG.CoordsElement.html#Y)Y, [../symbols/JXG.CoordsElement.html#YEval](../symbols/JXG.CoordsElement.html#YEval)YEval, [../symbols/JXG.CoordsElement.html#Z](../symbols/JXG.CoordsElement.html#Z)Z, [../symbols/JXG.CoordsElement.html#ZEval](../symbols/JXG.CoordsElement.html#ZEval)ZEval

Events borrowed from class [../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement: [../symbols/JXG.GeometryElement.html#event:attribute](../symbols/JXG.GeometryElement.html#event:attribute)attribute, [../symbols/JXG.GeometryElement.html#event:attribute:key](../symbols/JXG.GeometryElement.html#event:attribute:key)attribute:key, [../symbols/JXG.GeometryElement.html#event:down](../symbols/JXG.GeometryElement.html#event:down)down, [../symbols/JXG.GeometryElement.html#event:drag](../symbols/JXG.GeometryElement.html#event:drag)drag, [../symbols/JXG.GeometryElement.html#event:keydrag](../symbols/JXG.GeometryElement.html#event:keydrag)keydrag, [../symbols/JXG.GeometryElement.html#event:mousedown](../symbols/JXG.GeometryElement.html#event:mousedown)mousedown, [../symbols/JXG.GeometryElement.html#event:mousedrag](../symbols/JXG.GeometryElement.html#event:mousedrag)mousedrag, [../symbols/JXG.GeometryElement.html#event:mousemove](../symbols/JXG.GeometryElement.html#event:mousemove)mousemove, [../symbols/JXG.GeometryElement.html#event:mouseout](../symbols/JXG.GeometryElement.html#event:mouseout)mouseout, [../symbols/JXG.GeometryElement.html#event:mouseover](../symbols/JXG.GeometryElement.html#event:mouseover)mouseover, [../symbols/JXG.GeometryElement.html#event:mouseup](../symbols/JXG.GeometryElement.html#event:mouseup)mouseup, [../symbols/JXG.GeometryElement.html#event:move](../symbols/JXG.GeometryElement.html#event:move)move, [../symbols/JXG.GeometryElement.html#event:out](../symbols/JXG.GeometryElement.html#event:out)out, [../symbols/JXG.GeometryElement.html#event:over](../symbols/JXG.GeometryElement.html#event:over)over, [../symbols/JXG.GeometryElement.html#event:pendown](../symbols/JXG.GeometryElement.html#event:pendown)pendown, [../symbols/JXG.GeometryElement.html#event:pendrag](../symbols/JXG.GeometryElement.html#event:pendrag)pendrag, [../symbols/JXG.GeometryElement.html#event:penup](../symbols/JXG.GeometryElement.html#event:penup)penup, [../symbols/JXG.GeometryElement.html#event:touchdown](../symbols/JXG.GeometryElement.html#event:touchdown)touchdown, [../symbols/JXG.GeometryElement.html#event:touchdrag](../symbols/JXG.GeometryElement.html#event:touchdrag)touchdrag, [../symbols/JXG.GeometryElement.html#event:touchup](../symbols/JXG.GeometryElement.html#event:touchup)touchup, [../symbols/JXG.GeometryElement.html#event:up](../symbols/JXG.GeometryElement.html#event:up)up

Element Detail

**Slider**

This element has no direct constructor. To create an instance of this element you have to call [../symbols/JXG.Board.html#create](../symbols/JXG.Board.html#create)JXG.Board#create
with type "slider".

Possible parent array combinations are:

{Array} **start**
{Array} **end**
{Array} **range**

The first two arrays give the start and the end where the slider is drawn
on the board. The third array gives the start and the end of the range the slider operates as the first resp. the
third component of the array. The second component of the third array gives its start value.

Throws:

{Exception}  ****

If the element cannot be constructed with the given parent objects an exception is thrown.

Examples:

// Create a slider with values between 1 and 10, initial position is 5.
var s = board.create('slider', [[1, 2], [3, 2], [1, 5, 10]]);

```

```

// Create a slider taking integer values between 1 and 5. Initial value is 3.
var s = board.create('slider', [[1, 3], [3, 1], [0, 3, 5]], {
snapWidth: 1,
minTicksDistance: 60,
drawLabels: false
});

```

```

// Draggable slider
var s1 = board.create('slider', [[-3, 1], [2, 1],[-10, 1, 10]], {
visible: true,
snapWidth: 2,
point1: {fixed: false},
point2: {fixed: false},
baseline: {fixed: false, needsRegularUpdate: true}
});

```

```

// Set the slider by clicking on the base line: attribute 'moveOnUp'
var s1 = board.create('slider', [[-3,1], [2,1],[-10,1,10]], {
snapWidth: 2,
moveOnUp: true // default value
});

```

```

// Set colors
var sl = board.create('slider', [[-3, 1], [1, 1], [-10, 1, 10]], {

baseline: { strokeColor: 'blue'},
highline: { strokeColor: 'red'},
fillColor: 'yellow',
label: {fontSize: 24, strokeColor: 'orange'},
name: 'xyz', // Not shown, if suffixLabel is set
suffixLabel: 'x = ',
postLabel: ' u'

});

```

```

// Create a "frozen" slider
var sli = board.create('slider', [[-4, 4], [-1.5, 4], [-10, 1, 10]], {
name:'a',
frozen: true
});

```

```

// Use MathJax for slider label (don't forget to load MathJax)
var s = board.create('slider', [[-3, 2], [2, 2], [-10, 1, 10]], {
name: 'A^{(2)}',
suffixLabel: '\\(A^{(2)} = ',
unitLabel: ' \\;km/h ',
postLabel: '\\)',
label: {useMathJax: true}
});

```

```

Attribute Detail

{[../symbols/Line.html](../symbols/Line.html)Line}
**baseline**

Attributes for the base line of the slider.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

{Number}
**digits**

The number of digits of the slider value displayed in the optional text.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

Default Value:

2

{[../symbols/Line.html](../symbols/Line.html)Line}
**highline**

Attributes for the highlighting line of the slider.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

{object}
**intl**

Internationalization support for slider labels.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

var s = board.create('slider', [[-2, 3], [2, 3], [0, 1, 360]], {
name: '&alpha;',
snapWidth: 1,
intl: {
enabled: true,
options: {
style: 'unit',
unit: 'degree',
}
}
});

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

{[../symbols/Label.html](../symbols/Label.html)Label}
**label**

Attributes for the slider label.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

{Boolean}
**moveOnUp**

If true, 'up' events on the baseline will trigger slider moves.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

Default Value:

true

{[../symbols/Point.html](../symbols/Point.html)Point}
**point1**

Attributes for first (left) helper point defining the slider position.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

{[../symbols/Point.html](../symbols/Point.html)Point}
**point2**

Attributes for second (right) helper point defining the slider position.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

{String}
**postLabel**

If not null, this is appended to the value and to unitLabel in the slider label.
Possible types: string, number or function.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

JXG.Slider#suffixLabel

JXG.Slider#unitLabel

Default Value:

null

{Number}
**precision**

The precision of the slider value displayed in the optional text.
Replaced by the attribute "digits".

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/Slider.html#digits](../symbols/Slider.html#digits)Slider#digits

Default Value:

2

{Number}
**size**

Size of slider point.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/Point.html#size](../symbols/Point.html#size)Point#size

Default Value:

6

{Number}
**snapValueDistance**

If the difference between the slider value and one of the elements of snapValues is less
than this number (in user coordinate units), the slider will snap to that value.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/Slider.html#snapValues](../symbols/Slider.html#snapValues)Slider#snapValues

Default Value:

0.0

{Array}
**snapValues**

List of values to snap to. If the glider is within snapValueDistance
(in user coordinate units) of one of these points,
then the glider snaps to that point.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

var n = board.create('slider', [[-2, 3], [4, 3], [1, 5, 100]], {
name: 'n',
snapWidth: 1,
snapValues: [1, 22, 77, 100],
snapValueDistance: 5
});

var k = board.create('slider', [[-2, -1], [4, -1], [-4, 0, 4]], {
name: 'k',
snapWidth: 0.1,
snapValues: [-3, -1, 1, 3],
snapValueDistance: 0.4
});

```

```

See:

[../symbols/Slider.html#snapValueDistance](../symbols/Slider.html#snapValueDistance)Slider#snapValueDistance

Default Value:

empty

{Number}
**snapWidth**

The slider only returns integer multiples of this value, e.g. for discrete values set this property to 1. For
continuous results set this to -1.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

{String}
**suffixLabel**

If not null, this replaces the part "name = " in the slider label.
Possible types: string, number or function.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

JXG.Slider#unitLabel

JXG.Slider#postLabel

Default Value:

null

{[../symbols/Ticks.html](../symbols/Ticks.html)Ticks}
**ticks**

Attributes for the ticks of the base line of the slider.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

{String}
**unitLabel**

If not null, this is appended to the value in the slider label.
Possible types: string, number or function.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

JXG.Slider#suffixLabel

JXG.Slider#postLabel

Default Value:

null

{Boolean}
**withLabel**

Show slider label.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

Default Value:

true

{Boolean}
**withTicks**

Show slider ticks.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

Default Value:

true

Field Detail

{Number}
**_smax**

End value of the slider range.

{Number}
**_smin**

Start value of the slider range.

Method Detail

{Object}
**setMax**(val)

Sets the maximum value of the slider.

Parameters:

{Number} **val**

New maximum value

Returns:

{Object} this object

{Object}
**setMin**(val)

Sets the minimum value of the slider.

Parameters:

{Number} **val**

New minimum value

Returns:

{Object} this object

{Object}
**setValue**(val)

Sets the value of the slider. This call must be followed
by a board update call.

Parameters:

{Number} **val**

New value

Returns:

{Object} this object

{Number}
**Value**()

Returns the current slider value.

Returns:

{Number}

Attributes borrowed from other Elements

Attributes borrowed from class [../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement: [../symbols/JXG.GeometryElement.html#aria](../symbols/JXG.GeometryElement.html#aria)aria, [../symbols/JXG.GeometryElement.html#cssClass](../symbols/JXG.GeometryElement.html#cssClass)cssClass, [../symbols/JXG.GeometryElement.html#dash](../symbols/JXG.GeometryElement.html#dash)dash, [../symbols/JXG.GeometryElement.html#dashScale](../symbols/JXG.GeometryElement.html#dashScale)dashScale, [../symbols/JXG.GeometryElement.html#draft](../symbols/JXG.GeometryElement.html#draft)draft, [../symbols/JXG.GeometryElement.html#dragToTopOfLayer](../symbols/JXG.GeometryElement.html#dragToTopOfLayer)dragToTopOfLayer, [../symbols/JXG.GeometryElement.html#element3D](../symbols/JXG.GeometryElement.html#element3D)element3D, [../symbols/JXG.GeometryElement.html#fillColor](../symbols/JXG.GeometryElement.html#fillColor)fillColor, [../symbols/JXG.GeometryElement.html#fillOpacity](../symbols/JXG.GeometryElement.html#fillOpacity)fillOpacity, [../symbols/JXG.GeometryElement.html#fixed](../symbols/JXG.GeometryElement.html#fixed)fixed, [../symbols/JXG.GeometryElement.html#frozen](../symbols/JXG.GeometryElement.html#frozen)frozen, [../symbols/JXG.GeometryElement.html#gradient](../symbols/JXG.GeometryElement.html#gradient)gradient, [../symbols/JXG.GeometryElement.html#gradientAngle](../symbols/JXG.GeometryElement.html#gradientAngle)gradientAngle, [../symbols/JXG.GeometryElement.html#gradientCX](../symbols/JXG.GeometryElement.html#gradientCX)gradientCX, [../symbols/JXG.GeometryElement.html#gradientCY](../symbols/JXG.GeometryElement.html#gradientCY)gradientCY, [../symbols/JXG.GeometryElement.html#gradientEndOffset](../symbols/JXG.GeometryElement.html#gradientEndOffset)gradientEndOffset, [../symbols/JXG.GeometryElement.html#gradientFR](../symbols/JXG.GeometryElement.html#gradientFR)gradientFR, [../symbols/JXG.GeometryElement.html#gradientFX](../symbols/JXG.GeometryElement.html#gradientFX)gradientFX, [../symbols/JXG.GeometryElement.html#gradientFY](../symbols/JXG.GeometryElement.html#gradientFY)gradientFY, [../symbols/JXG.GeometryElement.html#gradientR](../symbols/JXG.GeometryElement.html#gradientR)gradientR, [../symbols/JXG.GeometryElement.html#gradientSecondColor](../symbols/JXG.GeometryElement.html#gradientSecondColor)gradientSecondColor, [../symbols/JXG.GeometryElement.html#gradientSecondOpacity](../symbols/JXG.GeometryElement.html#gradientSecondOpacity)gradientSecondOpacity, [../symbols/JXG.GeometryElement.html#gradientStartOffset](../symbols/JXG.GeometryElement.html#gradientStartOffset)gradientStartOffset, [../symbols/JXG.GeometryElement.html#highlight](../symbols/JXG.GeometryElement.html#highlight)highlight, [../symbols/JXG.GeometryElement.html#highlightCssClass](../symbols/JXG.GeometryElement.html#highlightCssClass)highlightCssClass, [../symbols/JXG.GeometryElement.html#highlightFillColor](../symbols/JXG.GeometryElement.html#highlightFillColor)highlightFillColor, [../symbols/JXG.GeometryElement.html#highlightFillOpacity](../symbols/JXG.GeometryElement.html#highlightFillOpacity)highlightFillOpacity, [../symbols/JXG.GeometryElement.html#highlightStrokeColor](../symbols/JXG.GeometryElement.html#highlightStrokeColor)highlightStrokeColor, [../symbols/JXG.GeometryElement.html#highlightStrokeOpacity](../symbols/JXG.GeometryElement.html#highlightStrokeOpacity)highlightStrokeOpacity, [../symbols/JXG.GeometryElement.html#highlightStrokeWidth](../symbols/JXG.GeometryElement.html#highlightStrokeWidth)highlightStrokeWidth, [../symbols/JXG.GeometryElement.html#ignoreForLabelAutoposition](../symbols/JXG.GeometryElement.html#ignoreForLabelAutoposition)ignoreForLabelAutoposition, [../symbols/JXG.GeometryElement.html#isLabel](../symbols/JXG.GeometryElement.html#isLabel)isLabel, [../symbols/JXG.GeometryElement.html#layer](../symbols/JXG.GeometryElement.html#layer)layer, [../symbols/JXG.GeometryElement.html#lineCap](../symbols/JXG.GeometryElement.html#lineCap)lineCap, [../symbols/JXG.GeometryElement.html#needsRegularUpdate](../symbols/JXG.GeometryElement.html#needsRegularUpdate)needsRegularUpdate, [../symbols/JXG.GeometryElement.html#nonnegativeOnly](../symbols/JXG.GeometryElement.html#nonnegativeOnly)nonnegativeOnly, [../symbols/JXG.GeometryElement.html#priv](../symbols/JXG.GeometryElement.html#priv)priv, [../symbols/JXG.GeometryElement.html#rotatable](../symbols/JXG.GeometryElement.html#rotatable)rotatable, [../symbols/JXG.GeometryElement.html#scalable](../symbols/JXG.GeometryElement.html#scalable)scalable, [../symbols/JXG.GeometryElement.html#shadow](../symbols/JXG.GeometryElement.html#shadow)shadow, [../symbols/JXG.GeometryElement.html#snapToGrid](../symbols/JXG.GeometryElement.html#snapToGrid)snapToGrid, [../symbols/JXG.GeometryElement.html#strokeColor](../symbols/JXG.GeometryElement.html#strokeColor)strokeColor, [../symbols/JXG.GeometryElement.html#strokeOpacity](../symbols/JXG.GeometryElement.html#strokeOpacity)strokeOpacity, [../symbols/JXG.GeometryElement.html#strokeWidth](../symbols/JXG.GeometryElement.html#strokeWidth)strokeWidth, [../symbols/JXG.GeometryElement.html#tabindex](../symbols/JXG.GeometryElement.html#tabindex)tabindex, [../symbols/JXG.GeometryElement.html#trace](../symbols/JXG.GeometryElement.html#trace)trace, [../symbols/JXG.GeometryElement.html#traceAttributes](../symbols/JXG.GeometryElement.html#traceAttributes)traceAttributes, [../symbols/JXG.GeometryElement.html#transitionDuration](../symbols/JXG.GeometryElement.html#transitionDuration)transitionDuration, [../symbols/JXG.GeometryElement.html#transitionProperties](../symbols/JXG.GeometryElement.html#transitionProperties)transitionProperties, [../symbols/JXG.GeometryElement.html#visible](../symbols/JXG.GeometryElement.html#visible)visible

Fields borrowed from other Elements

Fields borrowed from class [../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement: [../symbols/JXG.GeometryElement.html#_org_type](../symbols/JXG.GeometryElement.html#_org_type)_org_type, [../symbols/JXG.GeometryElement.html#_pos](../symbols/JXG.GeometryElement.html#_pos)_pos, [../symbols/JXG.GeometryElement.html#ancestors](../symbols/JXG.GeometryElement.html#ancestors)ancestors, [../symbols/JXG.GeometryElement.html#baseElement](../symbols/JXG.GeometryElement.html#baseElement)baseElement, [../symbols/JXG.GeometryElement.html#board](../symbols/JXG.GeometryElement.html#board)board, [../symbols/JXG.GeometryElement.html#childElements](../symbols/JXG.GeometryElement.html#childElements)childElements, [../symbols/JXG.GeometryElement.html#descendants](../symbols/JXG.GeometryElement.html#descendants)descendants, [../symbols/JXG.GeometryElement.html#dump](../symbols/JXG.GeometryElement.html#dump)dump, [../symbols/JXG.GeometryElement.html#elementClass](../symbols/JXG.GeometryElement.html#elementClass)elementClass, [../symbols/JXG.GeometryElement.html#elType](../symbols/JXG.GeometryElement.html#elType)elType, [../symbols/JXG.GeometryElement.html#hasLabel](../symbols/JXG.GeometryElement.html#hasLabel)hasLabel, [../symbols/JXG.GeometryElement.html#highlighted](../symbols/JXG.GeometryElement.html#highlighted)highlighted, [../symbols/JXG.GeometryElement.html#id](../symbols/JXG.GeometryElement.html#id)id, [../symbols/JXG.GeometryElement.html#inherits](../symbols/JXG.GeometryElement.html#inherits)inherits, [../symbols/JXG.GeometryElement.html#isDraggable](../symbols/JXG.GeometryElement.html#isDraggable)isDraggable, [../symbols/JXG.GeometryElement.html#isReal](../symbols/JXG.GeometryElement.html#isReal)isReal, [../symbols/JXG.GeometryElement.html#lastDragTime](../symbols/JXG.GeometryElement.html#lastDragTime)lastDragTime, [../symbols/JXG.GeometryElement.html#methodMap](../symbols/JXG.GeometryElement.html#methodMap)methodMap, [../symbols/JXG.GeometryElement.html#mouseover](../symbols/JXG.GeometryElement.html#mouseover)mouseover, [../symbols/JXG.GeometryElement.html#name](../symbols/JXG.GeometryElement.html#name)name, [../symbols/JXG.GeometryElement.html#needsUpdate](../symbols/JXG.GeometryElement.html#needsUpdate)needsUpdate, [../symbols/JXG.GeometryElement.html#notExistingParents](../symbols/JXG.GeometryElement.html#notExistingParents)notExistingParents, [../symbols/JXG.GeometryElement.html#numTraces](../symbols/JXG.GeometryElement.html#numTraces)numTraces, [../symbols/JXG.GeometryElement.html#parents](../symbols/JXG.GeometryElement.html#parents)parents, [../symbols/JXG.GeometryElement.html#quadraticform](../symbols/JXG.GeometryElement.html#quadraticform)quadraticform, [../symbols/JXG.GeometryElement.html#rendNode](../symbols/JXG.GeometryElement.html#rendNode)rendNode, [../symbols/JXG.GeometryElement.html#stdform](../symbols/JXG.GeometryElement.html#stdform)stdform, [../symbols/JXG.GeometryElement.html#subs](../symbols/JXG.GeometryElement.html#subs)subs, [../symbols/JXG.GeometryElement.html#symbolic](../symbols/JXG.GeometryElement.html#symbolic)symbolic, [../symbols/JXG.GeometryElement.html#traces](../symbols/JXG.GeometryElement.html#traces)traces, [../symbols/JXG.GeometryElement.html#transformations](../symbols/JXG.GeometryElement.html#transformations)transformations, [../symbols/JXG.GeometryElement.html#type](../symbols/JXG.GeometryElement.html#type)type, [../symbols/JXG.GeometryElement.html#visProp](../symbols/JXG.GeometryElement.html#visProp)visProp, [../symbols/JXG.GeometryElement.html#visPropCalc](../symbols/JXG.GeometryElement.html#visPropCalc)visPropCalc
Fields borrowed from class [../symbols/JXG.CoordsElement.html](../symbols/JXG.CoordsElement.html)JXG.CoordsElement: [../symbols/JXG.CoordsElement.html#coords](../symbols/JXG.CoordsElement.html#coords)coords, [../symbols/JXG.CoordsElement.html#groups](../symbols/JXG.CoordsElement.html#groups)groups, [../symbols/JXG.CoordsElement.html#isConstrained](../symbols/JXG.CoordsElement.html#isConstrained)isConstrained, [../symbols/JXG.CoordsElement.html#needsUpdateFromParent](../symbols/JXG.CoordsElement.html#needsUpdateFromParent)needsUpdateFromParent, [../symbols/JXG.CoordsElement.html#onPolygon](../symbols/JXG.CoordsElement.html#onPolygon)onPolygon, [../symbols/JXG.CoordsElement.html#position](../symbols/JXG.CoordsElement.html#position)position, [../symbols/JXG.CoordsElement.html#slideObject](../symbols/JXG.CoordsElement.html#slideObject)slideObject, [../symbols/JXG.CoordsElement.html#slideObjects](../symbols/JXG.CoordsElement.html#slideObjects)slideObjects

Methods borrowed from other Elements

Methods borrowed from class [../symbols/Glider.html](../symbols/Glider.html)Glider: [../symbols/Glider.html#startAnimation](../symbols/Glider.html#startAnimation)startAnimation, [../symbols/Glider.html#stopAnimation](../symbols/Glider.html#stopAnimation)stopAnimation
Methods borrowed from class [../symbols/JXG.Point.html](../symbols/JXG.Point.html)JXG.Point: [../symbols/JXG.Point.html#face](../symbols/JXG.Point.html#face)face, [../symbols/JXG.Point.html#hasPoint](../symbols/JXG.Point.html#hasPoint)hasPoint, [../symbols/JXG.Point.html#isOn](../symbols/JXG.Point.html#isOn)isOn, [../symbols/JXG.Point.html#makeIntersection](../symbols/JXG.Point.html#makeIntersection)makeIntersection, [../symbols/JXG.Point.html#normalizeFace](../symbols/JXG.Point.html#normalizeFace)normalizeFace, [../symbols/JXG.Point.html#setStyle](../symbols/JXG.Point.html#setStyle)setStyle, [../symbols/JXG.Point.html#update](../symbols/JXG.Point.html#update)update, [../symbols/JXG.Point.html#updateRenderer](../symbols/JXG.Point.html#updateRenderer)updateRenderer, [../symbols/JXG.Point.html#updateTransform](../symbols/JXG.Point.html#updateTransform)updateTransform
Methods borrowed from class [../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement: [../symbols/JXG.GeometryElement.html#_set](../symbols/JXG.GeometryElement.html#_set)_set, [../symbols/JXG.GeometryElement.html#addChild](../symbols/JXG.GeometryElement.html#addChild)addChild, [../symbols/JXG.GeometryElement.html#addDescendants](../symbols/JXG.GeometryElement.html#addDescendants)addDescendants, [../symbols/JXG.GeometryElement.html#addParents](../symbols/JXG.GeometryElement.html#addParents)addParents, [../symbols/JXG.GeometryElement.html#addParentsFromJCFunctions](../symbols/JXG.GeometryElement.html#addParentsFromJCFunctions)addParentsFromJCFunctions, [../symbols/JXG.GeometryElement.html#addRotation](../symbols/JXG.GeometryElement.html#addRotation)addRotation, [../symbols/JXG.GeometryElement.html#addTicks](../symbols/JXG.GeometryElement.html#addTicks)addTicks, [../symbols/JXG.GeometryElement.html#addTransform](../symbols/JXG.GeometryElement.html#addTransform)addTransform, [../symbols/JXG.GeometryElement.html#animate](../symbols/JXG.GeometryElement.html#animate)animate, [../symbols/JXG.GeometryElement.html#bounds](../symbols/JXG.GeometryElement.html#bounds)bounds, [../symbols/JXG.GeometryElement.html#clearTrace](../symbols/JXG.GeometryElement.html#clearTrace)clearTrace, [../symbols/JXG.GeometryElement.html#cloneToBackground](../symbols/JXG.GeometryElement.html#cloneToBackground)cloneToBackground, [../symbols/JXG.GeometryElement.html#countChildren](../symbols/JXG.GeometryElement.html#countChildren)countChildren, [../symbols/JXG.GeometryElement.html#createGradient](../symbols/JXG.GeometryElement.html#createGradient)createGradient, [../symbols/JXG.GeometryElement.html#createLabel](../symbols/JXG.GeometryElement.html#createLabel)createLabel, [../symbols/JXG.GeometryElement.html#draggable](../symbols/JXG.GeometryElement.html#draggable)draggable, [../symbols/JXG.GeometryElement.html#eval](../symbols/JXG.GeometryElement.html#eval)eval, [../symbols/JXG.GeometryElement.html#evalVisProp](../symbols/JXG.GeometryElement.html#evalVisProp)evalVisProp, [../symbols/JXG.GeometryElement.html#formatNumberLocale](../symbols/JXG.GeometryElement.html#formatNumberLocale)formatNumberLocale, [../symbols/JXG.GeometryElement.html#fullUpdate](../symbols/JXG.GeometryElement.html#fullUpdate)fullUpdate, [../symbols/JXG.GeometryElement.html#generatePolynomial](../symbols/JXG.GeometryElement.html#generatePolynomial)generatePolynomial, [../symbols/JXG.GeometryElement.html#getAttribute](../symbols/JXG.GeometryElement.html#getAttribute)getAttribute, [../symbols/JXG.GeometryElement.html#getAttributes](../symbols/JXG.GeometryElement.html#getAttributes)getAttributes, [../symbols/JXG.GeometryElement.html#getLabelAnchor](../symbols/JXG.GeometryElement.html#getLabelAnchor)getLabelAnchor, [../symbols/JXG.GeometryElement.html#getName](../symbols/JXG.GeometryElement.html#getName)getName, [../symbols/JXG.GeometryElement.html#getParents](../symbols/JXG.GeometryElement.html#getParents)getParents, [../symbols/JXG.GeometryElement.html#getProperty](../symbols/JXG.GeometryElement.html#getProperty)getProperty, [../symbols/JXG.GeometryElement.html#getSnapSizes](../symbols/JXG.GeometryElement.html#getSnapSizes)getSnapSizes, [../symbols/JXG.GeometryElement.html#getTextAnchor](../symbols/JXG.GeometryElement.html#getTextAnchor)getTextAnchor, [../symbols/JXG.GeometryElement.html#getType](../symbols/JXG.GeometryElement.html#getType)getType, [../symbols/JXG.GeometryElement.html#handleSnapToGrid](../symbols/JXG.GeometryElement.html#handleSnapToGrid)handleSnapToGrid, [../symbols/JXG.GeometryElement.html#hide](../symbols/JXG.GeometryElement.html#hide)hide, [../symbols/JXG.GeometryElement.html#hideElement](../symbols/JXG.GeometryElement.html#hideElement)hideElement, [../symbols/JXG.GeometryElement.html#noHighlight](../symbols/JXG.GeometryElement.html#noHighlight)noHighlight, [../symbols/JXG.GeometryElement.html#normalize](../symbols/JXG.GeometryElement.html#normalize)normalize, [../symbols/JXG.GeometryElement.html#prepareUpdate](../symbols/JXG.GeometryElement.html#prepareUpdate)prepareUpdate, [../symbols/JXG.GeometryElement.html#remove](../symbols/JXG.GeometryElement.html#remove)remove, [../symbols/JXG.GeometryElement.html#removeAllTicks](../symbols/JXG.GeometryElement.html#removeAllTicks)removeAllTicks, [../symbols/JXG.GeometryElement.html#removeChild](../symbols/JXG.GeometryElement.html#removeChild)removeChild, [../symbols/JXG.GeometryElement.html#removeDescendants](../symbols/JXG.GeometryElement.html#removeDescendants)removeDescendants, [../symbols/JXG.GeometryElement.html#removeTicks](../symbols/JXG.GeometryElement.html#removeTicks)removeTicks, [../symbols/JXG.GeometryElement.html#resolveShortcuts](../symbols/JXG.GeometryElement.html#resolveShortcuts)resolveShortcuts, [../symbols/JXG.GeometryElement.html#setArrow](../symbols/JXG.GeometryElement.html#setArrow)setArrow, [../symbols/JXG.GeometryElement.html#setAttribute](../symbols/JXG.GeometryElement.html#setAttribute)setAttribute, [../symbols/JXG.GeometryElement.html#setDash](../symbols/JXG.GeometryElement.html#setDash)setDash, [../symbols/JXG.GeometryElement.html#setDisplayRendNode](../symbols/JXG.GeometryElement.html#setDisplayRendNode)setDisplayRendNode, [../symbols/JXG.GeometryElement.html#setLabel](../symbols/JXG.GeometryElement.html#setLabel)setLabel, [../symbols/JXG.GeometryElement.html#setLabelText](../symbols/JXG.GeometryElement.html#setLabelText)setLabelText, [../symbols/JXG.GeometryElement.html#setName](../symbols/JXG.GeometryElement.html#setName)setName, [../symbols/JXG.GeometryElement.html#setParents](../symbols/JXG.GeometryElement.html#setParents)setParents, [../symbols/JXG.GeometryElement.html#setPosition](../symbols/JXG.GeometryElement.html#setPosition)setPosition, [../symbols/JXG.GeometryElement.html#setPositionDirectly](../symbols/JXG.GeometryElement.html#setPositionDirectly)setPositionDirectly, [../symbols/JXG.GeometryElement.html#setProperty](../symbols/JXG.GeometryElement.html#setProperty)setProperty, [../symbols/JXG.GeometryElement.html#show](../symbols/JXG.GeometryElement.html#show)show, [../symbols/JXG.GeometryElement.html#showElement](../symbols/JXG.GeometryElement.html#showElement)showElement, [../symbols/JXG.GeometryElement.html#snapToPoints](../symbols/JXG.GeometryElement.html#snapToPoints)snapToPoints, [../symbols/JXG.GeometryElement.html#updateVisibility](../symbols/JXG.GeometryElement.html#updateVisibility)updateVisibility, [../symbols/JXG.GeometryElement.html#useLocale](../symbols/JXG.GeometryElement.html#useLocale)useLocale
Methods borrowed from class [../symbols/JXG.CoordsElement.html](../symbols/JXG.CoordsElement.html)JXG.CoordsElement: [../symbols/JXG.CoordsElement.html#_anim](../symbols/JXG.CoordsElement.html#_anim)_anim, [../symbols/JXG.CoordsElement.html#addAnchor](../symbols/JXG.CoordsElement.html#addAnchor)addAnchor, [../symbols/JXG.CoordsElement.html#addConstraint](../symbols/JXG.CoordsElement.html#addConstraint)addConstraint, [../symbols/JXG.CoordsElement.html#Coords](../symbols/JXG.CoordsElement.html#Coords)Coords, [../symbols/JXG.CoordsElement.html#Dist](../symbols/JXG.CoordsElement.html#Dist)Dist, [../symbols/JXG.CoordsElement.html#findClosestSnapValue](../symbols/JXG.CoordsElement.html#findClosestSnapValue)findClosestSnapValue, [../symbols/JXG.CoordsElement.html#free](../symbols/JXG.CoordsElement.html#free)free, [../symbols/JXG.CoordsElement.html#handleAttractors](../symbols/JXG.CoordsElement.html#handleAttractors)handleAttractors, [../symbols/JXG.CoordsElement.html#handleSnapToPoints](../symbols/JXG.CoordsElement.html#handleSnapToPoints)handleSnapToPoints, [../symbols/JXG.CoordsElement.html#makeGlider](../symbols/JXG.CoordsElement.html#makeGlider)makeGlider, [../symbols/JXG.CoordsElement.html#moveAlong](../symbols/JXG.CoordsElement.html#moveAlong)moveAlong, [../symbols/JXG.CoordsElement.html#moveAlongES6](../symbols/JXG.CoordsElement.html#moveAlongES6)moveAlongES6, [../symbols/JXG.CoordsElement.html#moveTo](../symbols/JXG.CoordsElement.html#moveTo)moveTo, [../symbols/JXG.CoordsElement.html#moveToES6](../symbols/JXG.CoordsElement.html#moveToES6)moveToES6, [../symbols/JXG.CoordsElement.html#popSlideObject](../symbols/JXG.CoordsElement.html#popSlideObject)popSlideObject, [../symbols/JXG.CoordsElement.html#setGliderPosition](../symbols/JXG.CoordsElement.html#setGliderPosition)setGliderPosition, [../symbols/JXG.CoordsElement.html#setPositionByTransform](../symbols/JXG.CoordsElement.html#setPositionByTransform)setPositionByTransform, [../symbols/JXG.CoordsElement.html#updateConstraint](../symbols/JXG.CoordsElement.html#updateConstraint)updateConstraint, [../symbols/JXG.CoordsElement.html#updateCoords](../symbols/JXG.CoordsElement.html#updateCoords)updateCoords, [../symbols/JXG.CoordsElement.html#updateGlider](../symbols/JXG.CoordsElement.html#updateGlider)updateGlider, [../symbols/JXG.CoordsElement.html#updateGliderFromParent](../symbols/JXG.CoordsElement.html#updateGliderFromParent)updateGliderFromParent, [../symbols/JXG.CoordsElement.html#visit](../symbols/JXG.CoordsElement.html#visit)visit, [../symbols/JXG.CoordsElement.html#visitES6](../symbols/JXG.CoordsElement.html#visitES6)visitES6, [../symbols/JXG.CoordsElement.html#X](../symbols/JXG.CoordsElement.html#X)X, [../symbols/JXG.CoordsElement.html#XEval](../symbols/JXG.CoordsElement.html#XEval)XEval, [../symbols/JXG.CoordsElement.html#Y](../symbols/JXG.CoordsElement.html#Y)Y, [../symbols/JXG.CoordsElement.html#YEval](../symbols/JXG.CoordsElement.html#YEval)YEval, [../symbols/JXG.CoordsElement.html#Z](../symbols/JXG.CoordsElement.html#Z)Z, [../symbols/JXG.CoordsElement.html#ZEval](../symbols/JXG.CoordsElement.html#ZEval)ZEval

Events borrowed from other Elements

Events borrowed from class [../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement: [../symbols/JXG.GeometryElement.html#event:attribute](../symbols/JXG.GeometryElement.html#event:attribute)attribute, [../symbols/JXG.GeometryElement.html#event:attribute:key](../symbols/JXG.GeometryElement.html#event:attribute:key)attribute:key, [../symbols/JXG.GeometryElement.html#event:down](../symbols/JXG.GeometryElement.html#event:down)down, [../symbols/JXG.GeometryElement.html#event:drag](../symbols/JXG.GeometryElement.html#event:drag)drag, [../symbols/JXG.GeometryElement.html#event:keydrag](../symbols/JXG.GeometryElement.html#event:keydrag)keydrag, [../symbols/JXG.GeometryElement.html#event:mousedown](../symbols/JXG.GeometryElement.html#event:mousedown)mousedown, [../symbols/JXG.GeometryElement.html#event:mousedrag](../symbols/JXG.GeometryElement.html#event:mousedrag)mousedrag, [../symbols/JXG.GeometryElement.html#event:mousemove](../symbols/JXG.GeometryElement.html#event:mousemove)mousemove, [../symbols/JXG.GeometryElement.html#event:mouseout](../symbols/JXG.GeometryElement.html#event:mouseout)mouseout, [../symbols/JXG.GeometryElement.html#event:mouseover](../symbols/JXG.GeometryElement.html#event:mouseover)mouseover, [../symbols/JXG.GeometryElement.html#event:mouseup](../symbols/JXG.GeometryElement.html#event:mouseup)mouseup, [../symbols/JXG.GeometryElement.html#event:move](../symbols/JXG.GeometryElement.html#event:move)move, [../symbols/JXG.GeometryElement.html#event:out](../symbols/JXG.GeometryElement.html#event:out)out, [../symbols/JXG.GeometryElement.html#event:over](../symbols/JXG.GeometryElement.html#event:over)over, [../symbols/JXG.GeometryElement.html#event:pendown](../symbols/JXG.GeometryElement.html#event:pendown)pendown, [../symbols/JXG.GeometryElement.html#event:pendrag](../symbols/JXG.GeometryElement.html#event:pendrag)pendrag, [../symbols/JXG.GeometryElement.html#event:penup](../symbols/JXG.GeometryElement.html#event:penup)penup, [../symbols/JXG.GeometryElement.html#event:touchdown](../symbols/JXG.GeometryElement.html#event:touchdown)touchdown, [../symbols/JXG.GeometryElement.html#event:touchdrag](../symbols/JXG.GeometryElement.html#event:touchdrag)touchdrag, [../symbols/JXG.GeometryElement.html#event:touchup](../symbols/JXG.GeometryElement.html#event:touchup)touchup, [../symbols/JXG.GeometryElement.html#event:up](../symbols/JXG.GeometryElement.html#event:up)up

Documentation generated by [https://www.npmjs.com/package/jsdoc-toolkit](https://www.npmjs.com/package/jsdoc-toolkit)JsDoc Toolkit 2.4.0 on Wed Nov 19 2025 13:52:21 GMT+0100 (Mitteleuropäische Normalzeit)