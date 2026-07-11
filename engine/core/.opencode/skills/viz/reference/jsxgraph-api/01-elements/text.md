#

Element Text

**[../symbols/JXG.CoordsElement.html](../symbols/JXG.CoordsElement.html)JXG.CoordsElement,JXG.GeometryElement**
↳ **[../symbols/JXG.Text.html](../symbols/JXG.Text.html)JXG.Text**
↳ **Text**

Constructs a text element.

The coordinates can either be absolute (i.e. respective to the coordinate system of the board) or be relative to the coordinates of an element
given in [../symbols/Text.html#anchor](../symbols/Text.html#anchor)Text#anchor.

HTML, MathJaX, KaTeX and GEONExT syntax can be handled.

There are two ways to display texts:

-  using the text element of the renderer (canvas or svg). In most cases this is the suitable approach if speed matters.
However, advanced rendering like MathJax, KaTeX or HTML/CSS are not possible.

-  using HTML <div>. This is the most flexible approach. The drawback is that HTML can only be display "above" the geometry elements.
If HTML should be displayed in an inbetween layer, conder to use an element of type [../symbols/ForeignObject.html](../symbols/ForeignObject.html)ForeignObject (available in svg renderer, only).

*Defined in: * [../symbols/src/src_base_text.js.html](../symbols/src/src_base_text.js.html)text.js.

Extends
[../symbols/JXG.Text.html](../symbols/JXG.Text.html)JXG.Text.

Element Summary

Constructor Attributes
Constructor Name and Description

**[../symbols/Text.html#constructor](../symbols/Text.html#constructor)Text**

Attributes Summary

Field Attributes
Field Name and Description

**[../symbols/Text.html#anchor](../symbols/Text.html#anchor)anchor**

Anchor element [../symbols/Point.html](../symbols/Point.html)Point, [../symbols/Text.html](../symbols/Text.html)Text or [../symbols/Image.html](../symbols/Image.html)Image of the text.

**[../symbols/Text.html#anchorX](../symbols/Text.html#anchorX)anchorX**

The horizontal alignment of the text.

**[../symbols/Text.html#anchorY](../symbols/Text.html#anchorY)anchorY**

The vertical alignment of the text.

**[../symbols/Text.html#attractors](../symbols/Text.html#attractors)attractors**

List of attractor elements.

**[../symbols/Text.html#cssClass](../symbols/Text.html#cssClass)cssClass**

Apply CSS classes to the text in non-highlighted view.

**[../symbols/Text.html#cssDefaultStyle](../symbols/Text.html#cssDefaultStyle)cssDefaultStyle**

Default CSS properties of the HTML text element.

**[../symbols/Text.html#cssStyle](../symbols/Text.html#cssStyle)cssStyle**

CSS properties of the HTML text element.

**[../symbols/Text.html#digits](../symbols/Text.html#digits)digits**

Used to round texts given by a number.

**[../symbols/Text.html#display](../symbols/Text.html#display)display**

Determines the rendering method of the text.

**[../symbols/Text.html#dragArea](../symbols/Text.html#dragArea)dragArea**

Sensitive area for dragging the text.

**[../symbols/Text.html#fontSize](../symbols/Text.html#fontSize)fontSize**

The font size in pixels.

**[../symbols/Text.html#fontUnit](../symbols/Text.html#fontUnit)fontUnit**

CSS unit for the font size of a text element.

**[../symbols/Text.html#formatNumber](../symbols/Text.html#formatNumber)formatNumber**

If the text content is solely a number and
this attribute is true (default) then the number is either formatted
according to the number of digits
given by the attribute 'digits' or converted into a fraction if 'toFraction'
is true.

**[../symbols/Text.html#highlightCssClass](../symbols/Text.html#highlightCssClass)highlightCssClass**

Apply CSS classes to the text in highlighted view.

**[../symbols/Text.html#highlightCssDefaultStyle](../symbols/Text.html#highlightCssDefaultStyle)highlightCssDefaultStyle**

Default CSS properties of the HTML text element in case of highlighting.

**[../symbols/Text.html#highlightCssStyle](../symbols/Text.html#highlightCssStyle)highlightCssStyle**

CSS properties of the HTML text element in case of highlighting.

**[../symbols/Text.html#intl](../symbols/Text.html#intl)intl**

Internationalization support for texts consisting of a number only.

**[../symbols/Text.html#isLabel](../symbols/Text.html#isLabel)isLabel**

If enabled, the text will be handled as label.

**[../symbols/Text.html#katexMacros](../symbols/Text.html#katexMacros)katexMacros**

Object or function returning an object that contains macros for KaTeX.

**[../symbols/Text.html#parse](../symbols/Text.html#parse)parse**

If set to true, the text is parsed and evaluated.

**[../symbols/Text.html#rotate](../symbols/Text.html#rotate)rotate**

Text rotation in degrees.

**[../symbols/Text.html#snapSizeX](../symbols/Text.html#snapSizeX)snapSizeX**

Defines together with [../symbols/Text.html#snapSizeY](../symbols/Text.html#snapSizeY)Text#snapSizeY the grid the text snaps on to.

**[../symbols/Text.html#snapSizeY](../symbols/Text.html#snapSizeY)snapSizeY**

Defines together with [../symbols/Text.html#snapSizeX](../symbols/Text.html#snapSizeX)Text#snapSizeX the grid the text snaps on to.

**[../symbols/Text.html#toFraction](../symbols/Text.html#toFraction)toFraction**

Display number as integer + nominator / denominator.

**[../symbols/Text.html#useASCIIMathML](../symbols/Text.html#useASCIIMathML)useASCIIMathML**

If true, the input will be given to ASCIIMathML before rendering.

**[../symbols/Text.html#useCaja](../symbols/Text.html#useCaja)useCaja**

If set to true and caja's sanitizeHTML function can be found it
will be used to sanitize text output.

**[../symbols/Text.html#useKatex](../symbols/Text.html#useKatex)useKatex**

If true, KaTeX will be used to render the input string.

**[../symbols/Text.html#useMathJax](../symbols/Text.html#useMathJax)useMathJax**

If true, MathJax will be used to render the input string.

**[../symbols/Text.html#visible](../symbols/Text.html#visible)visible**

Methods borrowed from class [../symbols/JXG.Text.html](../symbols/JXG.Text.html)JXG.Text: [../symbols/JXG.Text.html#_createFctUpdateText](../symbols/JXG.Text.html#_createFctUpdateText)_createFctUpdateText, [../symbols/JXG.Text.html#_setText](../symbols/JXG.Text.html#_setText)_setText, [../symbols/JXG.Text.html#bounds](../symbols/JXG.Text.html#bounds)bounds, [../symbols/JXG.Text.html#calculateScore](../symbols/JXG.Text.html#calculateScore)calculateScore, [../symbols/JXG.Text.html#checkForSizeUpdate](../symbols/JXG.Text.html#checkForSizeUpdate)checkForSizeUpdate, [../symbols/JXG.Text.html#convertGeonext2CSS](../symbols/JXG.Text.html#convertGeonext2CSS)convertGeonext2CSS, [../symbols/JXG.Text.html#convertGeonextAndSketchometry2CSS](../symbols/JXG.Text.html#convertGeonextAndSketchometry2CSS)convertGeonextAndSketchometry2CSS, [../symbols/JXG.Text.html#convertSketchometry2CSS](../symbols/JXG.Text.html#convertSketchometry2CSS)convertSketchometry2CSS, [../symbols/JXG.Text.html#crudeSizeEstimate](../symbols/JXG.Text.html#crudeSizeEstimate)crudeSizeEstimate, [../symbols/JXG.Text.html#escapeTicks](../symbols/JXG.Text.html#escapeTicks)escapeTicks, [../symbols/JXG.Text.html#expandShortMath](../symbols/JXG.Text.html#expandShortMath)expandShortMath, [../symbols/JXG.Text.html#generateTerm](../symbols/JXG.Text.html#generateTerm)generateTerm, [../symbols/JXG.Text.html#getAnchorX](../symbols/JXG.Text.html#getAnchorX)getAnchorX, [../symbols/JXG.Text.html#getAnchorY](../symbols/JXG.Text.html#getAnchorY)getAnchorY, [../symbols/JXG.Text.html#getNumberOfConflicts](../symbols/JXG.Text.html#getNumberOfConflicts)getNumberOfConflicts, [../symbols/JXG.Text.html#getSize](../symbols/JXG.Text.html#getSize)getSize, [../symbols/JXG.Text.html#hasPoint](../symbols/JXG.Text.html#hasPoint)hasPoint, [../symbols/JXG.Text.html#notifyParents](../symbols/JXG.Text.html#notifyParents)notifyParents, [../symbols/JXG.Text.html#poorMansTeX](../symbols/JXG.Text.html#poorMansTeX)poorMansTeX, [../symbols/JXG.Text.html#replaceSub](../symbols/JXG.Text.html#replaceSub)replaceSub, [../symbols/JXG.Text.html#replaceSup](../symbols/JXG.Text.html#replaceSup)replaceSup, [../symbols/JXG.Text.html#setAutoPosition](../symbols/JXG.Text.html#setAutoPosition)setAutoPosition, [../symbols/JXG.Text.html#setCoords](../symbols/JXG.Text.html#setCoords)setCoords, [../symbols/JXG.Text.html#setText](../symbols/JXG.Text.html#setText)setText, [../symbols/JXG.Text.html#setTextJessieCode](../symbols/JXG.Text.html#setTextJessieCode)setTextJessieCode, [../symbols/JXG.Text.html#unescapeTicks](../symbols/JXG.Text.html#unescapeTicks)unescapeTicks, [../symbols/JXG.Text.html#update](../symbols/JXG.Text.html#update)update, [../symbols/JXG.Text.html#updateRenderer](../symbols/JXG.Text.html#updateRenderer)updateRenderer, [../symbols/JXG.Text.html#updateSize](../symbols/JXG.Text.html#updateSize)updateSize, [../symbols/JXG.Text.html#updateText](../symbols/JXG.Text.html#updateText)updateText, [../symbols/JXG.Text.html#utf8_decode](../symbols/JXG.Text.html#utf8_decode)utf8_decode, [../symbols/JXG.Text.html#valueTagToJessieCode](../symbols/JXG.Text.html#valueTagToJessieCode)valueTagToJessieCode
Methods borrowed from class [../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement: [../symbols/JXG.GeometryElement.html#_set](../symbols/JXG.GeometryElement.html#_set)_set, [../symbols/JXG.GeometryElement.html#addChild](../symbols/JXG.GeometryElement.html#addChild)addChild, [../symbols/JXG.GeometryElement.html#addDescendants](../symbols/JXG.GeometryElement.html#addDescendants)addDescendants, [../symbols/JXG.GeometryElement.html#addParents](../symbols/JXG.GeometryElement.html#addParents)addParents, [../symbols/JXG.GeometryElement.html#addParentsFromJCFunctions](../symbols/JXG.GeometryElement.html#addParentsFromJCFunctions)addParentsFromJCFunctions, [../symbols/JXG.GeometryElement.html#addRotation](../symbols/JXG.GeometryElement.html#addRotation)addRotation, [../symbols/JXG.GeometryElement.html#addTicks](../symbols/JXG.GeometryElement.html#addTicks)addTicks, [../symbols/JXG.GeometryElement.html#addTransform](../symbols/JXG.GeometryElement.html#addTransform)addTransform, [../symbols/JXG.GeometryElement.html#animate](../symbols/JXG.GeometryElement.html#animate)animate, [../symbols/JXG.GeometryElement.html#clearTrace](../symbols/JXG.GeometryElement.html#clearTrace)clearTrace, [../symbols/JXG.GeometryElement.html#cloneToBackground](../symbols/JXG.GeometryElement.html#cloneToBackground)cloneToBackground, [../symbols/JXG.GeometryElement.html#countChildren](../symbols/JXG.GeometryElement.html#countChildren)countChildren, [../symbols/JXG.GeometryElement.html#createGradient](../symbols/JXG.GeometryElement.html#createGradient)createGradient, [../symbols/JXG.GeometryElement.html#createLabel](../symbols/JXG.GeometryElement.html#createLabel)createLabel, [../symbols/JXG.GeometryElement.html#draggable](../symbols/JXG.GeometryElement.html#draggable)draggable, [../symbols/JXG.GeometryElement.html#eval](../symbols/JXG.GeometryElement.html#eval)eval, [../symbols/JXG.GeometryElement.html#evalVisProp](../symbols/JXG.GeometryElement.html#evalVisProp)evalVisProp, [../symbols/JXG.GeometryElement.html#formatNumberLocale](../symbols/JXG.GeometryElement.html#formatNumberLocale)formatNumberLocale, [../symbols/JXG.GeometryElement.html#fullUpdate](../symbols/JXG.GeometryElement.html#fullUpdate)fullUpdate, [../symbols/JXG.GeometryElement.html#generatePolynomial](../symbols/JXG.GeometryElement.html#generatePolynomial)generatePolynomial, [../symbols/JXG.GeometryElement.html#getAttribute](../symbols/JXG.GeometryElement.html#getAttribute)getAttribute, [../symbols/JXG.GeometryElement.html#getAttributes](../symbols/JXG.GeometryElement.html#getAttributes)getAttributes, [../symbols/JXG.GeometryElement.html#getLabelAnchor](../symbols/JXG.GeometryElement.html#getLabelAnchor)getLabelAnchor, [../symbols/JXG.GeometryElement.html#getName](../symbols/JXG.GeometryElement.html#getName)getName, [../symbols/JXG.GeometryElement.html#getParents](../symbols/JXG.GeometryElement.html#getParents)getParents, [../symbols/JXG.GeometryElement.html#getProperty](../symbols/JXG.GeometryElement.html#getProperty)getProperty, [../symbols/JXG.GeometryElement.html#getSnapSizes](../symbols/JXG.GeometryElement.html#getSnapSizes)getSnapSizes, [../symbols/JXG.GeometryElement.html#getTextAnchor](../symbols/JXG.GeometryElement.html#getTextAnchor)getTextAnchor, [../symbols/JXG.GeometryElement.html#getType](../symbols/JXG.GeometryElement.html#getType)getType, [../symbols/JXG.GeometryElement.html#handleSnapToGrid](../symbols/JXG.GeometryElement.html#handleSnapToGrid)handleSnapToGrid, [../symbols/JXG.GeometryElement.html#hide](../symbols/JXG.GeometryElement.html#hide)hide, [../symbols/JXG.GeometryElement.html#hideElement](../symbols/JXG.GeometryElement.html#hideElement)hideElement, [../symbols/JXG.GeometryElement.html#noHighlight](../symbols/JXG.GeometryElement.html#noHighlight)noHighlight, [../symbols/JXG.GeometryElement.html#normalize](../symbols/JXG.GeometryElement.html#normalize)normalize, [../symbols/JXG.GeometryElement.html#prepareUpdate](../symbols/JXG.GeometryElement.html#prepareUpdate)prepareUpdate, [../symbols/JXG.GeometryElement.html#remove](../symbols/JXG.GeometryElement.html#remove)remove, [../symbols/JXG.GeometryElement.html#removeAllTicks](../symbols/JXG.GeometryElement.html#removeAllTicks)removeAllTicks, [../symbols/JXG.GeometryElement.html#removeChild](../symbols/JXG.GeometryElement.html#removeChild)removeChild, [../symbols/JXG.GeometryElement.html#removeDescendants](../symbols/JXG.GeometryElement.html#removeDescendants)removeDescendants, [../symbols/JXG.GeometryElement.html#removeTicks](../symbols/JXG.GeometryElement.html#removeTicks)removeTicks, [../symbols/JXG.GeometryElement.html#resolveShortcuts](../symbols/JXG.GeometryElement.html#resolveShortcuts)resolveShortcuts, [../symbols/JXG.GeometryElement.html#setArrow](../symbols/JXG.GeometryElement.html#setArrow)setArrow, [../symbols/JXG.GeometryElement.html#setAttribute](../symbols/JXG.GeometryElement.html#setAttribute)setAttribute, [../symbols/JXG.GeometryElement.html#setDash](../symbols/JXG.GeometryElement.html#setDash)setDash, [../symbols/JXG.GeometryElement.html#setDisplayRendNode](../symbols/JXG.GeometryElement.html#setDisplayRendNode)setDisplayRendNode, [../symbols/JXG.GeometryElement.html#setLabel](../symbols/JXG.GeometryElement.html#setLabel)setLabel, [../symbols/JXG.GeometryElement.html#setLabelText](../symbols/JXG.GeometryElement.html#setLabelText)setLabelText, [../symbols/JXG.GeometryElement.html#setName](../symbols/JXG.GeometryElement.html#setName)setName, [../symbols/JXG.GeometryElement.html#setParents](../symbols/JXG.GeometryElement.html#setParents)setParents, [../symbols/JXG.GeometryElement.html#setPosition](../symbols/JXG.GeometryElement.html#setPosition)setPosition, [../symbols/JXG.GeometryElement.html#setPositionDirectly](../symbols/JXG.GeometryElement.html#setPositionDirectly)setPositionDirectly, [../symbols/JXG.GeometryElement.html#setProperty](../symbols/JXG.GeometryElement.html#setProperty)setProperty, [../symbols/JXG.GeometryElement.html#show](../symbols/JXG.GeometryElement.html#show)show, [../symbols/JXG.GeometryElement.html#showElement](../symbols/JXG.GeometryElement.html#showElement)showElement, [../symbols/JXG.GeometryElement.html#snapToPoints](../symbols/JXG.GeometryElement.html#snapToPoints)snapToPoints, [../symbols/JXG.GeometryElement.html#updateVisibility](../symbols/JXG.GeometryElement.html#updateVisibility)updateVisibility, [../symbols/JXG.GeometryElement.html#useLocale](../symbols/JXG.GeometryElement.html#useLocale)useLocale
Methods borrowed from class [../symbols/JXG.CoordsElement.html](../symbols/JXG.CoordsElement.html)JXG.CoordsElement: [../symbols/JXG.CoordsElement.html#_anim](../symbols/JXG.CoordsElement.html#_anim)_anim, [../symbols/JXG.CoordsElement.html#addAnchor](../symbols/JXG.CoordsElement.html#addAnchor)addAnchor, [../symbols/JXG.CoordsElement.html#addConstraint](../symbols/JXG.CoordsElement.html#addConstraint)addConstraint, [../symbols/JXG.CoordsElement.html#Coords](../symbols/JXG.CoordsElement.html#Coords)Coords, [../symbols/JXG.CoordsElement.html#Dist](../symbols/JXG.CoordsElement.html#Dist)Dist, [../symbols/JXG.CoordsElement.html#findClosestSnapValue](../symbols/JXG.CoordsElement.html#findClosestSnapValue)findClosestSnapValue, [../symbols/JXG.CoordsElement.html#free](../symbols/JXG.CoordsElement.html#free)free, [../symbols/JXG.CoordsElement.html#handleAttractors](../symbols/JXG.CoordsElement.html#handleAttractors)handleAttractors, [../symbols/JXG.CoordsElement.html#handleSnapToPoints](../symbols/JXG.CoordsElement.html#handleSnapToPoints)handleSnapToPoints, [../symbols/JXG.CoordsElement.html#makeGlider](../symbols/JXG.CoordsElement.html#makeGlider)makeGlider, [../symbols/JXG.CoordsElement.html#moveAlong](../symbols/JXG.CoordsElement.html#moveAlong)moveAlong, [../symbols/JXG.CoordsElement.html#moveAlongES6](../symbols/JXG.CoordsElement.html#moveAlongES6)moveAlongES6, [../symbols/JXG.CoordsElement.html#moveTo](../symbols/JXG.CoordsElement.html#moveTo)moveTo, [../symbols/JXG.CoordsElement.html#moveToES6](../symbols/JXG.CoordsElement.html#moveToES6)moveToES6, [../symbols/JXG.CoordsElement.html#popSlideObject](../symbols/JXG.CoordsElement.html#popSlideObject)popSlideObject, [../symbols/JXG.CoordsElement.html#setGliderPosition](../symbols/JXG.CoordsElement.html#setGliderPosition)setGliderPosition, [../symbols/JXG.CoordsElement.html#setPositionByTransform](../symbols/JXG.CoordsElement.html#setPositionByTransform)setPositionByTransform, [../symbols/JXG.CoordsElement.html#updateConstraint](../symbols/JXG.CoordsElement.html#updateConstraint)updateConstraint, [../symbols/JXG.CoordsElement.html#updateCoords](../symbols/JXG.CoordsElement.html#updateCoords)updateCoords, [../symbols/JXG.CoordsElement.html#updateGlider](../symbols/JXG.CoordsElement.html#updateGlider)updateGlider, [../symbols/JXG.CoordsElement.html#updateGliderFromParent](../symbols/JXG.CoordsElement.html#updateGliderFromParent)updateGliderFromParent, [../symbols/JXG.CoordsElement.html#updateTransform](../symbols/JXG.CoordsElement.html#updateTransform)updateTransform, [../symbols/JXG.CoordsElement.html#visit](../symbols/JXG.CoordsElement.html#visit)visit, [../symbols/JXG.CoordsElement.html#visitES6](../symbols/JXG.CoordsElement.html#visitES6)visitES6, [../symbols/JXG.CoordsElement.html#X](../symbols/JXG.CoordsElement.html#X)X, [../symbols/JXG.CoordsElement.html#XEval](../symbols/JXG.CoordsElement.html#XEval)XEval, [../symbols/JXG.CoordsElement.html#Y](../symbols/JXG.CoordsElement.html#Y)Y, [../symbols/JXG.CoordsElement.html#YEval](../symbols/JXG.CoordsElement.html#YEval)YEval, [../symbols/JXG.CoordsElement.html#Z](../symbols/JXG.CoordsElement.html#Z)Z, [../symbols/JXG.CoordsElement.html#ZEval](../symbols/JXG.CoordsElement.html#ZEval)ZEval

Events borrowed from class [../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement: [../symbols/JXG.GeometryElement.html#event:attribute](../symbols/JXG.GeometryElement.html#event:attribute)attribute, [../symbols/JXG.GeometryElement.html#event:attribute:key](../symbols/JXG.GeometryElement.html#event:attribute:key)attribute:key, [../symbols/JXG.GeometryElement.html#event:down](../symbols/JXG.GeometryElement.html#event:down)down, [../symbols/JXG.GeometryElement.html#event:drag](../symbols/JXG.GeometryElement.html#event:drag)drag, [../symbols/JXG.GeometryElement.html#event:keydrag](../symbols/JXG.GeometryElement.html#event:keydrag)keydrag, [../symbols/JXG.GeometryElement.html#event:mousedown](../symbols/JXG.GeometryElement.html#event:mousedown)mousedown, [../symbols/JXG.GeometryElement.html#event:mousedrag](../symbols/JXG.GeometryElement.html#event:mousedrag)mousedrag, [../symbols/JXG.GeometryElement.html#event:mousemove](../symbols/JXG.GeometryElement.html#event:mousemove)mousemove, [../symbols/JXG.GeometryElement.html#event:mouseout](../symbols/JXG.GeometryElement.html#event:mouseout)mouseout, [../symbols/JXG.GeometryElement.html#event:mouseover](../symbols/JXG.GeometryElement.html#event:mouseover)mouseover, [../symbols/JXG.GeometryElement.html#event:mouseup](../symbols/JXG.GeometryElement.html#event:mouseup)mouseup, [../symbols/JXG.GeometryElement.html#event:move](../symbols/JXG.GeometryElement.html#event:move)move, [../symbols/JXG.GeometryElement.html#event:out](../symbols/JXG.GeometryElement.html#event:out)out, [../symbols/JXG.GeometryElement.html#event:over](../symbols/JXG.GeometryElement.html#event:over)over, [../symbols/JXG.GeometryElement.html#event:pendown](../symbols/JXG.GeometryElement.html#event:pendown)pendown, [../symbols/JXG.GeometryElement.html#event:pendrag](../symbols/JXG.GeometryElement.html#event:pendrag)pendrag, [../symbols/JXG.GeometryElement.html#event:penup](../symbols/JXG.GeometryElement.html#event:penup)penup, [../symbols/JXG.GeometryElement.html#event:touchdown](../symbols/JXG.GeometryElement.html#event:touchdown)touchdown, [../symbols/JXG.GeometryElement.html#event:touchdrag](../symbols/JXG.GeometryElement.html#event:touchdrag)touchdrag, [../symbols/JXG.GeometryElement.html#event:touchup](../symbols/JXG.GeometryElement.html#event:touchup)touchup, [../symbols/JXG.GeometryElement.html#event:up](../symbols/JXG.GeometryElement.html#event:up)up

Element Detail

**Text**

This element has no direct constructor. To create an instance of this element you have to call [../symbols/JXG.Board.html#create](../symbols/JXG.Board.html#create)JXG.Board#create
with type "text".

Possible parent array combinations are:

{number|function} **z**   *Optional*
{number|function} **x**
{number|function} **y**
{String|function} **str**

Parent elements for text elements.

Parent elements can be two or three elements of type number, a string containing a GEONExT
constraint, or a function which takes no parameter and returns a number. Every parent element beside the last determines one coordinate.
If a coordinate is
given by a number, the number determines the initial position of a free text. If given by a string or a function that coordinate will be constrained
that means the user won't be able to change the texts's position directly by mouse because it will be calculated automatically depending on the string
or the function's return value. If two parent elements are given the coordinates will be interpreted as 2D affine Euclidean coordinates, if three such
parent elements are given they will be interpreted as homogeneous coordinates.

The text to display may be given as string or as function returning a string.

There is the attribute 'display' which takes the values 'html' or 'internal'. In case of 'html' an HTML division tag is created to display
the text. In this case it is also possible to use MathJax, KaTeX, or ASCIIMathML. If neither of these is used, basic Math rendering is
applied.

In case of 'internal', an SVG text element is used to display the text.

See:

[../symbols/JXG.Text.html](../symbols/JXG.Text.html)JXG.Text

Examples:

// Create a fixed text at position [0,1].
var t1 = board.create('text',[0,1,"Hello World"]);

```

```

// Create a variable text at a variable position.
var s = board.create('slider',[[0,4],[3,4],[-2,0,2]]);
var graph = board.create('text',
[function(x){ return s.Value();}, 1,
function(){return "The value of s is"+JXG.toFixed(s.Value(), 2);}
]
);

```

```

// Create a text bound to the point A
var p = board.create('point',[0, 1]),
t = board.create('text',[0, -1,"Hello World"], {anchor: p});

```

```

Attribute Detail

{Object}
**anchor**

Anchor element [../symbols/Point.html](../symbols/Point.html)Point, [../symbols/Text.html](../symbols/Text.html)Text or [../symbols/Image.html](../symbols/Image.html)Image of the text.
If it exists, the coordinates of the text are relative
to this anchor element. In this case, only numbers are possible coordinates,
functions are not supported.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

Default Value:

null

{String}
**anchorX**

The horizontal alignment of the text. Possible values include 'auto', 'left',
'middle', and 'right'.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

Default Value:

'left'

{String}
**anchorY**

The vertical alignment of the text. Possible values include 'auto, 'top', 'middle', and
'bottom'.
For MathJax or KaTeX, 'top' is recommended.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

Default Value:

'middle'

{Array}
**attractors**

List of attractor elements. If the distance of the text is less than
attractorDistance the text is made to glider of this element.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

Default Value:

empty

{String}
**cssClass**

Apply CSS classes to the text in non-highlighted view. It is possible to supply one or more
CSS classes separated by blanks.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/Text.html#highlightCssClass](../symbols/Text.html#highlightCssClass)Text#highlightCssClass

[../symbols/Image.html#cssClass](../symbols/Image.html#cssClass)Image#cssClass

[../symbols/JXG.GeometryElement.html#cssClass](../symbols/JXG.GeometryElement.html#cssClass)JXG.GeometryElement#cssClass

Default Value:

'JXGtext'

{String}
**cssDefaultStyle**

Default CSS properties of the HTML text element.

The CSS properties which are set here, are handed over to the style property
of the HTML text element. That means, they have higher property than any
CSS class.

If a property which is set here should be overruled by a CSS class
then this property should be removed here.

The reason, why this attribute should be kept to its default value at all,
is that screen dumps of SVG boards with board.renderer.dumpToCanvas()
will ignore the font-family if it is set in a CSS class.
It has to be set explicitly as style attribute.

In summary, the order of priorities (specificity) from high to low is

-  JXG.Options.text.cssStyle

-  JXG.Options.text.cssDefaultStyle

-  JXG.Options.text.cssClass

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

If all texts should get its font-family from the default CSS class
before initializing the board

JXG.Options.text.cssDefaultStyle = '';
JXG.Options.text.highlightCssDefaultStyle = '';

```

should be called.
```

See:

[../symbols/Text.html#highlightCssDefaultStyle](../symbols/Text.html#highlightCssDefaultStyle)Text#highlightCssDefaultStyle

[../symbols/Text.html#cssStyle](../symbols/Text.html#cssStyle)Text#cssStyle

[../symbols/Text.html#highlightCssStyle](../symbols/Text.html#highlightCssStyle)Text#highlightCssStyle

Default Value:

'font-family: Arial, Helvetica, Geneva, sans-serif;'

{String}
**cssStyle**

CSS properties of the HTML text element.

The CSS properties which are set here, are handed over to the style property
of the HTML text element. That means, they have higher property (specificity) han any
CSS class.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/Text.html#cssDefaultStyle](../symbols/Text.html#cssDefaultStyle)Text#cssDefaultStyle

[../symbols/Text.html#highlightCssDefaultStyle](../symbols/Text.html#highlightCssDefaultStyle)Text#highlightCssDefaultStyle

[../symbols/Text.html#highlightCssStyle](../symbols/Text.html#highlightCssStyle)Text#highlightCssStyle

Default Value:

''

{Number}
**digits**

Used to round texts given by a number.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

Default Value:

2

{String}
**display**

Determines the rendering method of the text. Possible values
include 'html' and 'internal.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

Default Value:

'html'

{String}
**dragArea**

Sensitive area for dragging the text.
Possible values are 'all', or something else.
If set to 'small', a sensitivity margin at the right and left border is taken.
This may be extended to left, right, ... in the future.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

Default Value:

'all'

{Number}
**fontSize**

The font size in pixels.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/Text.html#fontUnit](../symbols/Text.html#fontUnit)Text#fontUnit

Default Value:

12

{String}
**fontUnit**

CSS unit for the font size of a text element. Usually, this will be the default value 'px' but
for responsive application, also 'vw', 'vh', vmax', 'vmin' or 'rem' might be useful.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

var txt = board.create('text', [2, 2, "hello"], {fontSize: 8, fontUnit: 'vmin'});

```

```

See:

[../symbols/Text.html#fontSize](../symbols/Text.html#fontSize)Text#fontSize

Default Value:

'px'

{Boolean}
**formatNumber**

If the text content is solely a number and
this attribute is true (default) then the number is either formatted
according to the number of digits
given by the attribute 'digits' or converted into a fraction if 'toFraction'
is true.

Otherwise, display the raw number.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

Default Value:

false

{String}
**highlightCssClass**

Apply CSS classes to the text in highlighted view. It is possible to supply one or more
CSS classes separated by blanks.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/Text.html#cssClass](../symbols/Text.html#cssClass)Text#cssClass

[../symbols/Image.html#highlightCssClass](../symbols/Image.html#highlightCssClass)Image#highlightCssClass

[../symbols/JXG.GeometryElement.html#highlightCssClass](../symbols/JXG.GeometryElement.html#highlightCssClass)JXG.GeometryElement#highlightCssClass

Default Value:

'JXGtext'

{String}
**highlightCssDefaultStyle**

Default CSS properties of the HTML text element in case of highlighting.

The CSS properties which are set here, are handed over to the style property
of the HTML text element. That means, they have higher property than any
CSS class.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

If all texts should get its font-family from the default CSS class
before initializing the board

JXG.Options.text.cssDefaultStyle = '';
JXG.Options.text.highlightCssDefaultStyle = '';

```

should be called.
```

See:

[../symbols/Text.html#cssDefaultStyle](../symbols/Text.html#cssDefaultStyle)Text#cssDefaultStyle

[../symbols/Text.html#cssStyle](../symbols/Text.html#cssStyle)Text#cssStyle

[../symbols/Text.html#highlightCssStyle](../symbols/Text.html#highlightCssStyle)Text#highlightCssStyle

Default Value:

'font-family: Arial, Helvetica, Geneva, sans-serif;'

{String}
**highlightCssStyle**

CSS properties of the HTML text element in case of highlighting.

The CSS properties which are set here, are handed over to the style property
of the HTML text element. That means, they have higher property (specificity) than any
CSS class.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/Text.html#cssDefaultStyle](../symbols/Text.html#cssDefaultStyle)Text#cssDefaultStyle

[../symbols/Text.html#highlightCssDefaultStyle](../symbols/Text.html#highlightCssDefaultStyle)Text#highlightCssDefaultStyle

[../symbols/Text.html#cssStyle](../symbols/Text.html#cssStyle)Text#cssStyle

Default Value:

''

{object}
**intl**

Internationalization support for texts consisting of a number only.

Setting the local overwrites the board-wide locale set in the board attributes.
The JSXGraph attribute digits is overruled by the
Intl attributes "minimumFractionDigits" and "maximumFractionDigits".
See [https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/NumberFormat/NumberFormat](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/NumberFormat/NumberFormat)https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/NumberFormat/NumberFormat
for more information about possible options.

See below for an example where the text is composed from a string and a locale formatted number.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

var t = board.create('text', [1, 2, -Math.PI*100], {
digits: 2,
intl: {
enabled: true,
options: {
style: 'unit',
unit: 'celsius'
}
}
});

```

```

var t = board.create('text', [0.05, -0.2, ''], {
intl: {
enabled: true,
locale: 'it-IT',
options: {
style: 'unit',
unit: 'kilometer-per-hour',
unitDisplay: 'narrow',
maximumFractionDigits: 2
}
}
});

// Set dynamic text consisting of text and number.
t.setText(function() {
var txt = 'Speed: ',
number = t.X();

// Add formatted number to variable txt
// with fallback if locale is not supported.
if (t.useLocale()) {
txt += t.formatNumberLocale(number);
} else {
txt += JXG.toFixed(number, 2);
}
return txt;
});

```

```

See:

[../symbols/JXG.Board.html#intl](../symbols/JXG.Board.html#intl)JXG.Board#intl

Default Value:

{
enabled: 'inherit',
options: {
minimumFractionDigits: 0,
maximumFractionDigits: 2
}
}
```

{Boolean}
**isLabel**

If enabled, the text will be handled as label. Intended for internal use.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

Default Value:

false

{Object}
**katexMacros**

Object or function returning an object that contains macros for KaTeX.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

// to globally apply macros to all text elements use:
JXG.Options.text.katexMacros = {'\\jxg': 'JSXGraph is awesome'};

const board = JXG.JSXGraph.initBoard('jxgbox', {
boundingbox: [-2, 5, 8, -5], axis:true
});

// This macro only get applied to the p ('text') element
var p = board.create('text', [1, 0, '\\jsg \\sR '], { katexMacros: {'\\sR':'\\mathbb{R}'} });
```

Default Value:

{}

{Boolean}
**parse**

If set to true, the text is parsed and evaluated.
For labels parse==true results in converting names of the form k_a to subscripts.
If the text is given by string and parse==true, the string is parsed as
JessieCode expression.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

Default Value:

true

{Number}
**rotate**

Text rotation in degrees.
Works for non-zero values only in combination with display=='internal'.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

Default Value:

0

{Number}
**snapSizeX**

Defines together with [../symbols/Text.html#snapSizeY](../symbols/Text.html#snapSizeY)Text#snapSizeY the grid the text snaps on to.
The text will only snap on integer multiples to snapSizeX in x and snapSizeY in y direction.
If this value is equal to or less than 0, it will use the grid displayed by the major ticks
of the default ticks of the default x axes of the board.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/Point.html#snapToGrid](../symbols/Point.html#snapToGrid)Point#snapToGrid

[../symbols/Text.html#snapSizeY](../symbols/Text.html#snapSizeY)Text#snapSizeY

[../symbols/JXG.Board.html#defaultAxes](../symbols/JXG.Board.html#defaultAxes)JXG.Board#defaultAxes

Default Value:

1

{Number}
**snapSizeY**

Defines together with [../symbols/Text.html#snapSizeX](../symbols/Text.html#snapSizeX)Text#snapSizeX the grid the text snaps on to.
The text will only snap on integer multiples to snapSizeX in x and snapSizeY in y direction.
If this value is equal to or less than 0, it will use the grid displayed by the major ticks
of the default ticks of the default y axes of the board.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/Point.html#snapToGrid](../symbols/Point.html#snapToGrid)Point#snapToGrid

[../symbols/Text.html#snapSizeX](../symbols/Text.html#snapSizeX)Text#snapSizeX

[../symbols/JXG.Board.html#defaultAxes](../symbols/JXG.Board.html#defaultAxes)JXG.Board#defaultAxes

Default Value:

1

{Boolean}
**toFraction**

Display number as integer + nominator / denominator. Works together
with MathJax, KaTex or as plain text.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

board.create('text', [2, 2, 2 / 7], { anchorY: 'top', toFraction: true, useMathjax: true });
board.create('text', [2, -2, 2 / 19], { toFraction: true, useMathjax: false });

```

```

See:

JXG#toFraction

Default Value:

false

{Boolean}
**useASCIIMathML**

If true, the input will be given to ASCIIMathML before rendering.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

Default Value:

false

{Boolean}
**useCaja**

If set to true and caja's sanitizeHTML function can be found it
will be used to sanitize text output.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

Default Value:

false

{Boolean}
**useKatex**

If true, KaTeX will be used to render the input string.
For this feature, katex.min.js and katex.min.css have to be included.

The example below does not work, because there is a conflict with
the MathJax library which is used below.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

JXG.Options.text.useKatex = true;

const board = JXG.JSXGraph.initBoard('jxgbox', {
boundingbox: [-2, 5, 8, -5], axis:true
});

var a = board.create('slider',[[-0.7,1.5],[5,1.5],[0,0.5,1]], {
suffixlabel:'t_1=',
unitLabel: ' \\text{ ms}',
snapWidth:0.01});

func = board.create('functiongraph',[function(x){return (a.Value()*x*x)}], {strokeColor: "red"});
text1 = board.create('text', [5, 1, function(){
return 'a(t)= { 1 \\over ' + a.Value().toFixed(3) + '}';
}], {fontSize: 15, fixed:true, strokeColor:'red', anchorY: 'top'});

```

-

```

Default Value:

false

{Boolean}
**useMathJax**

If true, MathJax will be used to render the input string.
Supports MathJax 2 as well as Mathjax 3.
It is recommended to use this option together with the option
"parse: false". Otherwise, 4 backslashes (e.g. \\\\alpha) are needed
instead of two (e.g. \\alpha).

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

// Before loading MathJax, it has to be configured something like this:
window.MathJax = {
tex: {
inlineMath: [ ['$','$'], ["\\(","\\)"] ],
displayMath: [ ['$$','$$'], ["\\[","\\]"] ],
packages: ['base', 'ams']
},
options: {
ignoreHtmlClass: 'tex2jax_ignore',
processHtmlClass: 'tex2jax_process'
}
};

// Display style
board.create('text',[ 2,2,  function(){return '$$X=\\frac{2}{x}$$'}], {
fontSize: 15, color:'green', useMathJax: true});

// Inline style
board.create('text',[-2,2,  function(){return '$X_A=\\frac{2}{x}$'}], {
fontSize: 15, color:'green', useMathJax: true});

var A = board.create('point', [-2, 0]);
var B = board.create('point', [1, 0]);
var C = board.create('point', [0, 1]);

var graph = board.create('ellipse', [A, B, C], {
fixed: true,
withLabel: true,
strokeColor: 'black',
strokeWidth: 2,
fillColor: '#cccccc',
fillOpacity: 0.3,
highlightStrokeColor: 'red',
highlightStrokeWidth: 3,
name: '$1=\\frac{(x-h)^2}{a^2}+\\frac{(y-k)^2}{b^2}$',
label: {useMathJax: true}
});

var nvect1 = board.create('text', [-4, -3, '\\[\\overrightarrow{V}\\]'],
{
fontSize: 24, parse: false
});
var nvect1 = board.create('text', [-2, -4, function() {return '$\\overrightarrow{G}$';}],
{
fontSize: 24, useMathJax: true
});

```

```

// Load MathJax:
// <script src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-chtml.js"<</script>

// function and its derivative
var f1 = function(x) { return x * x * x; },
graph1 = board.create('functiongraph', [f1, -0.1, 1.1]),

A = board.create('glider', [0.5, f1(0.5), graph1], {
name: 'f(x)',
color: 'black',
face:'x',
fixed: true,
size: 3,
label: {offset: [-30, 10], fontSize: 15}
}),
B = board.create('glider', [0.7, f1(0.7), graph1], {
name: 'f(x+&Delta;x)',
size: 3,
label: {offset: [-60, 10], fontSize: 15}
}),

secant_line = board.create('line', [A,B],{dash: 1, color: 'green'}),
a_h_segment = board.create('segment', [A, [
function(){ return B.X() > A.X() ? B.X() : A.X()},
function(){ return B.X() > A.X() ? A.Y() : B.Y()}
]],{ name: '&Delta;x', dash: 1, color: 'black'});

b_v_segment = board.create('segment', [B, [
function(){ return B.X() > A.X() ? B.X() : A.X()},
function(){ return B.X() > A.X() ? A.Y() : B.Y()}
]],{ name: '&Delta;y', dash: 1, color: 'black'}),

ma = board.create('midpoint', [a_h_segment.point1, a_h_segment.point2
], {visible: false});

board.create('text', [0, 0, function() {return '\\[\\Delta_x='+(B.X()-A.X()).toFixed(4)+'\\]'}], {
anchor: ma, useMathJax: true, fixed: true, color: 'green', anchorY: 'top'
});

mb = board.create('midpoint', [b_v_segment.point1, b_v_segment.point2], {visible: false});
board.create('text', [0, 0, function() {return '\\[\\Delta_y='+(B.Y()-A.Y()).toFixed(4)+'\\]'}], {
anchor: mb, useMathJax: true, fixed: true, color: 'green'
});

dval = board.create('text',[0.1, 0.8,
function(){
return '\\[\\frac{\\Delta_y}{\\Delta_x}=\\frac{' + ((B.Y()-A.Y()).toFixed(4)) + '}{' + ((B.X()-A.X()).toFixed(4)) +
'}=' + (((B.Y()-A.Y()).toFixed(4))/((B.X()-A.X()).toFixed(4))).toFixed(4) + '\\]';
}],{fontSize: 15, useMathJax: true});

```

```

var board = JXG.JSXGraph.initBoard('jxgbox', {boundingbox: [-1, 10, 11, -2], axis: true});
board.options.text.useMathjax = true;

a = board.create('slider',[[-0.7,1.5],[5,1.5],[0,0.5,1]], {
suffixlabel:'\\(t_1=\\)',
unitLabel: ' \\(\\text{ ms}\\)',
snapWidth:0.01}),

func = board.create('functiongraph',[function(x){return (a.Value()*x*x)}], {strokeColor: "red"});
text1 = board.create('text', [5, 1, function(){
return '\\(a(t)= { 1 \\over ' + a.Value().toFixed(3) + '}\\)';
}], {fontSize: 15, fixed:true, strokeColor:'red', anchorY: 'top', parse: false});

```

```

See:

[../symbols/Text.html#parse](../symbols/Text.html#parse)Text#parse

Default Value:

false

{Boolean}
**visible**

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

Default Value:

true

Attributes borrowed from other Elements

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

Documentation generated by [https://www.npmjs.com/package/jsdoc-toolkit](https://www.npmjs.com/package/jsdoc-toolkit)JsDoc Toolkit 2.4.0 on Wed Nov 19 2025 13:52:21 GMT+0100 (Mitteleuropäische Normalzeit)