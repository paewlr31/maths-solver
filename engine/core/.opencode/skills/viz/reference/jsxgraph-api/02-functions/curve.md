#

Element Curve

**[../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement**
↳ **[../symbols/JXG.Curve.html](../symbols/JXG.Curve.html)JXG.Curve**
↳ **Curve**

Curves can be defined by mappings or by discrete data sets.
In general, a curve is a mapping from R to R^2, where t maps to (x(t),y(t)). The graph is drawn for t in the interval [a,b].

The following types of curves can be plotted:

-  parametric curves: t mapsto (x(t),y(t)), where x() and y() are univariate functions.

-  polar curves: curves commonly written with polar equations like spirals and cardioids.

-  data plots: plot line segments through a given list of coordinates.

*Defined in: * [../symbols/src/src_base_curve.js.html](../symbols/src/src_base_curve.js.html)curve.js.

Extends
[../symbols/JXG.Curve.html](../symbols/JXG.Curve.html)JXG.Curve.

Element Summary

Constructor Attributes
Constructor Name and Description

**[../symbols/Curve.html#constructor](../symbols/Curve.html#constructor)Curve**

JXG.Curve
x,y Parent elements for Data Plots.

Attributes Summary

Field Attributes
Field Name and Description

**[../symbols/Curve.html#curveType](../symbols/Curve.html#curveType)curveType**

The curveType is set in [../symbols/JXG.Curve.html#generateTerm](../symbols/JXG.Curve.html#generateTerm)JXG.Curve#generateTerm and used in [../symbols/JXG.Curve.html#updateCurve](../symbols/JXG.Curve.html#updateCurve)JXG.Curve#updateCurve.

**[../symbols/Curve.html#doAdvancedPlot](../symbols/Curve.html#doAdvancedPlot)doAdvancedPlot**

If true use a recursive bisection algorithm.

**[../symbols/Curve.html#doAdvancedPlotOld](../symbols/Curve.html#doAdvancedPlotOld)doAdvancedPlotOld**

If true use the algorithm by Gillam and Hohenwarter, which was default until version 0.98.

**[../symbols/Curve.html#firstArrow](../symbols/Curve.html#firstArrow)firstArrow**

Configure arrow head at the start position for curve.

**[../symbols/Curve.html#handDrawing](../symbols/Curve.html#handDrawing)handDrawing**

The data points of the curve are not connected with straight lines but with bezier curves.

**[../symbols/Curve.html#label](../symbols/Curve.html#label)label**

Attributes for curve label.

**[../symbols/Curve.html#lastArrow](../symbols/Curve.html#lastArrow)lastArrow**

Configure arrow head at the end position for curve.

**[../symbols/Curve.html#numberPointsHigh](../symbols/Curve.html#numberPointsHigh)numberPointsHigh**

Number of points used for plotting triggered by up events
(i.e.

**[../symbols/Curve.html#numberPointsLow](../symbols/Curve.html#numberPointsLow)numberPointsLow**

Number of points used for plotting triggered by move events
(i.e.

**[../symbols/Curve.html#plotVersion](../symbols/Curve.html#plotVersion)plotVersion**

Select the version of the plot algorithm.

**[../symbols/Curve.html#recursionDepthHigh](../symbols/Curve.html#recursionDepthHigh)recursionDepthHigh**

Configure arrow head at the start position for curve.

**[../symbols/Curve.html#recursionDepthLow](../symbols/Curve.html#recursionDepthLow)recursionDepthLow**

Number of points used for plotting triggered by move events in case
(i.e.

Methods borrowed from class [../symbols/JXG.Curve.html](../symbols/JXG.Curve.html)JXG.Curve: [../symbols/JXG.Curve.html#addTransform](../symbols/JXG.Curve.html#addTransform)addTransform, [../symbols/JXG.Curve.html#allocatePoints](../symbols/JXG.Curve.html#allocatePoints)allocatePoints, [../symbols/JXG.Curve.html#Ft](../symbols/JXG.Curve.html#Ft)Ft, [../symbols/JXG.Curve.html#generateTerm](../symbols/JXG.Curve.html#generateTerm)generateTerm, [../symbols/JXG.Curve.html#getLabelPosition](../symbols/JXG.Curve.html#getLabelPosition)getLabelPosition, [../symbols/JXG.Curve.html#getTransformationSource](../symbols/JXG.Curve.html#getTransformationSource)getTransformationSource, [../symbols/JXG.Curve.html#hasPoint](../symbols/JXG.Curve.html#hasPoint)hasPoint, [../symbols/JXG.Curve.html#interpolationFunctionFromArray](../symbols/JXG.Curve.html#interpolationFunctionFromArray)interpolationFunctionFromArray, [../symbols/JXG.Curve.html#maxX](../symbols/JXG.Curve.html#maxX)maxX, [../symbols/JXG.Curve.html#minX](../symbols/JXG.Curve.html#minX)minX, [../symbols/JXG.Curve.html#moveTo](../symbols/JXG.Curve.html#moveTo)moveTo, [../symbols/JXG.Curve.html#notifyParents](../symbols/JXG.Curve.html#notifyParents)notifyParents, [../symbols/JXG.Curve.html#update](../symbols/JXG.Curve.html#update)update, [../symbols/JXG.Curve.html#updateCurve](../symbols/JXG.Curve.html#updateCurve)updateCurve, [../symbols/JXG.Curve.html#updateDataArray](../symbols/JXG.Curve.html#updateDataArray)updateDataArray, [../symbols/JXG.Curve.html#updateRenderer](../symbols/JXG.Curve.html#updateRenderer)updateRenderer, [../symbols/JXG.Curve.html#updateTransform](../symbols/JXG.Curve.html#updateTransform)updateTransform, [../symbols/JXG.Curve.html#X](../symbols/JXG.Curve.html#X)X, [../symbols/JXG.Curve.html#Y](../symbols/JXG.Curve.html#Y)Y, [../symbols/JXG.Curve.html#Z](../symbols/JXG.Curve.html#Z)Z
Methods borrowed from class [../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement: [../symbols/JXG.GeometryElement.html#_set](../symbols/JXG.GeometryElement.html#_set)_set, [../symbols/JXG.GeometryElement.html#addChild](../symbols/JXG.GeometryElement.html#addChild)addChild, [../symbols/JXG.GeometryElement.html#addDescendants](../symbols/JXG.GeometryElement.html#addDescendants)addDescendants, [../symbols/JXG.GeometryElement.html#addParents](../symbols/JXG.GeometryElement.html#addParents)addParents, [../symbols/JXG.GeometryElement.html#addParentsFromJCFunctions](../symbols/JXG.GeometryElement.html#addParentsFromJCFunctions)addParentsFromJCFunctions, [../symbols/JXG.GeometryElement.html#addRotation](../symbols/JXG.GeometryElement.html#addRotation)addRotation, [../symbols/JXG.GeometryElement.html#addTicks](../symbols/JXG.GeometryElement.html#addTicks)addTicks, [../symbols/JXG.GeometryElement.html#animate](../symbols/JXG.GeometryElement.html#animate)animate, [../symbols/JXG.GeometryElement.html#bounds](../symbols/JXG.GeometryElement.html#bounds)bounds, [../symbols/JXG.GeometryElement.html#clearTrace](../symbols/JXG.GeometryElement.html#clearTrace)clearTrace, [../symbols/JXG.GeometryElement.html#cloneToBackground](../symbols/JXG.GeometryElement.html#cloneToBackground)cloneToBackground, [../symbols/JXG.GeometryElement.html#countChildren](../symbols/JXG.GeometryElement.html#countChildren)countChildren, [../symbols/JXG.GeometryElement.html#createGradient](../symbols/JXG.GeometryElement.html#createGradient)createGradient, [../symbols/JXG.GeometryElement.html#createLabel](../symbols/JXG.GeometryElement.html#createLabel)createLabel, [../symbols/JXG.GeometryElement.html#draggable](../symbols/JXG.GeometryElement.html#draggable)draggable, [../symbols/JXG.GeometryElement.html#eval](../symbols/JXG.GeometryElement.html#eval)eval, [../symbols/JXG.GeometryElement.html#evalVisProp](../symbols/JXG.GeometryElement.html#evalVisProp)evalVisProp, [../symbols/JXG.GeometryElement.html#formatNumberLocale](../symbols/JXG.GeometryElement.html#formatNumberLocale)formatNumberLocale, [../symbols/JXG.GeometryElement.html#fullUpdate](../symbols/JXG.GeometryElement.html#fullUpdate)fullUpdate, [../symbols/JXG.GeometryElement.html#generatePolynomial](../symbols/JXG.GeometryElement.html#generatePolynomial)generatePolynomial, [../symbols/JXG.GeometryElement.html#getAttribute](../symbols/JXG.GeometryElement.html#getAttribute)getAttribute, [../symbols/JXG.GeometryElement.html#getAttributes](../symbols/JXG.GeometryElement.html#getAttributes)getAttributes, [../symbols/JXG.GeometryElement.html#getLabelAnchor](../symbols/JXG.GeometryElement.html#getLabelAnchor)getLabelAnchor, [../symbols/JXG.GeometryElement.html#getName](../symbols/JXG.GeometryElement.html#getName)getName, [../symbols/JXG.GeometryElement.html#getParents](../symbols/JXG.GeometryElement.html#getParents)getParents, [../symbols/JXG.GeometryElement.html#getProperty](../symbols/JXG.GeometryElement.html#getProperty)getProperty, [../symbols/JXG.GeometryElement.html#getSnapSizes](../symbols/JXG.GeometryElement.html#getSnapSizes)getSnapSizes, [../symbols/JXG.GeometryElement.html#getTextAnchor](../symbols/JXG.GeometryElement.html#getTextAnchor)getTextAnchor, [../symbols/JXG.GeometryElement.html#getType](../symbols/JXG.GeometryElement.html#getType)getType, [../symbols/JXG.GeometryElement.html#handleSnapToGrid](../symbols/JXG.GeometryElement.html#handleSnapToGrid)handleSnapToGrid, [../symbols/JXG.GeometryElement.html#hide](../symbols/JXG.GeometryElement.html#hide)hide, [../symbols/JXG.GeometryElement.html#hideElement](../symbols/JXG.GeometryElement.html#hideElement)hideElement, [../symbols/JXG.GeometryElement.html#noHighlight](../symbols/JXG.GeometryElement.html#noHighlight)noHighlight, [../symbols/JXG.GeometryElement.html#normalize](../symbols/JXG.GeometryElement.html#normalize)normalize, [../symbols/JXG.GeometryElement.html#prepareUpdate](../symbols/JXG.GeometryElement.html#prepareUpdate)prepareUpdate, [../symbols/JXG.GeometryElement.html#remove](../symbols/JXG.GeometryElement.html#remove)remove, [../symbols/JXG.GeometryElement.html#removeAllTicks](../symbols/JXG.GeometryElement.html#removeAllTicks)removeAllTicks, [../symbols/JXG.GeometryElement.html#removeChild](../symbols/JXG.GeometryElement.html#removeChild)removeChild, [../symbols/JXG.GeometryElement.html#removeDescendants](../symbols/JXG.GeometryElement.html#removeDescendants)removeDescendants, [../symbols/JXG.GeometryElement.html#removeTicks](../symbols/JXG.GeometryElement.html#removeTicks)removeTicks, [../symbols/JXG.GeometryElement.html#resolveShortcuts](../symbols/JXG.GeometryElement.html#resolveShortcuts)resolveShortcuts, [../symbols/JXG.GeometryElement.html#setArrow](../symbols/JXG.GeometryElement.html#setArrow)setArrow, [../symbols/JXG.GeometryElement.html#setAttribute](../symbols/JXG.GeometryElement.html#setAttribute)setAttribute, [../symbols/JXG.GeometryElement.html#setDash](../symbols/JXG.GeometryElement.html#setDash)setDash, [../symbols/JXG.GeometryElement.html#setDisplayRendNode](../symbols/JXG.GeometryElement.html#setDisplayRendNode)setDisplayRendNode, [../symbols/JXG.GeometryElement.html#setLabel](../symbols/JXG.GeometryElement.html#setLabel)setLabel, [../symbols/JXG.GeometryElement.html#setLabelText](../symbols/JXG.GeometryElement.html#setLabelText)setLabelText, [../symbols/JXG.GeometryElement.html#setName](../symbols/JXG.GeometryElement.html#setName)setName, [../symbols/JXG.GeometryElement.html#setParents](../symbols/JXG.GeometryElement.html#setParents)setParents, [../symbols/JXG.GeometryElement.html#setPosition](../symbols/JXG.GeometryElement.html#setPosition)setPosition, [../symbols/JXG.GeometryElement.html#setPositionDirectly](../symbols/JXG.GeometryElement.html#setPositionDirectly)setPositionDirectly, [../symbols/JXG.GeometryElement.html#setProperty](../symbols/JXG.GeometryElement.html#setProperty)setProperty, [../symbols/JXG.GeometryElement.html#show](../symbols/JXG.GeometryElement.html#show)show, [../symbols/JXG.GeometryElement.html#showElement](../symbols/JXG.GeometryElement.html#showElement)showElement, [../symbols/JXG.GeometryElement.html#snapToPoints](../symbols/JXG.GeometryElement.html#snapToPoints)snapToPoints, [../symbols/JXG.GeometryElement.html#updateVisibility](../symbols/JXG.GeometryElement.html#updateVisibility)updateVisibility, [../symbols/JXG.GeometryElement.html#useLocale](../symbols/JXG.GeometryElement.html#useLocale)useLocale

Events borrowed from class [../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement: [../symbols/JXG.GeometryElement.html#event:attribute](../symbols/JXG.GeometryElement.html#event:attribute)attribute, [../symbols/JXG.GeometryElement.html#event:attribute:key](../symbols/JXG.GeometryElement.html#event:attribute:key)attribute:key, [../symbols/JXG.GeometryElement.html#event:down](../symbols/JXG.GeometryElement.html#event:down)down, [../symbols/JXG.GeometryElement.html#event:drag](../symbols/JXG.GeometryElement.html#event:drag)drag, [../symbols/JXG.GeometryElement.html#event:keydrag](../symbols/JXG.GeometryElement.html#event:keydrag)keydrag, [../symbols/JXG.GeometryElement.html#event:mousedown](../symbols/JXG.GeometryElement.html#event:mousedown)mousedown, [../symbols/JXG.GeometryElement.html#event:mousedrag](../symbols/JXG.GeometryElement.html#event:mousedrag)mousedrag, [../symbols/JXG.GeometryElement.html#event:mousemove](../symbols/JXG.GeometryElement.html#event:mousemove)mousemove, [../symbols/JXG.GeometryElement.html#event:mouseout](../symbols/JXG.GeometryElement.html#event:mouseout)mouseout, [../symbols/JXG.GeometryElement.html#event:mouseover](../symbols/JXG.GeometryElement.html#event:mouseover)mouseover, [../symbols/JXG.GeometryElement.html#event:mouseup](../symbols/JXG.GeometryElement.html#event:mouseup)mouseup, [../symbols/JXG.GeometryElement.html#event:move](../symbols/JXG.GeometryElement.html#event:move)move, [../symbols/JXG.GeometryElement.html#event:out](../symbols/JXG.GeometryElement.html#event:out)out, [../symbols/JXG.GeometryElement.html#event:over](../symbols/JXG.GeometryElement.html#event:over)over, [../symbols/JXG.GeometryElement.html#event:pendown](../symbols/JXG.GeometryElement.html#event:pendown)pendown, [../symbols/JXG.GeometryElement.html#event:pendrag](../symbols/JXG.GeometryElement.html#event:pendrag)pendrag, [../symbols/JXG.GeometryElement.html#event:penup](../symbols/JXG.GeometryElement.html#event:penup)penup, [../symbols/JXG.GeometryElement.html#event:touchdown](../symbols/JXG.GeometryElement.html#event:touchdown)touchdown, [../symbols/JXG.GeometryElement.html#event:touchdrag](../symbols/JXG.GeometryElement.html#event:touchdrag)touchdrag, [../symbols/JXG.GeometryElement.html#event:touchup](../symbols/JXG.GeometryElement.html#event:touchup)touchup, [../symbols/JXG.GeometryElement.html#event:up](../symbols/JXG.GeometryElement.html#event:up)up

Element Detail

**Curve**

JXG.Curve
x,y Parent elements for Data Plots.

x and y are arrays contining the x and y coordinates of the data points which are connected by
line segments. The individual entries of x and y may also be functions.
In case of x being an array the curve type is data plot, regardless of the second parameter and
if additionally the second parameter y is a function term the data plot evaluates.

r,offset_,a_,b_ Parent elements for Polar Curves.

The first parameter is a function term r(phi) describing the polar curve.

The second parameter is the offset of the curve. It has to be
an array containing numbers or functions describing the offset. Default value is the origin [0,0].

Further parameters are an optional number or function for the left interval border a,
and an optional number or function for the right interval border b.

Default values are a=-10 and b=10.

Additionally, a curve can be created by providing a curve and a transformation (or an array of transformations).
The result is a curve which is the transformation of the supplied curve.

This element has no direct constructor. To create an instance of this element you have to call [../symbols/JXG.Board.html#create](../symbols/JXG.Board.html#create)JXG.Board#create
with type "curve".

Possible parent array combinations are:

{function|number} **x**
{function|number} **y**
{function|number} **a**   *Optional*
{function|number} **b**   *Optional*

Parent elements for Parametric Curves.

x describes the x-coordinate of the curve. It may be a function term in one variable, e.g. x(t).
In case of x being of type number, x(t) is set to  a constant function.
this function at the values of the array.

y describes the y-coordinate of the curve. In case of a number, y(t) is set to the constant function
returning this number.

Further parameters are an optional number or function for the left interval border a,
and an optional number or function for the right interval border b.

Default values are a=-10 and b=10.

See:

[../symbols/JXG.Curve.html](../symbols/JXG.Curve.html)JXG.Curve

Examples:

// Parametric curve
// Create a curve of the form (t-sin(t), 1-cos(t), i.e.
// the cycloid curve.
var graph = board.create('curve',
[function(t){ return t-Math.sin(t);},
function(t){ return 1-Math.cos(t);},
0, 2*Math.PI]
);

```

```

// Data plots
// Connect a set of points given by coordinates with dashed line segments.
// The x- and y-coordinates of the points are given in two separate
// arrays.
var x = [0,1,2,3,4,5,6,7,8,9];
var y = [9.2,1.3,7.2,-1.2,4.0,5.3,0.2,6.5,1.1,0.0];
var graph = board.create('curve', [x,y], {dash:2});

```

```

// Polar plot
// Create a curve with the equation r(phi)= a*(1+phi), i.e.
// a cardioid.
var a = board.create('slider',[[0,2],[2,2],[0,1,2]]);
var graph = board.create('curve',
[function(phi){ return a.Value()*(1-Math.cos(phi));},
[1,0],
0, 2*Math.PI],
{curveType: 'polar'}
);

```

```

// Draggable Bezier curve
var col, p, c;
col = 'blue';
p = [];
p.push(board.create('point',[-2, -1 ], {size: 5, strokeColor:col, fillColor:col}));
p.push(board.create('point',[1, 2.5 ], {size: 5, strokeColor:col, fillColor:col}));
p.push(board.create('point',[-1, -2.5 ], {size: 5, strokeColor:col, fillColor:col}));
p.push(board.create('point',[2, -2], {size: 5, strokeColor:col, fillColor:col}));

c = board.create('curve', JXG.Math.Numerics.bezier(p),
{strokeColor:'red', name:"curve", strokeWidth:5, fixed: false}); // Draggable curve
c.addParents(p);

```

```

// The curve cu2 is the reflection of cu1 against line li
var li = board.create('line', [1,1,1], {strokeColor: '#aaaaaa'});
var reflect = board.create('transform', [li], {type: 'reflect'});
var cu1 = board.create('curve', [[-1, -1, -0.5, -1, -1, -0.5], [-3, -2, -2, -2, -2.5, -2.5]]);
var cu2 = board.create('curve', [cu1, reflect], {strokeColor: 'red'});

```

```

Attribute Detail

{String}
**curveType**

The curveType is set in [../symbols/JXG.Curve.html#generateTerm](../symbols/JXG.Curve.html#generateTerm)JXG.Curve#generateTerm and used in [../symbols/JXG.Curve.html#updateCurve](../symbols/JXG.Curve.html#updateCurve)JXG.Curve#updateCurve.
Possible values are

- 'none'

- 'plot': Data plot

- 'parameter': we can not distinguish function graphs and parameter curves

- 'functiongraph': function graph

- 'polar'

- 'implicit' (not yet)

Only parameter and plot are set directly. Polar is set with [../symbols/JXG.GeometryElement.html#setAttribute](../symbols/JXG.GeometryElement.html#setAttribute)JXG.GeometryElement#setAttribute only.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

Default Value:

null

{Boolean}
**doAdvancedPlot**

If true use a recursive bisection algorithm.
It is slower, but usually the result is better. It tries to detect jumps
and singularities.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

Default Value:

true

{Boolean}
**doAdvancedPlotOld**

If true use the algorithm by Gillam and Hohenwarter, which was default until version 0.98.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/Curve.html#doAdvancedPlot](../symbols/Curve.html#doAdvancedPlot)Curve#doAdvancedPlot

Default Value:

false

{Boolean | Object}
**firstArrow**

Configure arrow head at the start position for curve.
Recommended arrow head type is 7.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/Line.html#firstArrow](../symbols/Line.html#firstArrow)Line#firstArrow for options

Default Value:

false

{Boolean}
**handDrawing**

The data points of the curve are not connected with straight lines but with bezier curves.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

Default Value:

false

{[../symbols/Label.html](../symbols/Label.html)Label}
**label**

Attributes for curve label.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

{Boolean | Object}
**lastArrow**

Configure arrow head at the end position for curve.
Recommended arrow head type is 7.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/Line.html#lastArrow](../symbols/Line.html#lastArrow)Line#lastArrow for options

Default Value:

false

{Number}
**numberPointsHigh**

Number of points used for plotting triggered by up events
(i.e. high quality plotting) in case
[../symbols/Curve.html#doAdvancedPlot](../symbols/Curve.html#doAdvancedPlot)Curve#doAdvancedPlot is false.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/Curve.html#doAdvancedPlot](../symbols/Curve.html#doAdvancedPlot)Curve#doAdvancedPlot

Default Value:

1600

{Number}
**numberPointsLow**

Number of points used for plotting triggered by move events
(i.e. lower quality plotting but fast) in case
[../symbols/Curve.html#doAdvancedPlot](../symbols/Curve.html#doAdvancedPlot)Curve#doAdvancedPlot is false.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/Curve.html#doAdvancedPlot](../symbols/Curve.html#doAdvancedPlot)Curve#doAdvancedPlot

Default Value:

400

{Number}
**plotVersion**

Select the version of the plot algorithm.

-  Version 1 is very outdated

-  Version 2 is the default version in JSXGraph v0.99.*, v1.0, and v1.1, v1.2.0

-  Version 3 is an internal version that was never published in  a stable version.

-  Version 4 is available since JSXGraph v1.2.0

Version 4 plots correctly logarithms if the function term is supplied as string (i.e. as JessieCode)

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

var c = board.create('functiongraph', ["log(x)"]);
```

Default Value:

2

{Number}
**recursionDepthHigh**

Configure arrow head at the start position for curve.
Recommended arrow head type is 7.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/Curve.html#doAdvancedPlot](../symbols/Curve.html#doAdvancedPlot)Curve#doAdvancedPlot

Default Value:

17

{Number}
**recursionDepthLow**

Number of points used for plotting triggered by move events in case
(i.e. lower quality plotting but fast)
[../symbols/Curve.html#doAdvancedPlot](../symbols/Curve.html#doAdvancedPlot)Curve#doAdvancedPlot is true.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/Curve.html#doAdvancedPlot](../symbols/Curve.html#doAdvancedPlot)Curve#doAdvancedPlot

Default Value:

13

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