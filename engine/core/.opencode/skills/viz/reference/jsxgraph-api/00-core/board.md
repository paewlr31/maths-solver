#

Class JXG.Board

****
↳ **JXG.Board**

JXG.Board controls all properties and methods used to manage a geonext board like managing geometric
elements, managing mouse and touch events, etc. You probably don't want to use this constructor directly.
Please use [../symbols/JXG.JSXGraph.html#.initBoard](../symbols/JXG.JSXGraph.html#.initBoard)JXG.JSXGraph.initBoard to initialize a board.

*Defined in: * [../symbols/src/src_base_board.js.html](../symbols/src/src_base_board.js.html)board.js.

Class Summary

Constructor Attributes
Constructor Name and Description

**[../symbols/JXG.Board.html#constructor](../symbols/JXG.Board.html#constructor)JXG.Board**(container, renderer, id, origin, zoomX, zoomY, unitX, unitY, canvasWidth, canvasHeight, attributes)

Constructs a new Board object.

Attributes Summary

Field Attributes
Field Name and Description

**[../symbols/JXG.Board.html#animationDelay](../symbols/JXG.Board.html#animationDelay)animationDelay**

Time (in msec) between two animation steps.

**[../symbols/JXG.Board.html#axis](../symbols/JXG.Board.html#axis)axis**

Show default axis.

**[../symbols/JXG.Board.html#boundingBox](../symbols/JXG.Board.html#boundingBox)boundingBox**

Bounding box of the visible area in user coordinates.

**[../symbols/JXG.Board.html#browserPan](../symbols/JXG.Board.html#browserPan)browserPan**

Enable browser scrolling on touch interfaces if the user double taps into an empty region
of the board.

**[../symbols/JXG.Board.html#clickDelay](../symbols/JXG.Board.html#clickDelay)clickDelay**

Maximum time delay (in msec) between two clicks to be considered
as double click.

**[../symbols/JXG.Board.html#dblClickSuppressClick](../symbols/JXG.Board.html#dblClickSuppressClick)dblClickSuppressClick**

If false (default), JSXGraph follows the JavaScript standard and fires before a dblclick event two
click events.

**[../symbols/JXG.Board.html#defaultAxes](../symbols/JXG.Board.html#defaultAxes)defaultAxes**

Attributes for the default axes in case of the attribute
axis:true in JXG.JSXGraph#initBoard.

**[../symbols/JXG.Board.html#document](../symbols/JXG.Board.html#document)document**

Supply the document object.

**[../symbols/JXG.Board.html#drag](../symbols/JXG.Board.html#drag)drag**

Control the possibilities for dragging objects.

**[../symbols/JXG.Board.html#fullscreen](../symbols/JXG.Board.html#fullscreen)fullscreen**

Attribute(s) to control the fullscreen icon.

**[../symbols/JXG.Board.html#ignoreLabels](../symbols/JXG.Board.html#ignoreLabels)ignoreLabels**

If set true and
hasPoint() is true for both an element and it's label,
the element (and not the label) is taken as drag element.

**[../symbols/JXG.Board.html#intl](../symbols/JXG.Board.html#intl)intl**

Support for internationalization of number formatting.

**[../symbols/JXG.Board.html#keepAspectRatio](../symbols/JXG.Board.html#keepAspectRatio)keepAspectRatio**

If set to true, the ratio between horizontal and vertical unit sizes
stays constant - independent of size changes of the hosting HTML div element.

**[../symbols/JXG.Board.html#keyboard](../symbols/JXG.Board.html#keyboard)keyboard**

Control using the keyboard to change the construction.

**[../symbols/JXG.Board.html#logging](../symbols/JXG.Board.html#logging)logging**

If enabled, user activities are logged in array "board.userLog".

**[../symbols/JXG.Board.html#maxBoundingBox](../symbols/JXG.Board.html#maxBoundingBox)maxBoundingBox**

Maximal bounding box of the visible area in user coordinates.

**[../symbols/JXG.Board.html#maxFrameRate](../symbols/JXG.Board.html#maxFrameRate)maxFrameRate**

Maximum frame rate of the board, i.e.

**[../symbols/JXG.Board.html#maxNameLength](../symbols/JXG.Board.html#maxNameLength)maxNameLength**

Maximum number of digits in automatic label generation.

**[../symbols/JXG.Board.html#minimizeReflow](../symbols/JXG.Board.html#minimizeReflow)minimizeReflow**

Change redraw strategy in SVG rendering engine.

**[../symbols/JXG.Board.html#moveTarget](../symbols/JXG.Board.html#moveTarget)moveTarget**

Element which listens to move events of the pointing device.

**[../symbols/JXG.Board.html#offsetX](../symbols/JXG.Board.html#offsetX)offsetX**

A number that will be added to the absolute position of the board used in mouse coordinate
calculations in [../symbols/JXG.Board.html#getCoordsTopLeftCorner](../symbols/JXG.Board.html#getCoordsTopLeftCorner)JXG.Board#getCoordsTopLeftCorner.

**[../symbols/JXG.Board.html#offsetY](../symbols/JXG.Board.html#offsetY)offsetY**

A number that will be added to the absolute position of the board used in mouse coordinate
calculations in [../symbols/JXG.Board.html#getCoordsTopLeftCorner](../symbols/JXG.Board.html#getCoordsTopLeftCorner)JXG.Board#getCoordsTopLeftCorner.

**[../symbols/JXG.Board.html#pan](../symbols/JXG.Board.html#pan)pan**

Control the possibilities for panning interaction (i.e.

<static>

JXG.Board.**[../symbols/JXG.Board.html#.registerEvents](../symbols/JXG.Board.html#.registerEvents)registerEvents**

Allow user interaction by registering pointer events (including mouse and
touch events), fullscreen, keyboard, resize, and zoom events.

**[../symbols/JXG.Board.html#renderer](../symbols/JXG.Board.html#renderer)renderer**

Default rendering engine.

**[../symbols/JXG.Board.html#resize](../symbols/JXG.Board.html#resize)resize**

Control if JSXGraph reacts to resizing of the JSXGraph container element
by the user / browser.

**[../symbols/JXG.Board.html#screenshot](../symbols/JXG.Board.html#screenshot)screenshot**

Attributes to control the screenshot function.

**[../symbols/JXG.Board.html#selection](../symbols/JXG.Board.html#selection)selection**

Control the possibilities for a selection rectangle.

**[../symbols/JXG.Board.html#showClearTraces](../symbols/JXG.Board.html#showClearTraces)showClearTraces**

Show a button which allows to clear all traces of a board.

**[../symbols/JXG.Board.html#showCopyright](../symbols/JXG.Board.html#showCopyright)showCopyright**

Show copyright string and logo in the top left corner of the board.

**[../symbols/JXG.Board.html#showFullscreen](../symbols/JXG.Board.html#showFullscreen)showFullscreen**

Show a button in the navigation bar to start fullscreen mode.

**[../symbols/JXG.Board.html#showInfobox](../symbols/JXG.Board.html#showInfobox)showInfobox**

If true, the infobox is shown on mouse/pen over for all points
which have set their attribute showInfobox to 'inherit'.

**[../symbols/JXG.Board.html#showLogo](../symbols/JXG.Board.html#showLogo)showLogo**

Show JSXGraph logo in the top left corner of the board anyhow
even if [../symbols/JXG.Board.html#showCopyright](../symbols/JXG.Board.html#showCopyright)JXG.Board#showCopyright is false.

**[../symbols/JXG.Board.html#showNavigation](../symbols/JXG.Board.html#showNavigation)showNavigation**

Display of navigation arrows and zoom buttons in the navigation bar.

**[../symbols/JXG.Board.html#showReload](../symbols/JXG.Board.html#showReload)showReload**

Show a button in the navigation bar to force reload of a construction.

**[../symbols/JXG.Board.html#showScreenshot](../symbols/JXG.Board.html#showScreenshot)showScreenshot**

Show a button in the navigation bar to enable screenshots.

**[../symbols/JXG.Board.html#showZoom](../symbols/JXG.Board.html#showZoom)showZoom**

Display of zoom buttons in the navigation bar.

**[../symbols/JXG.Board.html#takeFirst](../symbols/JXG.Board.html#takeFirst)takeFirst**

If true the first element of the set JXG.board.objects having hasPoint==true is taken as drag element.

**[../symbols/JXG.Board.html#takeSizeFromFile](../symbols/JXG.Board.html#takeSizeFromFile)takeSizeFromFile**

If true, when read from a file or string - the size of the div can be changed by the construction text.

**[../symbols/JXG.Board.html#theme](../symbols/JXG.Board.html#theme)theme**

Set a visual theme for a board.

**[../symbols/JXG.Board.html#title](../symbols/JXG.Board.html#title)title**

Title string for the board.

**[../symbols/JXG.Board.html#zoom](../symbols/JXG.Board.html#zoom)zoom**

Control the possibilities for zoom interaction.

**[../symbols/JXG.Board.html#zoomX](../symbols/JXG.Board.html#zoomX)zoomX**

Zoom factor in horizontal direction.

**[../symbols/JXG.Board.html#zoomY](../symbols/JXG.Board.html#zoomY)zoomY**

Zoom factor in vertical direction.

Field Summary

Field Attributes
Field Name and Description

<private>

**[../symbols/JXG.Board.html#_board_touches](../symbols/JXG.Board.html#_board_touches)_board_touches**

Keeps a list of pointer devices which are currently touching the screen.

<private>

**[../symbols/JXG.Board.html#_change3DView](../symbols/JXG.Board.html#_change3DView)_change3DView**

A flag which tells us if the update is triggered by a change of the
3D view.

<private>

**[../symbols/JXG.Board.html#_drag_offset](../symbols/JXG.Board.html#_drag_offset)_drag_offset**

Offset for large coords elements like images

<private>

**[../symbols/JXG.Board.html#_inputDevice](../symbols/JXG.Board.html#_inputDevice)_inputDevice**

Stores the input device used in the last down or move event.

<private>

**[../symbols/JXG.Board.html#_isResizing](../symbols/JXG.Board.html#_isResizing)_isResizing**

A flag which tells us if a resize is in process

<private>

**[../symbols/JXG.Board.html#_isScrolling](../symbols/JXG.Board.html#_isScrolling)_isScrolling**

A flag which tells us if the user is scrolling the viewport

**[../symbols/JXG.Board.html#addEvent](../symbols/JXG.Board.html#addEvent)addEvent**

Alias of JXG.Board.on.

**[../symbols/JXG.Board.html#animationObjects](../symbols/JXG.Board.html#animationObjects)animationObjects**

Stores all the objects that are currently running an animation.

**[../symbols/JXG.Board.html#attr](../symbols/JXG.Board.html#attr)attr**

Board attributes

<constant>

**[../symbols/JXG.Board.html#BOARD_MODE_DRAG](../symbols/JXG.Board.html#BOARD_MODE_DRAG)BOARD_MODE_DRAG**

Board is in drag mode, objects aren't highlighted on mouse over and the object referenced in
[../symbols/JXG.Board.html#mouse](../symbols/JXG.Board.html#mouse)JXG.Board#mouse is updated on mouse movement.

<constant>

**[../symbols/JXG.Board.html#BOARD_MODE_MOVE_ORIGIN](../symbols/JXG.Board.html#BOARD_MODE_MOVE_ORIGIN)BOARD_MODE_MOVE_ORIGIN**

In this mode a mouse move changes the origin's screen coordinates.

<constant>

**[../symbols/JXG.Board.html#BOARD_MODE_NONE](../symbols/JXG.Board.html#BOARD_MODE_NONE)BOARD_MODE_NONE**

Board is in no special mode, objects are highlighted on mouse over and objects may be
clicked to start drag&drop.

<constant>

**[../symbols/JXG.Board.html#BOARD_MODE_ZOOM](../symbols/JXG.Board.html#BOARD_MODE_ZOOM)BOARD_MODE_ZOOM**

Update is made with high quality, e.g.

<constant>

**[../symbols/JXG.Board.html#BOARD_QUALITY_HIGH](../symbols/JXG.Board.html#BOARD_QUALITY_HIGH)BOARD_QUALITY_HIGH**

Update is made with high quality, e.g.

<constant>

**[../symbols/JXG.Board.html#BOARD_QUALITY_LOW](../symbols/JXG.Board.html#BOARD_QUALITY_LOW)BOARD_QUALITY_LOW**

Update is made with low quality, e.g.

<private>

**[../symbols/JXG.Board.html#canvasHeight](../symbols/JXG.Board.html#canvasHeight)canvasHeight**

Canvas Height

<private>

**[../symbols/JXG.Board.html#canvasWidth](../symbols/JXG.Board.html#canvasWidth)canvasWidth**

Canvas width.

**[../symbols/JXG.Board.html#container](../symbols/JXG.Board.html#container)container**

The html-id of the html element containing the board.

**[../symbols/JXG.Board.html#containerObj](../symbols/JXG.Board.html#containerObj)containerObj**

Pointer to the html element containing the board.

**[../symbols/JXG.Board.html#cPos](../symbols/JXG.Board.html#cPos)cPos**

Cached result of getCoordsTopLeftCorner for touch/mouseMove-Events to save some DOM operations.

**[../symbols/JXG.Board.html#currentCBDef](../symbols/JXG.Board.html#currentCBDef)currentCBDef**

The current color blindness deficiency is stored in this property.

**[../symbols/JXG.Board.html#dependentBoards](../symbols/JXG.Board.html#dependentBoards)dependentBoards**

An array containing all other boards that are updated after this board has been updated.

**[../symbols/JXG.Board.html#dimension](../symbols/JXG.Board.html#dimension)dimension**

Dimension of the board.

**[../symbols/JXG.Board.html#downObjects](../symbols/JXG.Board.html#downObjects)downObjects**

Collects all elements that triggered a mouse down event.

**[../symbols/JXG.Board.html#drag_dx](../symbols/JXG.Board.html#drag_dx)drag_dx**

The distance from the mouse to the dragged object in x direction when the user clicked the mouse button.

**[../symbols/JXG.Board.html#drag_dy](../symbols/JXG.Board.html#drag_dy)drag_dy**

The distance from the mouse to the dragged object in y direction when the user clicked the mouse button.

**[../symbols/JXG.Board.html#drag_position](../symbols/JXG.Board.html#drag_position)drag_position**

The last position where a drag event has been fired.

**[../symbols/JXG.Board.html#elementsByName](../symbols/JXG.Board.html#elementsByName)elementsByName**

An associative array / dictionary to store the objects of the board by name.

**[../symbols/JXG.Board.html#focusObjects](../symbols/JXG.Board.html#focusObjects)focusObjects**

Collects all elements that have keyboard focus.

**[../symbols/JXG.Board.html#geonextCompatibilityMode](../symbols/JXG.Board.html#geonextCompatibilityMode)geonextCompatibilityMode**

If GEONExT constructions are displayed, then this property should be set to true.

<private>

**[../symbols/JXG.Board.html#grids](../symbols/JXG.Board.html#grids)grids**

Grids keeps track of all grids attached to this board.

**[../symbols/JXG.Board.html#groups](../symbols/JXG.Board.html#groups)groups**

An associative array containing all groups belonging to the board.

**[../symbols/JXG.Board.html#hasMouseHandlers](../symbols/JXG.Board.html#hasMouseHandlers)hasMouseHandlers**

A flag which tells if the board registers mouse events.

**[../symbols/JXG.Board.html#hasMouseUp](../symbols/JXG.Board.html#hasMouseUp)hasMouseUp**

A flag which tells if the board the JXG.Board#mouseUpListener is currently registered.

**[../symbols/JXG.Board.html#hasPointerHandlers](../symbols/JXG.Board.html#hasPointerHandlers)hasPointerHandlers**

A flag which stores if the board registered pointer events.

**[../symbols/JXG.Board.html#hasPointerUp](../symbols/JXG.Board.html#hasPointerUp)hasPointerUp**

A flag which tells us if the board has a pointerUp event registered at the moment.

**[../symbols/JXG.Board.html#hasTouchEnd](../symbols/JXG.Board.html#hasTouchEnd)hasTouchEnd**

A flag which tells if the board the JXG.Board#touchEndListener is currently registered.

**[../symbols/JXG.Board.html#hasTouchHandlers](../symbols/JXG.Board.html#hasTouchHandlers)hasTouchHandlers**

A flag which tells if the board registers touch events.

**[../symbols/JXG.Board.html#hasWheelHandlers](../symbols/JXG.Board.html#hasWheelHandlers)hasWheelHandlers**

A flag which stores if the board registered zoom events, i.e.

**[../symbols/JXG.Board.html#highlightedObjects](../symbols/JXG.Board.html#highlightedObjects)highlightedObjects**

An associative array containing all highlighted elements belonging to the board.

**[../symbols/JXG.Board.html#id](../symbols/JXG.Board.html#id)id**

ID of the board

**[../symbols/JXG.Board.html#inUpdate](../symbols/JXG.Board.html#inUpdate)inUpdate**

During the update process this is set to false to prevent an endless loop.

**[../symbols/JXG.Board.html#isSelecting](../symbols/JXG.Board.html#isSelecting)isSelecting**

A flag which tells us if the user is selecting

**[../symbols/JXG.Board.html#isSuspendedRedraw](../symbols/JXG.Board.html#isSuspendedRedraw)isSuspendedRedraw**

If true updates are skipped.

<private>

**[../symbols/JXG.Board.html#keepaspectratio](../symbols/JXG.Board.html#keepaspectratio)keepaspectratio**

Keep aspect ratio if bounding box is set and the width/height ratio differs from the
width/height ratio of the canvas.

**[../symbols/JXG.Board.html#mode](../symbols/JXG.Board.html#mode)mode**

The board mode the board is currently in.

**[../symbols/JXG.Board.html#mouse](../symbols/JXG.Board.html#mouse)mouse**

References to the object that is dragged with the mouse on the board.

**[../symbols/JXG.Board.html#needsFullUpdate](../symbols/JXG.Board.html#needsFullUpdate)needsFullUpdate**

Full updates are needed after zoom and axis translates.

**[../symbols/JXG.Board.html#numObjects](../symbols/JXG.Board.html#numObjects)numObjects**

Number of objects ever created on this board.

**[../symbols/JXG.Board.html#objects](../symbols/JXG.Board.html#objects)objects**

An associative array containing all geometric objects belonging to the board.

**[../symbols/JXG.Board.html#objectsList](../symbols/JXG.Board.html#objectsList)objectsList**

An array containing all geometric objects on the board in the order of construction.

**[../symbols/JXG.Board.html#options](../symbols/JXG.Board.html#options)options**

Copy of the default options

<private>

**[../symbols/JXG.Board.html#origin](../symbols/JXG.Board.html#origin)origin**

Coordinates of the boards origin.

**[../symbols/JXG.Board.html#positionAccessLast](../symbols/JXG.Board.html#positionAccessLast)positionAccessLast**

Contains the last time (epoch, msec) since the last getCoordsTopLeftCorner call which was not thrown away.

**[../symbols/JXG.Board.html#reducedUpdate](../symbols/JXG.Board.html#reducedUpdate)reducedUpdate**

If reducedUpdate is set to true then only the dragged element and few (e.g.

**[../symbols/JXG.Board.html#removeEvent](../symbols/JXG.Board.html#removeEvent)removeEvent**

Alias of JXG.Board.off.

**[../symbols/JXG.Board.html#resizeHandlers](../symbols/JXG.Board.html#resizeHandlers)resizeHandlers**

Array containing the events related to resizing that have event listeners.

**[../symbols/JXG.Board.html#selectingBox](../symbols/JXG.Board.html#selectingBox)selectingBox**

A bounding box for the selection

**[../symbols/JXG.Board.html#selectingMode](../symbols/JXG.Board.html#selectingMode)selectingMode**

A flag which tells us if the board is in the selecting mode

**[../symbols/JXG.Board.html#touches](../symbols/JXG.Board.html#touches)touches**

Keeps track on touched elements, like [../symbols/JXG.Board.html#mouse](../symbols/JXG.Board.html#mouse)JXG.Board#mouse does for mouse events.

**[../symbols/JXG.Board.html#touchMoveLast](../symbols/JXG.Board.html#touchMoveLast)touchMoveLast**

Contains the last time (epoch, msec) since the last touchMove event which was not thrown away or since
touchStart because Android's Webkit browser fires too much of them.

**[../symbols/JXG.Board.html#touchMoveLastId](../symbols/JXG.Board.html#touchMoveLastId)touchMoveLastId**

Contains the pointerId of the last touchMove event which was not thrown away or since
touchStart because Android's Webkit browser fires too much of them.

<private>

**[../symbols/JXG.Board.html#unitX](../symbols/JXG.Board.html#unitX)unitX**

The number of pixels which represent one unit in user-coordinates in x direction.

<private>

**[../symbols/JXG.Board.html#unitY](../symbols/JXG.Board.html#unitY)unitY**

The number of pixels which represent one unit in user-coordinates in y direction.

**[../symbols/JXG.Board.html#updateQuality](../symbols/JXG.Board.html#updateQuality)updateQuality**

The update quality of the board.

**[../symbols/JXG.Board.html#userLog](../symbols/JXG.Board.html#userLog)userLog**

Array to log user activity.

**[../symbols/JXG.Board.html#xmlString](../symbols/JXG.Board.html#xmlString)xmlString**

A string containing the XML text of the construction.

Method Summary

Method Attributes
Method Name and Description

<private>

**[../symbols/JXG.Board.html#_createSelectionPolygon](../symbols/JXG.Board.html#_createSelectionPolygon)_createSelectionPolygon**(attr)

Create the internal selection polygon, which will be available as board.selectionPolygon.

<private>

**[../symbols/JXG.Board.html#_getPointerInputDevice](../symbols/JXG.Board.html#_getPointerInputDevice)_getPointerInputDevice**(evt)

Determine which input device is used for this action.

<private>

**[../symbols/JXG.Board.html#_handleClicks](../symbols/JXG.Board.html#_handleClicks)_handleClicks**(evt, evtArray)

Internal handling of click events for pointers and mouse.

<private>

**[../symbols/JXG.Board.html#_handleDblClicks](../symbols/JXG.Board.html#_handleDblClicks)_handleDblClicks**(evt, evtArray)

Internal handling of dblclick events for pointers and mouse.

<private>

**[../symbols/JXG.Board.html#_isPointerRegistered](../symbols/JXG.Board.html#_isPointerRegistered)_isPointerRegistered**(evt)

Check if pointer event is already registered in [../symbols/JXG.Board.html#_board_touches](../symbols/JXG.Board.html#_board_touches)JXG.Board#_board_touches.

<private>

**[../symbols/JXG.Board.html#_isRequiredKeyPressed](../symbols/JXG.Board.html#_isRequiredKeyPressed)_isRequiredKeyPressed**(evt, action)

Test if the required key combination is pressed for wheel zoom, move origin and
selection

<private>

**[../symbols/JXG.Board.html#_moveSelecting](../symbols/JXG.Board.html#_moveSelecting)_moveSelecting**(pos)

Update the selection rectangle during a move event.

<private>

**[../symbols/JXG.Board.html#_pointerClearTouches](../symbols/JXG.Board.html#_pointerClearTouches)_pointerClearTouches**(pId)

Remove all registered fingers from [../symbols/JXG.Board.html#_board_touches](../symbols/JXG.Board.html#_board_touches)JXG.Board#_board_touches.

<private>

**[../symbols/JXG.Board.html#_pointerRemoveTouches](../symbols/JXG.Board.html#_pointerRemoveTouches)_pointerRemoveTouches**(evt)

Deregisters a pointer event in [../symbols/JXG.Board.html#_board_touches](../symbols/JXG.Board.html#_board_touches)JXG.Board#_board_touches.

<private>

**[../symbols/JXG.Board.html#_pointerStorePosition](../symbols/JXG.Board.html#_pointerStorePosition)_pointerStorePosition**(evt)

Store the position of a pointer event.

<private>

**[../symbols/JXG.Board.html#_removeObj](../symbols/JXG.Board.html#_removeObj)_removeObj**(object, saveMethod)

Inner, recursive method of removeObject.

<private>

**[../symbols/JXG.Board.html#_set](../symbols/JXG.Board.html#_set)_set**(key, value)

Sets the value of attribute key to value.

<private>

**[../symbols/JXG.Board.html#_setSelectionPolygonFromBox](../symbols/JXG.Board.html#_setSelectionPolygonFromBox)_setSelectionPolygonFromBox**()

Update the Selection rectangle.

<private>

**[../symbols/JXG.Board.html#_startSelecting](../symbols/JXG.Board.html#_startSelecting)_startSelecting**(pos)

Start the selection of a region.

<private>

**[../symbols/JXG.Board.html#_stopSelecting](../symbols/JXG.Board.html#_stopSelecting)_stopSelecting**(evt)

Update the selection rectangle during an up event.

<private>

**[../symbols/JXG.Board.html#_testForSelection](../symbols/JXG.Board.html#_testForSelection)_testForSelection**(evt)

Test if a down event should start a selection.

**[../symbols/JXG.Board.html#addAnimation](../symbols/JXG.Board.html#addAnimation)addAnimation**(element)

Adds an animation.

**[../symbols/JXG.Board.html#addChild](../symbols/JXG.Board.html#addChild)addChild**(board)

Adds a dependent board to this board.

**[../symbols/JXG.Board.html#addConditions](../symbols/JXG.Board.html#addConditions)addConditions**(str)

Add conditional updates to the elements.

**[../symbols/JXG.Board.html#addEventHandlers](../symbols/JXG.Board.html#addEventHandlers)addEventHandlers**()

Add all possible event handlers to the board object
that move objects, i.e.

**[../symbols/JXG.Board.html#addFullscreenEventHandlers](../symbols/JXG.Board.html#addFullscreenEventHandlers)addFullscreenEventHandlers**()

Add fullscreen events which update the CSS transformation matrix to correct
the mouse/touch/pointer positions in case of CSS transformations.

**[../symbols/JXG.Board.html#addGrid](../symbols/JXG.Board.html#addGrid)addGrid**()

Adds a grid to the board according to the settings given in board.options.

**[../symbols/JXG.Board.html#addHook](../symbols/JXG.Board.html#addHook)addHook**(hook, m, context)

Please use JXG.Board.on instead.

**[../symbols/JXG.Board.html#addKeyboardEventHandlers](../symbols/JXG.Board.html#addKeyboardEventHandlers)addKeyboardEventHandlers**()

Register keyboard event handlers.

**[../symbols/JXG.Board.html#addLogEntry](../symbols/JXG.Board.html#addLogEntry)addLogEntry**(type, obj, pos)

Add user activity to the array 'board.userLog'.

**[../symbols/JXG.Board.html#addMouseEventHandlers](../symbols/JXG.Board.html#addMouseEventHandlers)addMouseEventHandlers**()

Registers mouse move, down and wheel event handlers.

**[../symbols/JXG.Board.html#addPointerEventHandlers](../symbols/JXG.Board.html#addPointerEventHandlers)addPointerEventHandlers**()

Registers pointer event handlers.

**[../symbols/JXG.Board.html#addResizeEventHandlers](../symbols/JXG.Board.html#addResizeEventHandlers)addResizeEventHandlers**()

Add resize related event handlers

**[../symbols/JXG.Board.html#addTouchEventHandlers](../symbols/JXG.Board.html#addTouchEventHandlers)addTouchEventHandlers**(appleGestures)

Register touch start and move and gesture start and change event handlers.

**[../symbols/JXG.Board.html#addWheelEventHandlers](../symbols/JXG.Board.html#addWheelEventHandlers)addWheelEventHandlers**()

Registers pointer event handlers.

**[../symbols/JXG.Board.html#animate](../symbols/JXG.Board.html#animate)animate**()

General purpose animation function.

**[../symbols/JXG.Board.html#applyZoom](../symbols/JXG.Board.html#applyZoom)applyZoom**()

Apply update on all objects with the new zoom-factors.

**[../symbols/JXG.Board.html#calculateSnapSizes](../symbols/JXG.Board.html#calculateSnapSizes)calculateSnapSizes**()

Calculates adequate snap sizes.

<private>

**[../symbols/JXG.Board.html#checkFrameRate](../symbols/JXG.Board.html#checkFrameRate)checkFrameRate**(evt)

Returns false if the event has been triggered faster than the maximum frame rate.

**[../symbols/JXG.Board.html#clearTraces](../symbols/JXG.Board.html#clearTraces)clearTraces**()

Delete the elements drawn as part of a trace of an element.

**[../symbols/JXG.Board.html#clickDownArrow](../symbols/JXG.Board.html#clickDownArrow)clickDownArrow**()

Handler for click on down arrow in the navigation bar

**[../symbols/JXG.Board.html#clickLeftArrow](../symbols/JXG.Board.html#clickLeftArrow)clickLeftArrow**()

Handler for click on left arrow in the navigation bar

**[../symbols/JXG.Board.html#clickRightArrow](../symbols/JXG.Board.html#clickRightArrow)clickRightArrow**()

Handler for click on right arrow in the navigation bar

**[../symbols/JXG.Board.html#clickUpArrow](../symbols/JXG.Board.html#clickUpArrow)clickUpArrow**()

Handler for click on up arrow in the navigation bar

**[../symbols/JXG.Board.html#create](../symbols/JXG.Board.html#create)create**(elementType, parents, attributes)

Creates a new geometric element of type elementType.

**[../symbols/JXG.Board.html#createElement](../symbols/JXG.Board.html#createElement)createElement**()

Deprecated name for JXG.Board.create.

**[../symbols/JXG.Board.html#createRoulette](../symbols/JXG.Board.html#createRoulette)createRoulette**(c1, c2, start_c1, stepsize, direction, time, pointlist)

Function to animate a curve rolling on another curve.

**[../symbols/JXG.Board.html#dehighlightAll](../symbols/JXG.Board.html#dehighlightAll)dehighlightAll**()

Remove highlighting of all elements.

**[../symbols/JXG.Board.html#displayInfobox](../symbols/JXG.Board.html#displayInfobox)displayInfobox**(val)

Set infobox visible / invisible.

**[../symbols/JXG.Board.html#emulateColorblindness](../symbols/JXG.Board.html#emulateColorblindness)emulateColorblindness**(deficiency)

Initializes color blindness simulation.

**[../symbols/JXG.Board.html#finalizeAdding](../symbols/JXG.Board.html#finalizeAdding)finalizeAdding**(obj)

After construction of the object the visibility is set
and the label is constructed if necessary.

**[../symbols/JXG.Board.html#fullscreenListener](../symbols/JXG.Board.html#fullscreenListener)fullscreenListener**(evt)

If fullscreen mode is toggled, the possible CSS transformations
which are applied to the JSXGraph canvas have to be reread.

**[../symbols/JXG.Board.html#fullUpdate](../symbols/JXG.Board.html#fullUpdate)fullUpdate**()

Runs through all elements and calls their update() method and update the conditions.

**[../symbols/JXG.Board.html#generateId](../symbols/JXG.Board.html#generateId)generateId**()

Generates unique id for a board.

**[../symbols/JXG.Board.html#generateName](../symbols/JXG.Board.html#generateName)generateName**(object)

Generates an unique name for the given object.

**[../symbols/JXG.Board.html#gestureChangeListener](../symbols/JXG.Board.html#gestureChangeListener)gestureChangeListener**(evt)

Triggered on iOS/Safari while the user inputs a gesture (e.g.

**[../symbols/JXG.Board.html#gestureStartListener](../symbols/JXG.Board.html#gestureStartListener)gestureStartListener**(evt)

Called by iOS/Safari as soon as the user starts a gesture.

**[../symbols/JXG.Board.html#getAllObjectsUnderMouse](../symbols/JXG.Board.html#getAllObjectsUnderMouse)getAllObjectsUnderMouse**(evt)

Collects all elements under current mouse position.

**[../symbols/JXG.Board.html#getAllUnderMouse](../symbols/JXG.Board.html#getAllUnderMouse)getAllUnderMouse**(evt)

Collects all elements under current mouse position plus current user coordinates of mouse cursor.

**[../symbols/JXG.Board.html#getBoundingBox](../symbols/JXG.Board.html#getBoundingBox)getBoundingBox**()

Get the bounding box of the board.

**[../symbols/JXG.Board.html#getCoordsTopLeftCorner](../symbols/JXG.Board.html#getCoordsTopLeftCorner)getCoordsTopLeftCorner**()

Calculates mouse coordinates relative to the boards container.

**[../symbols/JXG.Board.html#getMousePosition](../symbols/JXG.Board.html#getMousePosition)getMousePosition**(e, i)

Get the position of the pointing device in screen coordinates, relative to the upper left corner
of the host tag.

<private>

**[../symbols/JXG.Board.html#getScrCoordsOfMouse](../symbols/JXG.Board.html#getScrCoordsOfMouse)getScrCoordsOfMouse**(x, y)

Returns the input parameters in an array.

**[../symbols/JXG.Board.html#getUsrCoordsOfMouse](../symbols/JXG.Board.html#getUsrCoordsOfMouse)getUsrCoordsOfMouse**(evt)

This method calculates the user coords of the current mouse coordinates.

**[../symbols/JXG.Board.html#hasPoint](../symbols/JXG.Board.html#hasPoint)hasPoint**(x, y)

Checks if the given point is inside the boundingbox.

**[../symbols/JXG.Board.html#highlightCustomInfobox](../symbols/JXG.Board.html#highlightCustomInfobox)highlightCustomInfobox**(text, el)

Changes the text of the info box to what is provided via text.

**[../symbols/JXG.Board.html#highlightInfobox](../symbols/JXG.Board.html#highlightInfobox)highlightInfobox**(x, y, el)

Changes the text of the info box to show the given coordinates.

**[../symbols/JXG.Board.html#initGeonextBoard](../symbols/JXG.Board.html#initGeonextBoard)initGeonextBoard**()

Initialize some objects which are contained in every GEONExT construction by default,
but are not contained in the gxt files.

**[../symbols/JXG.Board.html#initInfobox](../symbols/JXG.Board.html#initInfobox)initInfobox**(attributes)

Initialize the info box object which is used to display
the coordinates of points near the mouse pointer,

**[../symbols/JXG.Board.html#initMoveObject](../symbols/JXG.Board.html#initMoveObject)initMoveObject**(x, y, evt, type)

Collects all elements below the current mouse pointer and fulfilling the following constraints:

- isDraggable

- visible

- not fixed

- not frozen

**[../symbols/JXG.Board.html#initMoveOrigin](../symbols/JXG.Board.html#initMoveOrigin)initMoveOrigin**(x, y)

Initiate moving the origin.

**[../symbols/JXG.Board.html#keyDownListener](../symbols/JXG.Board.html#keyDownListener)keyDownListener**(evt)

Allow moving of JSXGraph elements with arrow keys.

**[../symbols/JXG.Board.html#keyFocusInListener](../symbols/JXG.Board.html#keyFocusInListener)keyFocusInListener**(evt)

Event listener for SVG elements getting focus.

**[../symbols/JXG.Board.html#keyFocusOutListener](../symbols/JXG.Board.html#keyFocusOutListener)keyFocusOutListener**(evt)

Event listener for SVG elements losing focus.

**[../symbols/JXG.Board.html#migratePoint](../symbols/JXG.Board.html#migratePoint)migratePoint**(src, dest, copyName)

Migrate the dependency properties of the point src
to the point dest and delete the point src.

**[../symbols/JXG.Board.html#mouseClickListener](../symbols/JXG.Board.html#mouseClickListener)mouseClickListener**(evt)

This method is called by the browser when the mouse device clicks on the screen.

**[../symbols/JXG.Board.html#mouseDblClickListener](../symbols/JXG.Board.html#mouseDblClickListener)mouseDblClickListener**(evt)

This method is called by the browser when the mouse device double clicks on the screen.

**[../symbols/JXG.Board.html#mouseDownListener](../symbols/JXG.Board.html#mouseDownListener)mouseDownListener**(evt)

This method is called by the browser when the mouse button is clicked.

**[../symbols/JXG.Board.html#mouseMoveListener](../symbols/JXG.Board.html#mouseMoveListener)mouseMoveListener**(evt)

This method is called by the browser when the mouse is moved.

**[../symbols/JXG.Board.html#mouseUpListener](../symbols/JXG.Board.html#mouseUpListener)mouseUpListener**(evt)

This method is called by the browser when the mouse button is released.

**[../symbols/JXG.Board.html#mouseWheelListener](../symbols/JXG.Board.html#mouseWheelListener)mouseWheelListener**(evt)

Handler for mouse wheel events.

**[../symbols/JXG.Board.html#moveObject](../symbols/JXG.Board.html#moveObject)moveObject**(x, y, o, evt, type)

Moves an object.

**[../symbols/JXG.Board.html#moveOrigin](../symbols/JXG.Board.html#moveOrigin)moveOrigin**(x, y, diff)

Moves the origin and initializes an update of all elements.

<private>

**[../symbols/JXG.Board.html#originMoveEnd](../symbols/JXG.Board.html#originMoveEnd)originMoveEnd**()

Stop moving the origin with one finger

**[../symbols/JXG.Board.html#pointerClickListener](../symbols/JXG.Board.html#pointerClickListener)pointerClickListener**(evt)

This method is called by the browser when a pointer device clicks on the screen.

**[../symbols/JXG.Board.html#pointerDblClickListener](../symbols/JXG.Board.html#pointerDblClickListener)pointerDblClickListener**(evt)

This method is called by the browser when a pointer device double clicks on the screen.

**[../symbols/JXG.Board.html#pointerDownListener](../symbols/JXG.Board.html#pointerDownListener)pointerDownListener**(evt, object, allowDefaultEventHandling)

This method is called by the browser when a pointing device is pressed on the screen.

**[../symbols/JXG.Board.html#pointerLeaveListener](../symbols/JXG.Board.html#pointerLeaveListener)pointerLeaveListener**(evt)

Triggered by the pointerleave event.

**[../symbols/JXG.Board.html#pointerMoveListener](../symbols/JXG.Board.html#pointerMoveListener)pointerMoveListener**(evt)

Called periodically by the browser while the user moves a pointing device across the screen.

**[../symbols/JXG.Board.html#pointerUpListener](../symbols/JXG.Board.html#pointerUpListener)pointerUpListener**(evt)

Triggered as soon as the user stops touching the device with at least one finger.

**[../symbols/JXG.Board.html#prepareUpdate](../symbols/JXG.Board.html#prepareUpdate)prepareUpdate**(drag)

Sets for all objects the needsUpdate flag to 'true'.

**[../symbols/JXG.Board.html#printListener](../symbols/JXG.Board.html#printListener)printListener**(evt)

Update the container before and after printing.

**[../symbols/JXG.Board.html#printListenerMatch](../symbols/JXG.Board.html#printListenerMatch)printListenerMatch**(mql)

Wrapper for printListener to be used in mediaQuery matches.

**[../symbols/JXG.Board.html#removeAncestors](../symbols/JXG.Board.html#removeAncestors)removeAncestors**(object)

Removes the ancestors of an object an the object itself from board and renderer.

**[../symbols/JXG.Board.html#removeChild](../symbols/JXG.Board.html#removeChild)removeChild**(board)

Deletes a board from the list of dependent boards.

**[../symbols/JXG.Board.html#removeEventHandlers](../symbols/JXG.Board.html#removeEventHandlers)removeEventHandlers**()

Remove all event handlers from the board object

**[../symbols/JXG.Board.html#removeFullscreenEventHandlers](../symbols/JXG.Board.html#removeFullscreenEventHandlers)removeFullscreenEventHandlers**()

Remove all registered event handlers regarding fullscreen mode.

**[../symbols/JXG.Board.html#removeGrids](../symbols/JXG.Board.html#removeGrids)removeGrids**()

Removes all grids assigned to this board.

**[../symbols/JXG.Board.html#removeHook](../symbols/JXG.Board.html#removeHook)removeHook**(id)

Please use JXG.Board.off instead.

**[../symbols/JXG.Board.html#removeKeyboardEventHandlers](../symbols/JXG.Board.html#removeKeyboardEventHandlers)removeKeyboardEventHandlers**()

Remove all registered touch event handlers.

**[../symbols/JXG.Board.html#removeMouseEventHandlers](../symbols/JXG.Board.html#removeMouseEventHandlers)removeMouseEventHandlers**()

De-register mouse event handlers.

**[../symbols/JXG.Board.html#removeObject](../symbols/JXG.Board.html#removeObject)removeObject**(object, saveMethod)

Removes object from board and from the renderer object.

**[../symbols/JXG.Board.html#removePointerEventHandlers](../symbols/JXG.Board.html#removePointerEventHandlers)removePointerEventHandlers**()

Remove MSPointer* Event handlers.

**[../symbols/JXG.Board.html#removeResizeEventHandlers](../symbols/JXG.Board.html#removeResizeEventHandlers)removeResizeEventHandlers**()

Remove resize related event handlers

**[../symbols/JXG.Board.html#removeTouchEventHandlers](../symbols/JXG.Board.html#removeTouchEventHandlers)removeTouchEventHandlers**()

Remove all registered touch event handlers.

**[../symbols/JXG.Board.html#resizeContainer](../symbols/JXG.Board.html#resizeContainer)resizeContainer**(canvasWidth, canvasHeight, dontset, dontSetBoundingBox)

Change the height and width of the board's container.

**[../symbols/JXG.Board.html#resizeListener](../symbols/JXG.Board.html#resizeListener)resizeListener**()

Fallback solutions if there is no resizeObserver available in the browser.

<private>

**[../symbols/JXG.Board.html#saveStartPos](../symbols/JXG.Board.html#saveStartPos)saveStartPos**(obj, targets)

Helper function which returns a reasonable starting point for the object being dragged.

**[../symbols/JXG.Board.html#scrollListener](../symbols/JXG.Board.html#scrollListener)scrollListener**(evt)

Listener to watch for scroll events.

**[../symbols/JXG.Board.html#select](../symbols/JXG.Board.html#select)select**(str, onlyByIdOrName)

Select a single or multiple elements at once.

**[../symbols/JXG.Board.html#setAttribute](../symbols/JXG.Board.html#setAttribute)setAttribute**(attributes)

Sets an arbitrary number of attributes.

**[../symbols/JXG.Board.html#setBoundingBox](../symbols/JXG.Board.html#setBoundingBox)setBoundingBox**(bbox, keepaspectratio, setZoom)

Set the bounding box of the board.

**[../symbols/JXG.Board.html#setId](../symbols/JXG.Board.html#setId)setId**(obj, type)

Composes an id for an element.

**[../symbols/JXG.Board.html#setZoom](../symbols/JXG.Board.html#setZoom)setZoom**(fX, fY)

Sets the zoom level to fX resp fY.

**[../symbols/JXG.Board.html#showDependencies](../symbols/JXG.Board.html#showDependencies)showDependencies**()

Lists the dependencies graph in a new HTML-window.

**[../symbols/JXG.Board.html#showXML](../symbols/JXG.Board.html#showXML)showXML**()

Lists the XML code of the construction in a new HTML-window.

<private>

**[../symbols/JXG.Board.html#startFullscreenResizeObserver](../symbols/JXG.Board.html#startFullscreenResizeObserver)startFullscreenResizeObserver**(node)

Start resize observer to handle
orientation changes in fullscreen mode.

**[../symbols/JXG.Board.html#startIntersectionObserver](../symbols/JXG.Board.html#startIntersectionObserver)startIntersectionObserver**()

Watch for changes of the visibility of the JSXGraph container element.

**[../symbols/JXG.Board.html#startResizeObserver](../symbols/JXG.Board.html#startResizeObserver)startResizeObserver**()

Start observer which reacts to size changes of the JSXGraph
container div element.

**[../symbols/JXG.Board.html#startSelectionMode](../symbols/JXG.Board.html#startSelectionMode)startSelectionMode**()

Start selection mode.

**[../symbols/JXG.Board.html#stopAllAnimation](../symbols/JXG.Board.html#stopAllAnimation)stopAllAnimation**()

Cancels all running animations.

<private>

**[../symbols/JXG.Board.html#stopFullscreenResizeObserver](../symbols/JXG.Board.html#stopFullscreenResizeObserver)stopFullscreenResizeObserver**(node)

Remove resize observer to handle orientation changes in fullscreen mode.

**[../symbols/JXG.Board.html#stopIntersectionObserver](../symbols/JXG.Board.html#stopIntersectionObserver)stopIntersectionObserver**()

Stop the intersection observer

**[../symbols/JXG.Board.html#stopResizeObserver](../symbols/JXG.Board.html#stopResizeObserver)stopResizeObserver**()

Stops the resize observer.

**[../symbols/JXG.Board.html#stopSelectionMode](../symbols/JXG.Board.html#stopSelectionMode)stopSelectionMode**()

Finalize the selection: disable selection mode and return the coordinates
of the selection rectangle.

**[../symbols/JXG.Board.html#suppressDefault](../symbols/JXG.Board.html#suppressDefault)suppressDefault**(e)

Suppresses the default event handling.

**[../symbols/JXG.Board.html#suspendUpdate](../symbols/JXG.Board.html#suspendUpdate)suspendUpdate**()

Stop updates of the board.

**[../symbols/JXG.Board.html#toFullscreen](../symbols/JXG.Board.html#toFullscreen)toFullscreen**(id)

Expand the JSXGraph construction to fullscreen.

**[../symbols/JXG.Board.html#touchEndListener](../symbols/JXG.Board.html#touchEndListener)touchEndListener**(evt)

Triggered as soon as the user stops touching the device with at least one finger.

**[../symbols/JXG.Board.html#touchMoveListener](../symbols/JXG.Board.html#touchMoveListener)touchMoveListener**(evt)

Called periodically by the browser while the user moves his fingers across the device.

<private>

**[../symbols/JXG.Board.html#touchOriginMove](../symbols/JXG.Board.html#touchOriginMove)touchOriginMove**(evt)

Move the origin with one finger

**[../symbols/JXG.Board.html#touchStartListener](../symbols/JXG.Board.html#touchStartListener)touchStartListener**(evt)

This method is called by the browser when a finger touches the surface of the touch-device.

<private>

**[../symbols/JXG.Board.html#touchStartMoveOriginOneFinger](../symbols/JXG.Board.html#touchStartMoveOriginOneFinger)touchStartMoveOriginOneFinger**(evt)

Start moving the origin with one finger.

**[../symbols/JXG.Board.html#twoFingerMove](../symbols/JXG.Board.html#twoFingerMove)twoFingerMove**(p1, p2, o, evt)

Moves elements in multitouch mode.

**[../symbols/JXG.Board.html#twoFingerTouchObject](../symbols/JXG.Board.html#twoFingerTouchObject)twoFingerTouchObject**(tar, drag, id)

Moves, rotates and scales a line or polygon with two fingers.

**[../symbols/JXG.Board.html#unsuspendUpdate](../symbols/JXG.Board.html#unsuspendUpdate)unsuspendUpdate**()

Enable updates of the board.

**[../symbols/JXG.Board.html#update](../symbols/JXG.Board.html#update)update**(drag)

Runs through most elements and calls their update() method and update the conditions.

**updateConditions**()

**[../symbols/JXG.Board.html#updateContainerDims](../symbols/JXG.Board.html#updateContainerDims)updateContainerDims**(width, height)

Update the width and height of the JSXGraph container div element.

**[../symbols/JXG.Board.html#updateCoords](../symbols/JXG.Board.html#updateCoords)updateCoords**()

Update the coords object of all elements which possess this
property.

**[../symbols/JXG.Board.html#updateCSSTransforms](../symbols/JXG.Board.html#updateCSSTransforms)updateCSSTransforms**()

Update CSS transformations of type scaling.

**[../symbols/JXG.Board.html#updateElements](../symbols/JXG.Board.html#updateElements)updateElements**(drag)

Runs through all elements and calls their update() method.

**[../symbols/JXG.Board.html#updateHooks](../symbols/JXG.Board.html#updateHooks)updateHooks**(m)

Runs through all hooked functions and calls them.

**[../symbols/JXG.Board.html#updateInfobox](../symbols/JXG.Board.html#updateInfobox)updateInfobox**(el)

Updates and displays a little info box to show coordinates of current selected points.

**[../symbols/JXG.Board.html#updateRenderer](../symbols/JXG.Board.html#updateRenderer)updateRenderer**()

Runs through all elements and calls their update() method.

**[../symbols/JXG.Board.html#updateRendererCanvas](../symbols/JXG.Board.html#updateRendererCanvas)updateRendererCanvas**()

Runs through all elements and calls their update() method.

**[../symbols/JXG.Board.html#zoom100](../symbols/JXG.Board.html#zoom100)zoom100**()

Reset the zoom level to the original zoom level from initBoard();
Additionally, if the board as been initialized with a boundingBox (which is the default),
restore the viewport to the original viewport during initialization.

**[../symbols/JXG.Board.html#zoomAllPoints](../symbols/JXG.Board.html#zoomAllPoints)zoomAllPoints**()

Zooms the board so every visible point is shown.

**[../symbols/JXG.Board.html#zoomElements](../symbols/JXG.Board.html#zoomElements)zoomElements**(elements)

Reset the bounding box and the zoom level to 100% such that a given set of elements is
within the board's viewport.

**[../symbols/JXG.Board.html#zoomIn](../symbols/JXG.Board.html#zoomIn)zoomIn**(x, y)

Zooms into the board by the factors board.attr.zoom.factorX and board.attr.zoom.factorY and applies the zoom.

**[../symbols/JXG.Board.html#zoomOut](../symbols/JXG.Board.html#zoomOut)zoomOut**(x, y)

Zooms out of the board by the factors board.attr.zoom.factorX and board.attr.zoom.factorY and applies the zoom.

Event Summary

Event Attributes
Event Name and Description

**[../symbols/JXG.Board.html#event:attribute](../symbols/JXG.Board.html#event:attribute)attribute**(e)

Whenever the [../symbols/JXG.Board.html#setAttribute](../symbols/JXG.Board.html#setAttribute)JXG.Board#setAttribute is called.

**[../symbols/JXG.Board.html#event:boundingbox](../symbols/JXG.Board.html#event:boundingbox)boundingbox**()

The bounding box of the board has changed.

**[../symbols/JXG.Board.html#event:click](../symbols/JXG.Board.html#event:click)click**(e)

Whenever the user clicks on the board.

**[../symbols/JXG.Board.html#event:dblclick](../symbols/JXG.Board.html#event:dblclick)dblclick**(e)

Whenever the user double clicks on the board.

**[../symbols/JXG.Board.html#event:down](../symbols/JXG.Board.html#event:down)down**(e)

Whenever the user starts to touch or click the board.

**[../symbols/JXG.Board.html#event:hit](../symbols/JXG.Board.html#event:hit)hit**(e, el, target)

Whenever an element is highlighted this event is fired.

**[../symbols/JXG.Board.html#event:keymove](../symbols/JXG.Board.html#event:keymove)keymove**(e, mode)

This event is fired whenever the user is moving an element over the board by
pressing arrow keys on a keyboard.

**[../symbols/JXG.Board.html#event:mouseclick](../symbols/JXG.Board.html#event:mouseclick)mouseclick**(e)

Whenever the user clicks on the board with a mouse device.

**[../symbols/JXG.Board.html#event:mousedblclick](../symbols/JXG.Board.html#event:mousedblclick)mousedblclick**(e)

Whenever the user double clicks on the board with a mouse device.

**[../symbols/JXG.Board.html#event:mousedown](../symbols/JXG.Board.html#event:mousedown)mousedown**(e)

Whenever the user starts to click on the board.

**[../symbols/JXG.Board.html#event:mousehit](../symbols/JXG.Board.html#event:mousehit)mousehit**(e, el, target)

Whenever an element is highlighted this event is fired.

**[../symbols/JXG.Board.html#event:mousemove](../symbols/JXG.Board.html#event:mousemove)mousemove**(e, mode)

This event is fired whenever the user is moving the mouse over the board.

**[../symbols/JXG.Board.html#event:mousemoveselecting](../symbols/JXG.Board.html#event:mousemoveselecting)mousemoveselecting**()

A move event while selecting of a region is active
from a device sending mouse events.

**[../symbols/JXG.Board.html#event:mousestartselecting](../symbols/JXG.Board.html#event:mousestartselecting)mousestartselecting**()

Select a region is started during a down event
from a device sending mouse events or by calling
JXG.Board.startSelectionMode.

**[../symbols/JXG.Board.html#event:mousestopselecting](../symbols/JXG.Board.html#event:mousestopselecting)mousestopselecting**()

Selection of a region is stopped during an up event
from a device sending mouse events.

**[../symbols/JXG.Board.html#event:mouseup](../symbols/JXG.Board.html#event:mouseup)mouseup**(e)

Whenever the user releases the mousebutton over the board.

**[../symbols/JXG.Board.html#event:move](../symbols/JXG.Board.html#event:move)move**(e, mode)

This event is fired whenever the user is moving the finger or mouse pointer over the board.

**[../symbols/JXG.Board.html#event:moveselecting](../symbols/JXG.Board.html#event:moveselecting)moveselecting**()

A move event while selecting of a region is active.

**[../symbols/JXG.Board.html#event:pendown](../symbols/JXG.Board.html#event:pendown)pendown**(e)

Whenever the user taps the pen on the board.

**[../symbols/JXG.Board.html#event:penmove](../symbols/JXG.Board.html#event:penmove)penmove**(e, mode)

This event is fired whenever the user is moving the pen over the board.

**[../symbols/JXG.Board.html#event:pointerclick](../symbols/JXG.Board.html#event:pointerclick)pointerclick**(e)

Whenever the user clicks on the board with a pointer device.

**[../symbols/JXG.Board.html#event:pointerdblclick](../symbols/JXG.Board.html#event:pointerdblclick)pointerdblclick**(e)

Whenever the user double clicks on the board with a pointer device.

**[../symbols/JXG.Board.html#event:pointerdown](../symbols/JXG.Board.html#event:pointerdown)pointerdown**(e)

Whenever the user starts to click on the board with a
device sending pointer events.

**[../symbols/JXG.Board.html#event:pointermove](../symbols/JXG.Board.html#event:pointermove)pointermove**(e, mode)

This event is fired whenever the user is moving the mouse over the board with a
device sending pointer events.

**[../symbols/JXG.Board.html#event:pointermoveselecting](../symbols/JXG.Board.html#event:pointermoveselecting)pointermoveselecting**()

Select a region is started during a down event
from a device sending mouse events.

**[../symbols/JXG.Board.html#event:pointerstartselecting](../symbols/JXG.Board.html#event:pointerstartselecting)pointerstartselecting**()

Select a region is started during a down event
from a device sending pointer events or by calling
JXG.Board.startSelectionMode.

**[../symbols/JXG.Board.html#event:pointerstopselecting](../symbols/JXG.Board.html#event:pointerstopselecting)pointerstopselecting**()

Selection of a region is stopped during an up event
from a device sending pointer events.

**[../symbols/JXG.Board.html#event:pointerup](../symbols/JXG.Board.html#event:pointerup)pointerup**(e)

Whenever the user releases the mousebutton over the board with a
device sending pointer events.

**[../symbols/JXG.Board.html#event:startselecting](../symbols/JXG.Board.html#event:startselecting)startselecting**()

Select a region is started during a down event or by calling
JXG.Board.startSelectionMode

**[../symbols/JXG.Board.html#event:stopselecting](../symbols/JXG.Board.html#event:stopselecting)stopselecting**()

Selection of a region is stopped during an up event.

**[../symbols/JXG.Board.html#event:touchend](../symbols/JXG.Board.html#event:touchend)touchend**(e)

Whenever the user stops touching the board.

**[../symbols/JXG.Board.html#event:touchmove](../symbols/JXG.Board.html#event:touchmove)touchmove**(e, mode)

This event is fired whenever the user is moving the finger over the board.

**[../symbols/JXG.Board.html#event:touchmoveselecting](../symbols/JXG.Board.html#event:touchmoveselecting)touchmoveselecting**()

Select a region is started during a down event
from a device sending touch events.

**[../symbols/JXG.Board.html#event:touchstart](../symbols/JXG.Board.html#event:touchstart)touchstart**(e)

Whenever the user starts to touch the board.

**[../symbols/JXG.Board.html#event:touchstartselecting](../symbols/JXG.Board.html#event:touchstartselecting)touchstartselecting**()

Select a region is started during a down event
from a device sending touch events or by calling
JXG.Board.startSelectionMode.

**[../symbols/JXG.Board.html#event:touchstopselecting](../symbols/JXG.Board.html#event:touchstopselecting)touchstopselecting**()

Selection of a region is stopped during an up event
from a device sending touch events.

**[../symbols/JXG.Board.html#event:up](../symbols/JXG.Board.html#event:up)up**(e)

Whenever the user stops to touch or click the board.

**[../symbols/JXG.Board.html#event:update](../symbols/JXG.Board.html#event:update)update**()

This board is updated.

Class Detail

**JXG.Board**(container, renderer, id, origin, zoomX, zoomY, unitX, unitY, canvasWidth, canvasHeight, attributes)

Constructs a new Board object.

Parameters:

{String|Object}  **container**

The id of or reference to the HTML DOM element
the board is drawn in. This is usually a HTML div. If it is the reference to an HTML element and this element does not have an attribute "id",
this attribute "id" is set to a random value.

{[../symbols/JXG.AbstractRenderer.html](../symbols/JXG.AbstractRenderer.html)JXG.AbstractRenderer}  **renderer**

The reference of a renderer.

{String}  **id**

Unique identifier for the board, may be an empty string or null or even undefined.

{[../symbols/JXG.Coords.html](../symbols/JXG.Coords.html)JXG.Coords}  **origin**

The coordinates where the origin is placed, in user coordinates.

{Number}  **zoomX**

Zoom factor in x-axis direction

{Number}  **zoomY**

Zoom factor in y-axis direction

{Number}  **unitX**

Units in x-axis direction

{Number}  **unitY**

Units in y-axis direction

{Number}  **canvasWidth**

The width of canvas

{Number}  **canvasHeight**

The height of canvas

{Object}  **attributes**

The attributes object given to [../symbols/JXG.JSXGraph.html#.initBoard](../symbols/JXG.JSXGraph.html#.initBoard)JXG.JSXGraph.initBoard

Attribute Detail

{Number}
**animationDelay**

Time (in msec) between two animation steps. Used in
[../symbols/JXG.CoordsElement.html#moveAlong](../symbols/JXG.CoordsElement.html#moveAlong)JXG.CoordsElement#moveAlong, [../symbols/JXG.CoordsElement.html#moveTo](../symbols/JXG.CoordsElement.html#moveTo)JXG.CoordsElement#moveTo and
[../symbols/JXG.CoordsElement.html#visit](../symbols/JXG.CoordsElement.html#visit)JXG.CoordsElement#visit.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/JXG.CoordsElement.html#moveAlong](../symbols/JXG.CoordsElement.html#moveAlong)JXG.CoordsElement#moveAlong

[../symbols/JXG.CoordsElement.html#moveTo](../symbols/JXG.CoordsElement.html#moveTo)JXG.CoordsElement#moveTo

[../symbols/JXG.CoordsElement.html#visit](../symbols/JXG.CoordsElement.html#visit)JXG.CoordsElement#visit

Default Value:

35

{Boolean}
**axis**

Show default axis.
If shown, the horizontal axis can be accessed via JXG.Board.defaultAxes.x, the
vertical axis can be accessed via JXG.Board.defaultAxes.y.
Both axes have a sub-element "defaultTicks".

Value can be Boolean or an object containing axis attributes.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

Default Value:

false

{Array}
**boundingBox**

Bounding box of the visible area in user coordinates.
It is an array consisting of four values:
[x1, y1, x2, y2]

The canvas will be spanned from the upper left corner (x1, y1)
to the lower right corner (x2, y2).

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

var board = JXG.JSXGraph.initBoard('jxgbox', {
boundingbox: [-5, 5, 5, -5],
axis: true
});
```

See:

[../symbols/JXG.Board.html#maxBoundingBox](../symbols/JXG.Board.html#maxBoundingBox)JXG.Board#maxBoundingBox

[../symbols/JXG.Board.html#keepAspectRatio](../symbols/JXG.Board.html#keepAspectRatio)JXG.Board#keepAspectRatio

Default Value:

[-5, 5, 5, -5]

{Boolean}
**browserPan**

Enable browser scrolling on touch interfaces if the user double taps into an empty region
of the board. In turn, browser scrolling is deactivated as soon as a JSXGraph element is dragged.

-  Implemented for pointer touch devices - not with mouse, pen or old iOS touch.

-  It only works if browserPan:true

-  One finger action by the settings "pan.enabled:true" and "pan.needTwoFingers:false" has priority.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

const board = JXG.JSXGraph.initBoard('jxgbox', {
boundingbox: [-5, 5, 5, -5], axis: true,
pan: {
enabled: true,
needTwoFingers: true,
},
browserPan: true,
zoom: {
enabled: false
}
});

var p1 = board.create('point', [1, -1]);
var p2 = board.create('point', [2.5, -2]);
var li1 = board.create('line', [p1, p2]);

```

```

See:

[../symbols/JXG.Board.html#pan](../symbols/JXG.Board.html#pan)JXG.Board#pan

Default Value:

false

{Number}
**clickDelay**

Maximum time delay (in msec) between two clicks to be considered
as double click. This attribute is used together with [../symbols/JXG.Board.html#dblClickSuppressClick](../symbols/JXG.Board.html#dblClickSuppressClick)JXG.Board#dblClickSuppressClick.
The JavaScript standard is that
a click event is preceded by two click events,
see https://developer.mozilla.org/en-US/docs/Web/API/Element/dblclick_event.
In case of [../symbols/JXG.Board.html#dblClickSuppressClick](../symbols/JXG.Board.html#dblClickSuppressClick)JXG.Board#dblClickSuppressClick being true, the JavaScript standard is ignored and
this time delay is used to suppress the two click events if they are followed by a double click event.

In case of [../symbols/JXG.Board.html#dblClickSuppressClick](../symbols/JXG.Board.html#dblClickSuppressClick)JXG.Board#dblClickSuppressClick being false, this attribute is used
to clear the list of clicked elements after the time specified by this attribute.

Recommendation: if [../symbols/JXG.Board.html#dblClickSuppressClick](../symbols/JXG.Board.html#dblClickSuppressClick)JXG.Board#dblClickSuppressClick is true, use a value of approx. 300,
otherwise stay with the default 600.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/JXG.Board.html#dblClickSuppressClick](../symbols/JXG.Board.html#dblClickSuppressClick)JXG.Board#dblClickSuppressClick

Default Value:

600

{Boolean}
**dblClickSuppressClick**

If false (default), JSXGraph follows the JavaScript standard and fires before a dblclick event two
click events.

If true, the click events are suppressed if there is a dblclick event.
The consequence is that in this case any click event is fired with a delay specified by
[../symbols/JXG.Board.html#clickDelay](../symbols/JXG.Board.html#clickDelay)JXG.Board#clickDelay.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/JXG.Board.html#clickDelay](../symbols/JXG.Board.html#clickDelay)JXG.Board#clickDelay

Default Value:

false

{Object}
**defaultAxes**

Attributes for the default axes in case of the attribute
axis:true in JXG.JSXGraph#initBoard.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

const board = JXG.JSXGraph.initBoard('id', {
boundingbox: [-5, 5, 5, -5], axis:true,
defaultAxes: {
x: {
name: 'Distance (mi)',
withLabel: true,
label: {
position: 'rt',
offset: [-5, 15],
anchorX: 'right'
}
},
y: {
withLabel: true,
name: 'Y',
label: {
position: 'rt',
offset: [-20, -5],
anchorY: 'top'
}
}
}
});

```

```

// Display ticks labels as fractions
var board = JXG.JSXGraph.initBoard('jxgbox', {
boundingbox: [-1.2, 2.3, 1.2, -2.3],
axis: true,
defaultAxes: {
x: {
ticks: {
label: {
useMathJax: true,
display: 'html',
toFraction: true
}
}
},
y: {
ticks: {
label: {
useMathJax: true,
display: 'html',
toFraction: true
}
}
}
}
});

```

```

Default Value:

{x: {name:'x'}, y: {name: 'y'}}

{Object}
**document**

Supply the document object. Defaults to window.document
DOM object

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

Default Value:

false (meaning window.document)

{Object}
**drag**

Control the possibilities for dragging objects.

Possible sub-attributes with default values are:

drag: {
enabled: true   // Allow dragging
}

```

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

Default Value:

{enabled: true}

{Object}
**fullscreen**

Attribute(s) to control the fullscreen icon. The attribute "showFullscreen"
controls if the icon is shown.
The following attribute(s) can be set:

-  symbol (String): Unicode symbol which is shown in the navigation bar.  Default: svg code for '\u26f6', other
possibilities are the unicode symbols '\u26f6' and '\u25a1'. However, '\u26f6' is not supported by MacOS and iOS.

-  scale (number between 0 and 1): Relative size of the larger side of the JSXGraph board in the fullscreen window. 1.0 gives full width or height.
Default value is 0.85.

-  id (String): Id of the HTML element which is brought to full screen or null if the JSXgraph div is taken.
It may be an outer div element, e.g. if the old aspect ratio trick is used. Default: null, i.e. use the JSXGraph div.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

var board = JXG.JSXGraph.initBoard('35bec5a2-fd4d-11e8-ab14-901b0e1b8723',
{boundingbox: [-8, 8, 8,-8], axis: true,
showcopyright: false,
showFullscreen: true,
fullscreen: {
symbol: '\u22c7',
scale: 0.95
}
});
var pol = board.create('polygon', [[0, 1], [3,4], [1,-4]], {fillColor: 'yellow'});

```

```

See:

[../symbols/JXG.Board.html#showFullscreen](../symbols/JXG.Board.html#showFullscreen)JXG.Board#showFullscreen

[../symbols/JXG.AbstractRenderer.html#drawNavigationBar](../symbols/JXG.AbstractRenderer.html#drawNavigationBar)JXG.AbstractRenderer#drawNavigationBar

Default Value:

svg code

{Booelan}
**ignoreLabels**

If set true and
hasPoint() is true for both an element and it's label,
the element (and not the label) is taken as drag element.

If set false and hasPoint() is true for both an element and it's label,
the label is taken (if it is on a higher layer than the element)

Meanwhile, this feature might be irrelevant.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

Default Value:

true

{Object}
**intl**

Support for internationalization of number formatting. This affects

-  axis labels

-  infobox

-  texts consisting of numbers only

-  smartlabel elements

-  slider labels

-  tapemeasure elements

-  integral element labels

See [https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/NumberFormat](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/NumberFormat)https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/NumberFormat
for an overview on the possibilities and the options.

User generated texts consisting of texts AND numbers have to be internationalized by the user, see
[../symbols/Text.html#intl](../symbols/Text.html#intl)Text#intl.
Language locale and options can be individually controlled for each element by its intl attribute.
If no locale is set, the default language of the browser is used.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

// Set the board-wide locale and use individual
// options for a text.
const board = JXG.JSXGraph.initBoard(BOARDID, {
axis: true,
intl: {
enabled: true,
locale: 'de-DE'
},
boundingbox:[-0.5, 0.5, 0.5, -0.5]
});

var t = board.create('text', [0.05, 0.2, -Math.PI*100], {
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

// Here, locale is disabled in general, but enabled for the horizontal
// axis and the infobox.
const board = JXG.JSXGraph.initBoard(BOARDID, {
boundingbox: [-0.5, 0.5, 0.5, -0.5],
intl: {
enabled: false,
locale: 'de-DE'
},
keepaspectratio: true,
axis: true,
defaultAxes: {
x: {
ticks: {
intl: {
enabled: true,
options: {
style: 'unit',
unit: 'kilometer-per-hour',
unitDisplay: 'narrow'
}
}
}
},
y: {
ticks: {
}
}
},
infobox: {
fontSize: 12,
intl: {
enabled: true,
options: {
minimumFractionDigits: 4,
maximumFractionDigits: 5
}
}
}
});

var p = board.create('point', [0.1, 0.1], {});

```

```

See:

[../symbols/Integral.html#label](../symbols/Integral.html#label)Integral#label

[../symbols/Slider.html#intl](../symbols/Slider.html#intl)Slider#intl

[../symbols/Text.html#intl](../symbols/Text.html#intl)Text#intl

[../symbols/Ticks.html#intl](../symbols/Ticks.html#intl)Ticks#intl

[../symbols/JXG.Board.infobox.html](../symbols/JXG.Board.infobox.html)JXG.Board.infobox

Default Value:

{enabled: false}

{Boolean}
**keepAspectRatio**

If set to true, the ratio between horizontal and vertical unit sizes
stays constant - independent of size changes of the hosting HTML div element.

If the aspect ration of the hosting div changes, JSXGraphs will change
the user supplied bounding box accordingly.
This is necessary if circles should look like circles and not
like ellipses. It is recommended to set keepAspectRatio = true
for geometric applets.

For function plotting keepAspectRatio = false
might be the better choice.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/JXG.Board.html#boundingBox](../symbols/JXG.Board.html#boundingBox)JXG.Board#boundingBox

[../symbols/JXG.Board.html#maxBoundingBox](../symbols/JXG.Board.html#maxBoundingBox)JXG.Board#maxBoundingBox

[../symbols/JXG.Board.html#setBoundingBox](../symbols/JXG.Board.html#setBoundingBox)JXG.Board#setBoundingBox

Default Value:

false

{Object}
**keyboard**

Control using the keyboard to change the construction.

-  enabled: true / false

-  dx: horizontal shift amount per key press

-  dy: vertical shift amount per key press

-  panShift: zoom if shift key is pressed

-  panCtrl: zoom if ctrl key is pressed

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

var board = JXG.JSXGraph.initBoard("jxgbox", {boundingbox: [-5,5,5,-5],
axis: true,
showCopyright:true,
showNavigation:true,
keyboard: {
enabled: true,
dy: 30,
panShift: true,
panCtrl: false
}
});

```

```

See:

[../symbols/JXG.Board.html#keyDownListener](../symbols/JXG.Board.html#keyDownListener)JXG.Board#keyDownListener

[../symbols/JXG.Board.html#keyFocusInListener](../symbols/JXG.Board.html#keyFocusInListener)JXG.Board#keyFocusInListener

[../symbols/JXG.Board.html#keyFocusOutListener](../symbols/JXG.Board.html#keyFocusOutListener)JXG.Board#keyFocusOutListener

Default Value:

{enabled: true, dx: 10, dy:10, panShift: true, panCtrl: false}

{Object}
**logging**

If enabled, user activities are logged in array "board.userLog".

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

var board = JXG.JSXGraph.initBoard(BOARDID,
{
boundingbox: [-8, 8, 8,-8],
axis: true,
logging: {enabled: true},
showcopyright: false,
shownavigation: false
});
var A = board.create('point', [-4, 0], { name: 'A' });
var B = board.create('point', [1, 2], { name: 'B' });
var showUserLog = function() {
var txt = '';

for (let i = 0; i

[../symbols/JXG.Board.html#userLog](../symbols/JXG.Board.html#userLog)JXG.Board#userLog

Default Value:

{enabled: false}

{Array}
**maxBoundingBox**

Maximal bounding box of the visible area in user coordinates.
It is an array consisting of four values:
[x1, y1, x2, y2]

The bounding box of the canvas must be inside of this maximal
bounding box.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

var board = JXG.JSXGraph.initBoard('jxgbox', {
boundingBox: [-5, 5, 5, -5],
maxBoundingBox: [-8, 8, 8, -8],
pan: {enabled: true},
axis: true
});

```

```

See:

[../symbols/JXG.Board.html#boundingBox](../symbols/JXG.Board.html#boundingBox)JXG.Board#boundingBox

Default Value:

[-Infinity, Infinity, Infinity, -Infinity]

{Number}
**maxFrameRate**

Maximum frame rate of the board, i.e. maximum number of updates per second
triggered by move events.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

Default Value:

40

{Number}
**maxNameLength**

Maximum number of digits in automatic label generation.
For example, if set to 1 automatic point labels end at "Z".
If set to 2, point labels end at "ZZ".

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/JXG.Board.html#generateName](../symbols/JXG.Board.html#generateName)JXG.Board#generateName

Default Value:

1

{String}
**minimizeReflow**

Change redraw strategy in SVG rendering engine.

This optimization seems to be **obsolete** in newer browsers (from 2021 on, at least)
and even slow down the constructions. Therefore, the default is set to 'none' since v1.2.4.

If set to 'svg', before every redrawing of the JSXGraph construction
the SVG sub-tree of the DOM tree is taken out of the DOM.

If set to 'all', before every redrawing of the JSXGraph construction the
complete DOM tree is taken out of the DOM.
If set to 'none' the redrawing is done in-place.

Using 'svg' or 'all' speeds up the update process considerably. The risk
is that if there is an exception, only a white div or window is left.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

Default Value:

'none'

{Object}
**moveTarget**

Element which listens to move events of the pointing device.
This allows to drag elements of a JSXGraph construction outside of the board.
Especially, on mobile devices this enhances the user experience.
However, it is recommended to allow dragging outside of the JSXGraph board only
in certain constructions where users may not "loose" points outside of the board.
In such a case, points may become unreachable.

A situation where dragging outside of the board is uncritical is for example if
only sliders are used to interact with the construction.

Possible values for this attributes are:

-  an element specified by document.getElementById('some id');

-  null: to use the JSXGraph container div element

-  document

Since the introduction of this attribute "moveTarget", the value "document" has become sort of
default on touch devices like smartphones. However, it is no longer the case that the document listens to
move events, but there is the new feature "setPointerCapture", which is also implicitly enabled on certain devices.
In future versions, JSXGraph may adopt this new standard and distinguish only two cases:

- null: no pointerCapture

- document: use pointerCapture

This attribute is immutable.
It can be changed as follows:
HTML node or document

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

board.setAttribute({moveTarget: null});
board.removeEventHandlers();
board.addEventHandlers();
```

var board = JXG.JSXGraph.initBoard('jxgbox', {
boundingbox: [-5,5,5,-5],
axis: true,
moveTarget: document
});

```

```

Default Value:

null

{Number}
**offsetX**

A number that will be added to the absolute position of the board used in mouse coordinate
calculations in [../symbols/JXG.Board.html#getCoordsTopLeftCorner](../symbols/JXG.Board.html#getCoordsTopLeftCorner)JXG.Board#getCoordsTopLeftCorner.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/JXG.Board.html#offsetY](../symbols/JXG.Board.html#offsetY)JXG.Board#offsetY

Default Value:

0

{Number}
**offsetY**

A number that will be added to the absolute position of the board used in mouse coordinate
calculations in [../symbols/JXG.Board.html#getCoordsTopLeftCorner](../symbols/JXG.Board.html#getCoordsTopLeftCorner)JXG.Board#getCoordsTopLeftCorner.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/JXG.Board.html#offsetX](../symbols/JXG.Board.html#offsetX)JXG.Board#offsetX

Default Value:

0

{Object}
**pan**

Control the possibilities for panning interaction (i.e. moving the origin).

Possible sub-attributes with default values are:

pan: {
enabled: true   // Allow panning
needTwoFingers: false, // panning is done with two fingers on touch devices
needShift: true, // mouse panning needs pressing of the shift key
}

```

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/JXG.Board.html#browserPan](../symbols/JXG.Board.html#browserPan)JXG.Board#browserPan

<static>

{Boolean}
JXG.Board.**registerEvents**

Allow user interaction by registering pointer events (including mouse and
touch events), fullscreen, keyboard, resize, and zoom events.
The latter events are essentially mouse wheel events.
Decide if JSXGraph listens to these events.

Using a Boolean value turns on all events (or not), supplying an object of
the form

{
fullscreen: true / false,
keyboard: true / false,
pointer: true / false,
resize: true / false,
wheel: true / false
}

```

activates individual event handlers. If an event is NOT given,
it will be activated.

This attribute is immutable. Please use
[../symbols/JXG.Board.html#addEventHandlers](../symbols/JXG.Board.html#addEventHandlers)JXG.Board#addEventHandlers() and
[../symbols/JXG.Board.html#removeEventHandlers](../symbols/JXG.Board.html#removeEventHandlers)JXG.Board#removeEventHandlers() directly.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/JXG.Board.html#keyboard](../symbols/JXG.Board.html#keyboard)JXG.Board#keyboard

JXG.Board.registerResizeEvent

JXG.Board.registerFullscreenEvent

Default Value:

true

{String}
**renderer**

Default rendering engine. Possible values are 'svg', 'canvas', 'vml', 'no', or 'auto'.
If the rendering engine is not available JSXGraph tries to detect a different engine.

In case of 'canvas' it is advisable to call 'board.update()' after all elements have been
constructed. This ensures that all elements are drawn with their intended visual appearance.

This attribute is immutable.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

Default Value:

'auto'

{Object}
**resize**

Control if JSXGraph reacts to resizing of the JSXGraph container element
by the user / browser.
The attribute "throttle" determines the minimal time in msec between to
resize calls.

**Attention:** if the JSXGraph container has no CSS property like width or height and max-width or max-height set, but
has a property like box-sizing:content-box, then the interplay between CSS and the resize attribute may result in an
infinite loop with ever increasing JSXGraph container.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

var board = JXG.JSXGraph.initBoard('jxgbox', {
boundingbox: [-5,5,5,-5],
keepAspectRatio: true,
axis: true,
resize: {enabled: true, throttle: 200}
});

```

```

See:

[../symbols/JXG.Board.html#startResizeObserver](../symbols/JXG.Board.html#startResizeObserver)JXG.Board#startResizeObserver

[../symbols/JXG.Board.html#resizeListener](../symbols/JXG.Board.html#resizeListener)JXG.Board#resizeListener

Default Value:

{enabled: true, throttle: 10}

{Object}
**screenshot**

Attributes to control the screenshot function.
The following attributes can be set:

- scale: scaling factor (default=1.0)

- type: format of the screenshot image. Default: png

- symbol: Unicode symbol which is shown in the navigation bar. Default: '\u2318'

- css: CSS rules to format the div element containing the screen shot image

- cssButton: CSS rules to format the close button of the div element containing the screen shot image

The screenshot will fail if the board contains text elements or foreign objects
containing SVG again.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

{Object}
**selection**

Control the possibilities for a selection rectangle.
Starting a selection event triggers the "startselecting" event.
When the mouse pointer is released, the "stopselecting" event is fired.
The "stopselecting" event is supplied by the user.

So far it works in SVG renderer only.

Possible sub-attributes with default values are:

selection: {
enabled: false,
name: 'selectionPolygon',
needShift: false,  // mouse selection needs pressing of the shift key
needCtrl: true,    // mouse selection needs pressing of the shift key
fillColor: '#ffff00'
}

```

Board events triggered by selection manipulation:
'startselecting', 'stopselecting', 'mousestartselecting', 'mousestopselecting',
'pointerstartselecting', 'pointerstopselecting', 'touchstartselecting', 'touchstopselecting'.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

board.on('stopselecting', function(){
var box = board.stopSelectionMode(),
// bbox has the coordinates of the selectionr rectangle.
// Attention: box[i].usrCoords have the form [1, x, y], i.e.
// are homogeneous coordinates.
bbox = box[0].usrCoords.slice(1).concat(box[1].usrCoords.slice(1));
// Set a new bounding box
board.setBoundingBox(bbox, false);
});
```

See:

[../symbols/JXG.Board.html#startSelectionMode](../symbols/JXG.Board.html#startSelectionMode)JXG.Board#startSelectionMode

[../symbols/JXG.Board.html#stopSelectionMode](../symbols/JXG.Board.html#stopSelectionMode)JXG.Board#stopSelectionMode

{Boolean}
**showClearTraces**

Show a button which allows to clear all traces of a board.
This button can be accessed by JavaScript or CSS with
the ID "{board_id}_navigation_button_cleartraces" or by the CSS classes
JXG_navigation_button" or
JXG_navigation_button_cleartraces".

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/JXG.AbstractRenderer.html#drawNavigationBar](../symbols/JXG.AbstractRenderer.html#drawNavigationBar)JXG.AbstractRenderer#drawNavigationBar

Default Value:

false

{Boolean}
**showCopyright**

Show copyright string and logo in the top left corner of the board.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/JXG.Board.html#showLogo](../symbols/JXG.Board.html#showLogo)JXG.Board#showLogo

Default Value:

true

{Boolean}
**showFullscreen**

Show a button in the navigation bar to start fullscreen mode.
This button can be accessed by JavaScript or CSS with
the ID "{board_id}_navigation_button_fullscreen" or by the CSS classes
JXG_navigation_button" or
JXG_navigation_button_fullscreen".

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/JXG.Board.html#fullscreen](../symbols/JXG.Board.html#fullscreen)JXG.Board#fullscreen

[../symbols/JXG.AbstractRenderer.html#drawNavigationBar](../symbols/JXG.AbstractRenderer.html#drawNavigationBar)JXG.AbstractRenderer#drawNavigationBar

[../symbols/JXG.AbstractRenderer.html#drawNavigationBar](../symbols/JXG.AbstractRenderer.html#drawNavigationBar)JXG.AbstractRenderer#drawNavigationBar

Default Value:

false

{Boolean}
**showInfobox**

If true, the infobox is shown on mouse/pen over for all points
which have set their attribute showInfobox to 'inherit'.
If a point has set its attribute showInfobox to false or true,
that value will have priority over this value.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/Point.html#showInfobox](../symbols/Point.html#showInfobox)Point#showInfobox

Default Value:

true

{Boolean}
**showLogo**

Show JSXGraph logo in the top left corner of the board anyhow
even if [../symbols/JXG.Board.html#showCopyright](../symbols/JXG.Board.html#showCopyright)JXG.Board#showCopyright is false.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/JXG.Board.html#showCopyright](../symbols/JXG.Board.html#showCopyright)JXG.Board#showCopyright

Default Value:

false

{Boolean}
**showNavigation**

Display of navigation arrows and zoom buttons in the navigation bar.

The navigation bar has the
the ID "{board_id}_navigation" and the CSS class
JXG_navigation".
The individual buttons can be accessed by JavaScript or CSS with
the ID "{board_id}_navigation_button_{type}" or by the CSS classes
JXG_navigation_button" or
JXG_navigation_button_{type}", where {type}
is one of left, right, or up, down,
in, 100, or out,
fullscreen, screenshot, cleartraces, reload.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/JXG.AbstractRenderer.html#drawNavigationBar](../symbols/JXG.AbstractRenderer.html#drawNavigationBar)JXG.AbstractRenderer#drawNavigationBar

Default Value:

true

{Boolean}
**showReload**

Show a button in the navigation bar to force reload of a construction.
Works only with the JessieCode tag.
This button can be accessed by JavaScript or CSS with
the ID "{board_id}_navigation_button_reload" or by the CSS classes
JXG_navigation_button" or
JXG_navigation_button_reload".

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/JXG.AbstractRenderer.html#drawNavigationBar](../symbols/JXG.AbstractRenderer.html#drawNavigationBar)JXG.AbstractRenderer#drawNavigationBar

Default Value:

false

{Boolean}
**showScreenshot**

Show a button in the navigation bar to enable screenshots.
This button can be accessed by JavaScript or CSS with
the ID "{board_id}_navigation_button_screenshot" or by the CSS classes
JXG_navigation_button" or
JXG_navigation_button_screenshot".

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/JXG.AbstractRenderer.html#drawNavigationBar](../symbols/JXG.AbstractRenderer.html#drawNavigationBar)JXG.AbstractRenderer#drawNavigationBar

Default Value:

false

{Boolean}
**showZoom**

Display of zoom buttons in the navigation bar. To show zoom buttons, additionally
showNavigation has to be set to true.

The individual buttons can be accessed by JavaScript or CSS with
the ID "{board_id}_navigation_button_{type}" or by the CSS classes
JXG_navigation_button" or
JXG_navigation_button_{type}", where {type}
is in, 100, or out.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/JXG.AbstractRenderer.html#drawNavigationBar](../symbols/JXG.AbstractRenderer.html#drawNavigationBar)JXG.AbstractRenderer#drawNavigationBar

Default Value:

true

{Boolean}
**takeFirst**

If true the first element of the set JXG.board.objects having hasPoint==true is taken as drag element.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

Default Value:

false

{Boolean}
**takeSizeFromFile**

If true, when read from a file or string - the size of the div can be changed by the construction text.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

Default Value:

false

{String}
**theme**

Set a visual theme for a board. At the moment this attribute is immutable.
Available themes are

-  'default'

-  'mono_thin': a black / white theme using thin strokes. Restricted to 2D.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

const board = JXG.JSXGraph.initBoard('jxgbox', {
boundingbox: [-5, 5, 5, -5], axis: true,
theme: 'mono_thin'
});

var a = board.create('slider', [[1, 4], [3, 4], [-10, 1, 10]]);
var p1 = board.create('point', [1, 2]);
var ci1 = board.create('circle', [p1, 0.7]);
var cu = board.create('functiongraph', ['x^2']);
var l1 = board.create('line', [2, 3, -1]);
var l2 = board.create('line', [-5, -3, -1], { dash: 2 });
var i1 = board.create('intersection', [l1, l2]);
var pol = board.create('polygon', [[1, 0], [4, 0], [3.5, 1]]);
var an = board.create('angle', [pol.vertices[1], pol.vertices[0], pol.vertices[2]]);
var se = board.create('sector', [pol.vertices[1], pol.vertices[2], pol.vertices[0]]);
var ci1 = board.create('circle', [[-3, -3], 0.7], { center: { visible: true } });

```

```

Default Value:

'default'

{String}
**title**

Title string for the board.
Primarily used in an invisible text element for assistive technologies.
The title is implemented with the attribute 'aria-label' in the JSXGraph container.

Content should be accessible to all users, not just to those with
screen readers.  Consider instead adding a text element with the title and add the attribute
**aria:{enable:true,label:"Your Title"}**

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

Default Value:

''

{Object}
**zoom**

Control the possibilities for zoom interaction.

Possible sub-attributes with default values are:

zoom: {
enabled: true,  // turns off zooming completely, if set to false.
factorX: 1.25,  // horizontal zoom factor (multiplied to [../symbols/JXG.Board.html#zoomX](../symbols/JXG.Board.html#zoomX)JXG.Board#zoomX)
factorY: 1.25,  // vertical zoom factor (multiplied to [../symbols/JXG.Board.html#zoomY](../symbols/JXG.Board.html#zoomY)JXG.Board#zoomY)
wheel: true,    // allow zooming by mouse wheel
needShift: true,  // mouse wheel zooming needs pressing of the shift key
min: 0.001,       // minimal values of [../symbols/JXG.Board.html#zoomX](../symbols/JXG.Board.html#zoomX)JXG.Board#zoomX and [../symbols/JXG.Board.html#zoomY](../symbols/JXG.Board.html#zoomY)JXG.Board#zoomY, limits zoomOut
max: 1000.0,      // maximal values of [../symbols/JXG.Board.html#zoomX](../symbols/JXG.Board.html#zoomX)JXG.Board#zoomX and [../symbols/JXG.Board.html#zoomY](../symbols/JXG.Board.html#zoomY)JXG.Board#zoomY, limits zoomIn
center: 'auto',   // 'auto': the center of zoom is at the position of the mouse or at the midpoint of two fingers
// 'board': the center of zoom is at the board's center
pinch: true,      // pinch-to-zoom gesture for proportional zoom
pinchHorizontal: true, // Horizontal pinch-to-zoom zooms horizontal axis. Only available if keepaspectratio:false
pinchVertical: true,   // Vertical pinch-to-zoom zooms vertical axis only. Only available if keepaspectratio:false
pinchSensitivity: 7    // Sensitivity (in degrees) for recognizing horizontal or vertical pinch-to-zoom gestures.
}

```

If the zoom buttons are visible, zooming by clicking the buttons is still possible, regardless of zoom.enabled:true/false.
If this should be prevented, set showZoom:false.

Deprecated: zoom.eps which is superseded by zoom.min

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/JXG.Board.html#showZoom](../symbols/JXG.Board.html#showZoom)JXG.Board#showZoom

Default Value:

See above

{Number}
**zoomX**

Zoom factor in horizontal direction.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/JXG.Board.html#zoomY](../symbols/JXG.Board.html#zoomY)JXG.Board#zoomY

Default Value:

1.0

{Number}
**zoomY**

Zoom factor in vertical direction.

*Defined in: * [../symbols/src/src_options.js.html](../symbols/src/src_options.js.html)options.js.

See:

[../symbols/JXG.Board.html#zoomX](../symbols/JXG.Board.html#zoomX)JXG.Board#zoomX

Default Value:

1.0

Field Detail

<private>

{Array}
**_board_touches**

Keeps a list of pointer devices which are currently touching the screen.

<private>

{Boolean}
**_change3DView**

A flag which tells us if the update is triggered by a change of the
3D view. In that case we only have to update the projection of
the 3D elements and can avoid a full board update.

Default Value:

false

<private>

{Array}
**_drag_offset**

Offset for large coords elements like images

Default Value:

[0, 0]

<private>

{String}
**_inputDevice**

Stores the input device used in the last down or move event.

Default Value:

'mouse'

<private>

{Boolean}
**_isResizing**

A flag which tells us if a resize is in process

See:

[../symbols/JXG.Board.html#resizeListener](../symbols/JXG.Board.html#resizeListener)JXG.Board#resizeListener

Default Value:

false

<private>

{Boolean}
**_isScrolling**

A flag which tells us if the user is scrolling the viewport

See:

[../symbols/JXG.Board.html#scrollListener](../symbols/JXG.Board.html#scrollListener)JXG.Board#scrollListener

Default Value:

false

**addEvent**

Alias of JXG.Board.on.

{Object}
**animationObjects**

Stores all the objects that are currently running an animation.

{Object}
**attr**

Board attributes

<constant>

{Number}
**BOARD_MODE_DRAG**

Board is in drag mode, objects aren't highlighted on mouse over and the object referenced in
[../symbols/JXG.Board.html#mouse](../symbols/JXG.Board.html#mouse)JXG.Board#mouse is updated on mouse movement.

<constant>

{Number}
**BOARD_MODE_MOVE_ORIGIN**

In this mode a mouse move changes the origin's screen coordinates.

<constant>

{Number}
**BOARD_MODE_NONE**

Board is in no special mode, objects are highlighted on mouse over and objects may be
clicked to start drag&drop.

<constant>

{Number}
**BOARD_MODE_ZOOM**

Update is made with high quality, e.g. graphs are evaluated at much more points.

See:

[../symbols/JXG.Board.html#updateQuality](../symbols/JXG.Board.html#updateQuality)JXG.Board#updateQuality

<constant>

{Number}
**BOARD_QUALITY_HIGH**

Update is made with high quality, e.g. graphs are evaluated at much more points.

See:

[../symbols/JXG.Board.html#updateQuality](../symbols/JXG.Board.html#updateQuality)JXG.Board#updateQuality

<constant>

{Number}
**BOARD_QUALITY_LOW**

Update is made with low quality, e.g. graphs are evaluated at a lesser amount of points.

See:

[../symbols/JXG.Board.html#updateQuality](../symbols/JXG.Board.html#updateQuality)JXG.Board#updateQuality

<private>

{Number}
**canvasHeight**

Canvas Height

<private>

{Number}
**canvasWidth**

Canvas width.

{String}
**container**

The html-id of the html element containing the board.

{Object}
**containerObj**

Pointer to the html element containing the board.

{Array}
**cPos**

Cached result of getCoordsTopLeftCorner for touch/mouseMove-Events to save some DOM operations.

**currentCBDef**

The current color blindness deficiency is stored in this property. If color blindness is not emulated
at the moment, it's value is 'none'.

{Array}
**dependentBoards**

An array containing all other boards that are updated after this board has been updated.

See:

[../symbols/JXG.Board.html#addChild](../symbols/JXG.Board.html#addChild)JXG.Board#addChild

[../symbols/JXG.Board.html#removeChild](../symbols/JXG.Board.html#removeChild)JXG.Board#removeChild

{Number}
**dimension**

Dimension of the board.

Default Value:

2

{Array}
**downObjects**

Collects all elements that triggered a mouse down event.

{Number}
**drag_dx**

The distance from the mouse to the dragged object in x direction when the user clicked the mouse button.

See:

[../symbols/JXG.Board.html#drag_dy](../symbols/JXG.Board.html#drag_dy)JXG.Board#drag_dy

{Number}
**drag_dy**

The distance from the mouse to the dragged object in y direction when the user clicked the mouse button.

See:

[../symbols/JXG.Board.html#drag_dx](../symbols/JXG.Board.html#drag_dx)JXG.Board#drag_dx

{Array}
**drag_position**

The last position where a drag event has been fired.

See:

[../symbols/JXG.Board.html#moveObject](../symbols/JXG.Board.html#moveObject)JXG.Board#moveObject

{Object}
**elementsByName**

An associative array / dictionary to store the objects of the board by name. The name of the object is the key and value is a reference to the object.

{Array}
**focusObjects**

Collects all elements that have keyboard focus. Should be either one or no element.
Elements are stored with their id.

{Boolean}
**geonextCompatibilityMode**

If GEONExT constructions are displayed, then this property should be set to true.
At the moment there should be no difference. But this may change.
This is set in JXG.GeonextReader.readGeonext.

See:

JXG.GeonextReader.readGeonext

Default Value:

false

<private>

{Array}
**grids**

Grids keeps track of all grids attached to this board.

{Object}
**groups**

An associative array containing all groups belonging to the board. Key is the id of the group and value is a reference to the object.

{Boolean}
**hasMouseHandlers**

A flag which tells if the board registers mouse events.

Default Value:

false

{Boolean}
**hasMouseUp**

A flag which tells if the board the JXG.Board#mouseUpListener is currently registered.

Default Value:

false

{Boolean}
**hasPointerHandlers**

A flag which stores if the board registered pointer events.

Default Value:

false

{Boolean}
**hasPointerUp**

A flag which tells us if the board has a pointerUp event registered at the moment.

Default Value:

false

{Boolean}
**hasTouchEnd**

A flag which tells if the board the JXG.Board#touchEndListener is currently registered.

Default Value:

false

{Boolean}
**hasTouchHandlers**

A flag which tells if the board registers touch events.

Default Value:

false

{Boolean}
**hasWheelHandlers**

A flag which stores if the board registered zoom events, i.e. mouse wheel scroll events.

Default Value:

false

{Object}
**highlightedObjects**

An associative array containing all highlighted elements belonging to the board.

{String}
**id**

ID of the board

{Boolean}
**inUpdate**

During the update process this is set to false to prevent an endless loop.

Default Value:

false

{Boolean}
**isSelecting**

A flag which tells us if the user is selecting

Default Value:

false

{Boolean}
**isSuspendedRedraw**

If true updates are skipped.

<private>

{Boolean}
**keepaspectratio**

Keep aspect ratio if bounding box is set and the width/height ratio differs from the
width/height ratio of the canvas.

{Number}
**mode**

The board mode the board is currently in. Possible values are

- JXG.Board.BOARD_MODE_NONE

- JXG.Board.BOARD_MODE_DRAG

- JXG.Board.BOARD_MODE_MOVE_ORIGIN

{[../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement}
**mouse**

References to the object that is dragged with the mouse on the board.

See:

[../symbols/JXG.Board.html#touches](../symbols/JXG.Board.html#touches)JXG.Board#touches

{Boolean}
**needsFullUpdate**

Full updates are needed after zoom and axis translates. This saves some time during an update.

Default Value:

false

{Number}
**numObjects**

Number of objects ever created on this board. This includes every object, even invisible and deleted ones.

{Object}
**objects**

An associative array containing all geometric objects belonging to the board. Key is the id of the object and value is a reference to the object.

{Array}
**objectsList**

An array containing all geometric objects on the board in the order of construction.

{[../symbols/JXG.Options.html](../symbols/JXG.Options.html)JXG.Options}
**options**

Copy of the default options

<private>

{Object}
**origin**

Coordinates of the boards origin. This a object with the two properties
usrCoords and scrCoords. usrCoords always equals [1, 0, 0] and scrCoords
stores the boards origin in homogeneous screen coordinates.

{Number}
**positionAccessLast**

Contains the last time (epoch, msec) since the last getCoordsTopLeftCorner call which was not thrown away.

{Boolean}
**reducedUpdate**

If reducedUpdate is set to true then only the dragged element and few (e.g. 2) following
elements are updated during mouse move. On mouse up the whole construction is
updated. This enables us to be fast even on very slow devices.

Default Value:

false

**removeEvent**

Alias of JXG.Board.off.

{Array}
**resizeHandlers**

Array containing the events related to resizing that have event listeners.

Default Value:

[]

{Array}
**selectingBox**

A bounding box for the selection

Default Value:

[ [0,0], [0,0] ]

{Boolean}
**selectingMode**

A flag which tells us if the board is in the selecting mode

Default Value:

false

{Array}
**touches**

Keeps track on touched elements, like [../symbols/JXG.Board.html#mouse](../symbols/JXG.Board.html#mouse)JXG.Board#mouse does for mouse events.

See:

[../symbols/JXG.Board.html#mouse](../symbols/JXG.Board.html#mouse)JXG.Board#mouse

{Number}
**touchMoveLast**

Contains the last time (epoch, msec) since the last touchMove event which was not thrown away or since
touchStart because Android's Webkit browser fires too much of them.

{Number}
**touchMoveLastId**

Contains the pointerId of the last touchMove event which was not thrown away or since
touchStart because Android's Webkit browser fires too much of them.

<private>

{Number}
**unitX**

The number of pixels which represent one unit in user-coordinates in x direction.

<private>

{Number}
**unitY**

The number of pixels which represent one unit in user-coordinates in y direction.

{Number}
**updateQuality**

The update quality of the board. In most cases this is set to [../symbols/JXG.Board.html#BOARD_QUALITY_HIGH](../symbols/JXG.Board.html#BOARD_QUALITY_HIGH)JXG.Board#BOARD_QUALITY_HIGH.
If [../symbols/JXG.Board.html#mode](../symbols/JXG.Board.html#mode)JXG.Board#mode equals [../symbols/JXG.Board.html#BOARD_MODE_DRAG](../symbols/JXG.Board.html#BOARD_MODE_DRAG)JXG.Board#BOARD_MODE_DRAG this is set to
[../symbols/JXG.Board.html#BOARD_QUALITY_LOW](../symbols/JXG.Board.html#BOARD_QUALITY_LOW)JXG.Board#BOARD_QUALITY_LOW to speed up the update process by e.g. reducing the number of
evaluation points when plotting functions. Possible values are

- BOARD_QUALITY_LOW

- BOARD_QUALITY_HIGH

See:

[../symbols/JXG.Board.html#mode](../symbols/JXG.Board.html#mode)JXG.Board#mode

{Array}
**userLog**

Array to log user activity.
Entries are objects of the form '{type, id, start, end}' notifying
the start time as well as the last time of a single event of type 'type'
on a JSXGraph element of id 'id'.

'start' and 'end' contain the amount of milliseconds elapsed between 1 January 1970 00:00:00 UTC
and the time the event happened.

For the time being (i.e. v1.5.0) the only supported type is 'drag'.

{String}
**xmlString**

A string containing the XML text of the construction.
This is set in [../symbols/JXG.FileReader.html#.parseString](../symbols/JXG.FileReader.html#.parseString)JXG.FileReader.parseString.
Only useful if a construction is read from a GEONExT-, Intergeo-, Geogebra-, or Cinderella-File.

Method Detail

<private>

{Object}
**_createSelectionPolygon**(attr)

Create the internal selection polygon, which will be available as board.selectionPolygon.

Parameters:

{Object} **attr**

board attributes, e.g. the subobject board.attr.

Returns:

{Object} pointer to the board to enable chaining.

<private>

{String}
**_getPointerInputDevice**(evt)

Determine which input device is used for this action.
Possible devices are 'touch', 'pen' and 'mouse'.
This affects the precision and certain events.
In case of no browser, 'mouse' is used.

Parameters:

{Event} **evt**

The browsers event object.

Returns:

{String} 'mouse', 'pen', or 'touch'

See:

[../symbols/JXG.Board.html#pointerDownListener](../symbols/JXG.Board.html#pointerDownListener)JXG.Board#pointerDownListener

[../symbols/JXG.Board.html#pointerMoveListener](../symbols/JXG.Board.html#pointerMoveListener)JXG.Board#pointerMoveListener

[../symbols/JXG.Board.html#initMoveObject](../symbols/JXG.Board.html#initMoveObject)JXG.Board#initMoveObject

[../symbols/JXG.Board.html#moveObject](../symbols/JXG.Board.html#moveObject)JXG.Board#moveObject

<private>

**_handleClicks**(evt, evtArray)

Internal handling of click events for pointers and mouse.

Parameters:

{Event} **evt**

The browsers event object.

{Array} **evtArray**

list of event names

<private>

**_handleDblClicks**(evt, evtArray)

Internal handling of dblclick events for pointers and mouse.

Parameters:

{Event} **evt**

The browsers event object.

{Array} **evtArray**

list of event names

<private>

{Boolean}
**_isPointerRegistered**(evt)

Check if pointer event is already registered in [../symbols/JXG.Board.html#_board_touches](../symbols/JXG.Board.html#_board_touches)JXG.Board#_board_touches.

Parameters:

{Object} **evt**

Event object

Returns:

{Boolean} true if down event has already been sent.

<private>

{Boolean}
**_isRequiredKeyPressed**(evt, action)

Test if the required key combination is pressed for wheel zoom, move origin and
selection

Parameters:

{Object} **evt**

Mouse or pen event

{String} **action**

String containing the action: 'zoom', 'pan', 'selection'.
Corresponds to the attribute subobject.

Returns:

{Boolean} true or false.

<private>

**_moveSelecting**(pos)

Update the selection rectangle during a move event.

Parameters:

{Array} **pos**

Screen coordiates of the move event

<private>

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board}
**_pointerClearTouches**(pId)

Remove all registered fingers from [../symbols/JXG.Board.html#_board_touches](../symbols/JXG.Board.html#_board_touches)JXG.Board#_board_touches.
This might be necessary if too many fingers have been registered.

Parameters:

**pId**

Returns:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board} Reference to the board

<private>

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board}
**_pointerRemoveTouches**(evt)

Deregisters a pointer event in [../symbols/JXG.Board.html#_board_touches](../symbols/JXG.Board.html#_board_touches)JXG.Board#_board_touches.
It happens if a finger has been lifted from the screen.

Parameters:

{Object} **evt**

Event object

Returns:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board} Reference to the board

<private>

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board}
**_pointerStorePosition**(evt)

Store the position of a pointer event.
If not yet done, registers a pointer event in [../symbols/JXG.Board.html#_board_touches](../symbols/JXG.Board.html#_board_touches)JXG.Board#_board_touches.
Allows to follow the path of that finger on the screen.
Only two simultaneous touches are supported.

Parameters:

{Object} **evt**

Event object

Returns:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board} Reference to the board

<private>

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board}
**_removeObj**(object, saveMethod)

Inner, recursive method of removeObject.

Parameters:

{[../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement|Array} **object**

The object to remove or array of objects to be removed.
The element(s) is/are given by name, id or a reference.

{Boolean} **saveMethod**
*Optional, Default: false*

If saveMethod=true, the algorithm runs through all elements
and tests if the element to be deleted is a child element. If this is the case, it will be
removed from the list of child elements. If saveMethod=false (default), the element
is removed from the lists of child elements of all its ancestors.
The latter should be much faster.

Returns:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board} Reference to the board

<private>

**_set**(key, value)

Sets the value of attribute key to value.

Parameters:

{String} **key**

The attribute's name.

**value**

The new value

<private>

**_setSelectionPolygonFromBox**()

Update the Selection rectangle.

<private>

**_startSelecting**(pos)

Start the selection of a region.

Parameters:

{Array} **pos**

Screen coordiates of the upper left corner of the
selection rectangle.

<private>

**_stopSelecting**(evt)

Update the selection rectangle during an up event. Stop selection.

Parameters:

{Object} **evt**

Event object

<private>

**_testForSelection**(evt)

Test if a down event should start a selection. Test if the
required keys are pressed. If yes, JXG.Board.startSelectionMode is called.

Parameters:

{Object} **evt**

Event object

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board}
**addAnimation**(element)

Adds an animation. Animations are controlled by the boards, so the boards need to be aware of the
animated elements. This function tells the board about new elements to animate.

Parameters:

{[../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement} **element**

The element which is to be animated.

Returns:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board} Reference to the board

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board}
**addChild**(board)

Adds a dependent board to this board.

Parameters:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board} **board**

A reference to board which will be updated after an update of this board occurred.

Returns:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board} Reference to the board

**addConditions**(str)

Add conditional updates to the elements.

Parameters:

{String} **str**

String containing conditional update in geonext syntax

**addEventHandlers**()

Add all possible event handlers to the board object
that move objects, i.e. mouse, pointer and touch events.

**addFullscreenEventHandlers**()

Add fullscreen events which update the CSS transformation matrix to correct
the mouse/touch/pointer positions in case of CSS transformations.

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board}
**addGrid**()

Adds a grid to the board according to the settings given in board.options.

Returns:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board} Reference to the board.

{Number}
**addHook**(hook, m, context)

Please use JXG.Board.on instead.

Parameters:

{Function} **hook**

A function to be called by the board after an update occurred.

{String} **m**
*Optional, Default: 'update'*

When the hook is to be called. Possible values are *mouseup*, *mousedown* and *update*.

{Object} **context**
*Optional, Default: board*

Determines the execution context the hook is called. This parameter is optional, default is the
board object the hook is attached to.

Returns:

{Number} Id of the hook, required to remove the hook from the board.

**addKeyboardEventHandlers**()

Register keyboard event handlers.

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board}
**addLogEntry**(type, obj, pos)

Add user activity to the array 'board.userLog'.

Parameters:

{String} **type**

Event type, e.g. 'drag'

{Object} **obj**

JSXGraph element object

**pos**

Returns:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board} Reference to the board

See:

[../symbols/JXG.Board.html#userLog](../symbols/JXG.Board.html#userLog)JXG.Board#userLog

**addMouseEventHandlers**()

Registers mouse move, down and wheel event handlers.

**addPointerEventHandlers**()

Registers pointer event handlers.

**addResizeEventHandlers**()

Add resize related event handlers

**addTouchEventHandlers**(appleGestures)

Register touch start and move and gesture start and change event handlers.

Parameters:

{Boolean} **appleGestures**

If set to false the gesturestart and gesturechange event handlers
will not be registered.

Since iOS 13, touch events were abandoned in favour of pointer events

**addWheelEventHandlers**()

Registers pointer event handlers.

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board}
**animate**()

General purpose animation function. This currently only supports moving points from one place to another. This
is faster than managing the animation per point, especially if there is more than one animated point at the same time.

Returns:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board} Reference to the board

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board}
**applyZoom**()

Apply update on all objects with the new zoom-factors. Clears all traces.

Returns:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board} Reference to the board.

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board}
**calculateSnapSizes**()

Calculates adequate snap sizes.

Returns:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board} Reference to the board.

<private>

{Boolean}
**checkFrameRate**(evt)

Returns false if the event has been triggered faster than the maximum frame rate.

Parameters:

{Event} **evt**

Event object given by the browser (unused)

Returns:

{Boolean} If the event has been triggered faster than the maximum frame rate, false is returned.

See:

[../symbols/JXG.Board.html#pointerMoveListener](../symbols/JXG.Board.html#pointerMoveListener)JXG.Board#pointerMoveListener

[../symbols/JXG.Board.html#touchMoveListener](../symbols/JXG.Board.html#touchMoveListener)JXG.Board#touchMoveListener

[../symbols/JXG.Board.html#mouseMoveListener](../symbols/JXG.Board.html#mouseMoveListener)JXG.Board#mouseMoveListener

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board}
**clearTraces**()

Delete the elements drawn as part of a trace of an element.

Returns:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board} Reference to the board

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board}
**clickDownArrow**()

Handler for click on down arrow in the navigation bar

Returns:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board} Reference to the board

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board}
**clickLeftArrow**()

Handler for click on left arrow in the navigation bar

Returns:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board} Reference to the board

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board}
**clickRightArrow**()

Handler for click on right arrow in the navigation bar

Returns:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board} Reference to the board

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board}
**clickUpArrow**()

Handler for click on up arrow in the navigation bar

Returns:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board} Reference to the board

{Object}
**create**(elementType, parents, attributes)

Creates a new geometric element of type elementType.

Parameters:

{String} **elementType**

Type of the element to be constructed given as a string e.g. 'point' or 'circle'.

{Array} **parents**

Array of parent elements needed to construct the element e.g. coordinates for a point or two
points to construct a line. This highly depends on the elementType that is constructed. See the corresponding JXG.create*
methods for a list of possible parameters.

{Object} **attributes**
*Optional*

An object containing the attributes to be set. This also depends on the elementType.
Common attributes are name, visible, strokeColor.

Returns:

{Object} Reference to the created element. This is usually a GeometryElement, but can be an array containing
two or more elements.

**createElement**()

Deprecated name for JXG.Board.create.

**createRoulette**(c1, c2, start_c1, stepsize, direction, time, pointlist)

Function to animate a curve rolling on another curve.

Parameters:

{[../symbols/Curve.html](../symbols/Curve.html)Curve} **c1**

JSXGraph curve building the floor where c2 rolls

{[../symbols/Curve.html](../symbols/Curve.html)Curve} **c2**

JSXGraph curve which rolls on c1.

{number} **start_c1**

The parameter t such that c1(t) touches c2. This is the start position of the
rolling process

{Number} **stepsize**

Increase in t in each step for the curve c1

{Number} **direction**

{Number} **time**

Delay time for setInterval()

{Array} **pointlist**

Array of points which are rolled in each step. This list should contain
all points which define c2 and gliders on c2.

Examples:

// Line which will be the floor to roll upon.
var line = board.create('curve', [function (t) { return t;}, function (t){ return 1;}], {strokeWidth:6});
// Center of the rolling circle
var C = board.create('point',[0,2],{name:'C'});
// Starting point of the rolling circle
var P = board.create('point',[0,1],{name:'P', trace:true});
// Circle defined as a curve. The circle 'starts' at P, i.e. circle(0) = P
var circle = board.create('curve',[
function (t){var d = P.Dist(C),
beta = JXG.Math.Geometry.rad([C.X()+1,C.Y()],C,P);
t += beta;
return C.X()+d*Math.cos(t);
},
function (t){var d = P.Dist(C),
beta = JXG.Math.Geometry.rad([C.X()+1,C.Y()],C,P);
t += beta;
return C.Y()+d*Math.sin(t);
},
0,2*Math.PI],
{strokeWidth:6, strokeColor:'green'});

// Point on circle
var B = board.create('glider',[0,2,circle],{name:'B', color:'blue',trace:false});
var roll = board.createRoulette(line, circle, 0, Math.PI/20, 1, 100, [C,P,B]);
roll.start() // Start the rolling, to be stopped by roll.stop()

```

```

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board}
**dehighlightAll**()

Remove highlighting of all elements.

Returns:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board} Reference to the board.

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board}
**displayInfobox**(val)

Set infobox visible / invisible.

It uses its property hiddenByParent to memorize its status.
In this way, many DOM access can be avoided.

Parameters:

{Boolean} **val**

true for visible, false for invisible

Returns:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board} Reference to the board.

See:

[../symbols/JXG.Board.html#updateInfobox](../symbols/JXG.Board.html#updateInfobox)JXG.Board#updateInfobox

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board}
**emulateColorblindness**(deficiency)

Initializes color blindness simulation.

Parameters:

{String} **deficiency**

Describes the color blindness deficiency which is simulated. Accepted values are 'protanopia', 'deuteranopia', and 'tritanopia'.

Returns:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board} Reference to the board

**finalizeAdding**(obj)

After construction of the object the visibility is set
and the label is constructed if necessary.

Parameters:

{Object} **obj**

The object to add.

**fullscreenListener**(evt)

If fullscreen mode is toggled, the possible CSS transformations
which are applied to the JSXGraph canvas have to be reread.
Otherwise the position of upper left corner is wrongly interpreted.

Parameters:

{Object} **evt**

fullscreen event object (unused)

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board}
**fullUpdate**()

Runs through all elements and calls their update() method and update the conditions.
This is necessary after zooming and changing the bounding box.

Returns:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board} Reference to the board

{String}
**generateId**()

Generates unique id for a board. The result is randomly generated and prefixed with 'jxgBoard'.

Returns:

{String} Unique id for a board.

{String}
**generateName**(object)

Generates an unique name for the given object. The result depends on the objects type, if the
object is a [../symbols/JXG.Point.html](../symbols/JXG.Point.html)JXG.Point, capital characters are used, if it is of type [../symbols/JXG.Line.html](../symbols/JXG.Line.html)JXG.Line
only lower case characters are used. If object is of type [../symbols/JXG.Polygon.html](../symbols/JXG.Polygon.html)JXG.Polygon, a bunch of lower
case characters prefixed with P_ are used. If object is of type [../symbols/JXG.Circle.html](../symbols/JXG.Circle.html)JXG.Circle the name is
generated using lower case characters. prefixed with k_ is used. In any other case, lower case
chars prefixed with s_ is used.

Parameters:

{Object} **object**

Reference of an JXG.GeometryElement that is to be named.

Returns:

{String} Unique name for the object.

{Boolean}
**gestureChangeListener**(evt)

Triggered on iOS/Safari while the user inputs a gesture (e.g. pinch) and is used to zoom into the board.
Works on iOS/Safari and Android.

Parameters:

{Event} **evt**

Browser event object

Returns:

{Boolean}

{Boolean}
**gestureStartListener**(evt)

Called by iOS/Safari as soon as the user starts a gesture. Works natively on iOS/Safari,
on Android we emulate it.

Parameters:

{Event} **evt**

Returns:

{Boolean}

{Array}
**getAllObjectsUnderMouse**(evt)

Collects all elements under current mouse position.

Parameters:

{Event} **evt**

Event object containing the mouse coordinates.

Returns:

{Array} Array of elements at the current mouse position.

See:

[../symbols/JXG.Board.html#getAllUnderMouse](../symbols/JXG.Board.html#getAllUnderMouse)JXG.Board#getAllUnderMouse

{Array}
**getAllUnderMouse**(evt)

Collects all elements under current mouse position plus current user coordinates of mouse cursor.

Parameters:

{Event} **evt**

Event object containing the mouse coordinates.

Returns:

{Array} Array of elements at the current mouse position plus current user coordinates of mouse.

See:

[../symbols/JXG.Board.html#getUsrCoordsOfMouse](../symbols/JXG.Board.html#getUsrCoordsOfMouse)JXG.Board#getUsrCoordsOfMouse

[../symbols/JXG.Board.html#getAllObjectsUnderMouse](../symbols/JXG.Board.html#getAllObjectsUnderMouse)JXG.Board#getAllObjectsUnderMouse

{Array}
**getBoundingBox**()

Get the bounding box of the board.

Returns:

{Array} bounding box [x1,y1,x2,y2] upper left corner, lower right corner

{Array}
**getCoordsTopLeftCorner**()

Calculates mouse coordinates relative to the boards container.

Returns:

{Array} Array of coordinates relative the boards container top left corner.

{Array}
**getMousePosition**(e, i)

Get the position of the pointing device in screen coordinates, relative to the upper left corner
of the host tag.

Parameters:

{Event} **e**

Event object given by the browser.

{Number} **i**
*Optional*

Only use in case of touch events. This determines which finger to use and should not be set
for mouseevents.

Returns:

{Array} Contains the mouse coordinates in screen coordinates, ready for [../symbols/JXG.Coords.html](../symbols/JXG.Coords.html)JXG.Coords

<private>

{Array}
**getScrCoordsOfMouse**(x, y)

Returns the input parameters in an array. This method looks pointless and it really is, but it had a purpose
once.

Parameters:

{Number} **x**

X coordinate in screen coordinates

{Number} **y**

Y coordinate in screen coordinates

Returns:

{Array} Coordinates [x, y] of the mouse in screen coordinates.

See:

[../symbols/JXG.Board.html#getUsrCoordsOfMouse](../symbols/JXG.Board.html#getUsrCoordsOfMouse)JXG.Board#getUsrCoordsOfMouse

{Array}
**getUsrCoordsOfMouse**(evt)

This method calculates the user coords of the current mouse coordinates.

Parameters:

{Event} **evt**

Event object containing the mouse coordinates.

Returns:

{Array} Coordinates [x, y] of the mouse in user coordinates.

See:

[../symbols/JXG.Board.html#getScrCoordsOfMouse](../symbols/JXG.Board.html#getScrCoordsOfMouse)JXG.Board#getScrCoordsOfMouse

[../symbols/JXG.Board.html#getAllUnderMouse](../symbols/JXG.Board.html#getAllUnderMouse)JXG.Board#getAllUnderMouse

Examples:

board.on('up', function (evt) {
var a = board.getUsrCoordsOfMouse(evt),
x = a[0],
y = a[1],
somePoint = board.create('point', [x,y], {name:'SomePoint',size:4});
// Shorter version:
//somePoint = board.create('point', a, {name:'SomePoint',size:4});
});

```

```

{Boolean}
**hasPoint**(x, y)

Checks if the given point is inside the boundingbox.

Parameters:

{Number|[../symbols/JXG.Coords.html](../symbols/JXG.Coords.html)JXG.Coords} **x**

User coordinate or [../symbols/JXG.Coords.html](../symbols/JXG.Coords.html)JXG.Coords object.

{Number} **y**
*Optional*

User coordinate. May be omitted in case x is a [../symbols/JXG.Coords.html](../symbols/JXG.Coords.html)JXG.Coords object.

Returns:

{Boolean}

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board}
**highlightCustomInfobox**(text, el)

Changes the text of the info box to what is provided via text.

Parameters:

{String} **text**

{[../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement} **el**
*Optional*

Returns:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board} Reference to the board.

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board}
**highlightInfobox**(x, y, el)

Changes the text of the info box to show the given coordinates.

Parameters:

{Number} **x**

{Number} **y**

{[../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement} **el**
*Optional*

The element the mouse is pointing at

Returns:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board} Reference to the board.

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board}
**initGeonextBoard**()

Initialize some objects which are contained in every GEONExT construction by default,
but are not contained in the gxt files.

Returns:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board} Reference to the board

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board}
**initInfobox**(attributes)

Initialize the info box object which is used to display
the coordinates of points near the mouse pointer,

Parameters:

**attributes**

Returns:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board} Reference to the board

{Array}
**initMoveObject**(x, y, evt, type)

Collects all elements below the current mouse pointer and fulfilling the following constraints:

- isDraggable

- visible

- not fixed

- not frozen

Parameters:

{Number} **x**

Current mouse/touch coordinates

{Number} **y**

current mouse/touch coordinates

{Object} **evt**

An event object

{String} **type**

What type of event? 'touch', 'mouse' or 'pen'.

Returns:

{Array} A list of geometric elements.

**initMoveOrigin**(x, y)

Initiate moving the origin. This is used in mouseDown and touchStart listeners.

Parameters:

{Number} **x**

Current mouse/touch coordinates

{Number} **y**

Current mouse/touch coordinates

**keyDownListener**(evt)

Allow moving of JSXGraph elements with arrow keys.
The selection of the element is done with the tab key. For this,
the attribute 'tabindex' of the element has to be set to some number (default=0).
tabindex corresponds to the HTML and SVG attribute of the same name.

Panning of the construction is done with arrow keys
if the pan key (shift or ctrl - depending on the board attributes) is pressed.

Zooming is triggered with the keys +, o, -, if
the pan key (shift or ctrl - depending on the board attributes) is pressed.

Keyboard control (move, pan, and zoom) is disabled if an HTML element of type input or textarea has received focus.

Parameters:

{Event} **evt**

The browser's event object

See:

[../symbols/JXG.Board.html#keyboard](../symbols/JXG.Board.html#keyboard)JXG.Board#keyboard

[../symbols/JXG.Board.html#keyFocusInListener](../symbols/JXG.Board.html#keyFocusInListener)JXG.Board#keyFocusInListener

[../symbols/JXG.Board.html#keyFocusOutListener](../symbols/JXG.Board.html#keyFocusOutListener)JXG.Board#keyFocusOutListener

**keyFocusInListener**(evt)

Event listener for SVG elements getting focus.
This is needed for highlighting when using keyboard control.
Only elements having the attribute 'tabindex' can receive focus.

Parameters:

{Event} **evt**

The browser's event object

See:

[../symbols/JXG.Board.html#keyFocusOutListener](../symbols/JXG.Board.html#keyFocusOutListener)JXG.Board#keyFocusOutListener

[../symbols/JXG.Board.html#keyDownListener](../symbols/JXG.Board.html#keyDownListener)JXG.Board#keyDownListener

[../symbols/JXG.Board.html#keyboard](../symbols/JXG.Board.html#keyboard)JXG.Board#keyboard

**keyFocusOutListener**(evt)

Event listener for SVG elements losing focus.
This is needed for dehighlighting when using keyboard control.
Only elements having the attribute 'tabindex' can receive focus.

Parameters:

{Event} **evt**

The browser's event object

See:

[../symbols/JXG.Board.html#keyFocusInListener](../symbols/JXG.Board.html#keyFocusInListener)JXG.Board#keyFocusInListener

[../symbols/JXG.Board.html#keyDownListener](../symbols/JXG.Board.html#keyDownListener)JXG.Board#keyDownListener

[../symbols/JXG.Board.html#keyboard](../symbols/JXG.Board.html#keyboard)JXG.Board#keyboard

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board}
**migratePoint**(src, dest, copyName)

Migrate the dependency properties of the point src
to the point dest and delete the point src.
For example, a circle around the point src
receives the new center dest. The old center src
will be deleted.

Parameters:

{[../symbols/JXG.Point.html](../symbols/JXG.Point.html)JXG.Point} **src**

Original point which will be deleted

{[../symbols/JXG.Point.html](../symbols/JXG.Point.html)JXG.Point} **dest**

New point with the dependencies of src.

{Boolean} **copyName**

Flag which decides if the name of the src element is copied to the
dest element.

Returns:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board} Reference to the board

**mouseClickListener**(evt)

This method is called by the browser when the mouse device clicks on the screen.

Parameters:

{Event} **evt**

The browsers event object.

**mouseDblClickListener**(evt)

This method is called by the browser when the mouse device double clicks on the screen.

Parameters:

{Event} **evt**

The browsers event object.

{Boolean}
**mouseDownListener**(evt)

This method is called by the browser when the mouse button is clicked.

Parameters:

{Event} **evt**

The browsers event object.

Returns:

{Boolean} True if no element is found under the current mouse pointer, false otherwise.

**mouseMoveListener**(evt)

This method is called by the browser when the mouse is moved.

Parameters:

{Event} **evt**

The browsers event object.

**mouseUpListener**(evt)

This method is called by the browser when the mouse button is released.

Parameters:

{Event} **evt**

{Boolean}
**mouseWheelListener**(evt)

Handler for mouse wheel events. Used to zoom in and out of the board.

Parameters:

{Event} **evt**

Returns:

{Boolean}

**moveObject**(x, y, o, evt, type)

Moves an object.

Parameters:

{Number} **x**

Coordinate

{Number} **y**

Coordinate

{Object} **o**

The touch object that is dragged: {JXG.Board#mouse} or {JXG.Board#touches}.

{Object} **evt**

The event object.

{String} **type**

Mouse or touch event?

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board}
**moveOrigin**(x, y, diff)

Moves the origin and initializes an update of all elements.

Parameters:

{Number} **x**

{Number} **y**

{Boolean} **diff**
*Optional, Default: false*

Returns:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board} Reference to this board.

<private>

{null}
**originMoveEnd**()

Stop moving the origin with one finger

Returns:

{null} null

**pointerClickListener**(evt)

This method is called by the browser when a pointer device clicks on the screen.

Parameters:

{Event} **evt**

The browsers event object.

**pointerDblClickListener**(evt)

This method is called by the browser when a pointer device double clicks on the screen.

Parameters:

{Event} **evt**

The browsers event object.

{Boolean}
**pointerDownListener**(evt, object, allowDefaultEventHandling)

This method is called by the browser when a pointing device is pressed on the screen.

Parameters:

{Event} **evt**

The browsers event object.

{Object} **object**

If the object to be dragged is already known, it can be submitted via this parameter

{Boolean} **allowDefaultEventHandling**
*Optional, Default: false*

If true event is not canceled, i.e. prevent call of evt.preventDefault()

Returns:

{Boolean} false if the first finger event is sent twice, or not a browser, or in selection mode. Otherwise returns true.

{Boolean}
**pointerLeaveListener**(evt)

Triggered by the pointerleave event. This is needed in addition to
[../symbols/JXG.Board.html#pointerUpListener](../symbols/JXG.Board.html#pointerUpListener)JXG.Board#pointerUpListener in the situation that a pen is used
and after an up event the pen leaves the hover range vertically. Here, it happens that
after the pointerup event further pointermove events are fired and elements get highlighted.
This highlighting has to be cancelled.

Parameters:

{Event} **evt**

Returns:

{Boolean}

{Boolean}
**pointerMoveListener**(evt)

Called periodically by the browser while the user moves a pointing device across the screen.

Parameters:

{Event} **evt**

Returns:

{Boolean}

{Boolean}
**pointerUpListener**(evt)

Triggered as soon as the user stops touching the device with at least one finger.

Parameters:

{Event} **evt**

Returns:

{Boolean}

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board}
**prepareUpdate**(drag)

Sets for all objects the needsUpdate flag to 'true'.

Parameters:

**drag**

Returns:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board} Reference to the board

**printListener**(evt)

Update the container before and after printing.

Parameters:

{Event} **evt**
*Optional*

**printListenerMatch**(mql)

Wrapper for printListener to be used in mediaQuery matches.

Parameters:

{MediaQueryList} **mql**

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board}
**removeAncestors**(object)

Removes the ancestors of an object an the object itself from board and renderer.

Parameters:

{[../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement} **object**

The object to remove.

Returns:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board} Reference to the board

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board}
**removeChild**(board)

Deletes a board from the list of dependent boards.

Parameters:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board} **board**

Reference to the board which will be removed.

Returns:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board} Reference to the board

**removeEventHandlers**()

Remove all event handlers from the board object

**removeFullscreenEventHandlers**()

Remove all registered event handlers regarding fullscreen mode.

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board}
**removeGrids**()

Removes all grids assigned to this board. Warning: This method also removes all objects depending on one or
more of the grids.

Returns:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board} Reference to the board object.

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board}
**removeHook**(id)

Please use JXG.Board.off instead.

Parameters:

{Number|function} **id**

The number you got when you added the hook or a reference to the event handler.

Returns:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board} Reference to the board

**removeKeyboardEventHandlers**()

Remove all registered touch event handlers.

**removeMouseEventHandlers**()

De-register mouse event handlers.

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board}
**removeObject**(object, saveMethod)

Removes object from board and from the renderer object.

**Performance hints:** It is recommended to use the JSXGraph object's id.
If many elements are removed, it is best to either

-  remove the whole array if the elements are contained in an array instead
of looping through the array OR

-  call board.suspendUpdate()
before looping through the elements to be removed and call
board.unsuspendUpdate() after the loop. Further, it is advisable to loop
in reverse order, i.e. remove the object in reverse order of their creation time.

Parameters:

{[../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement|Array} **object**

The object to remove or array of objects to be removed.
The element(s) is/are given by name, id or a reference.

{Boolean} **saveMethod**

If true, the algorithm runs through all elements
and tests if the element to be deleted is a child element. If yes, it will be
removed from the list of child elements. If false (default), the element
is removed from the lists of child elements of all its ancestors.
This should be much faster.

Returns:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board} Reference to the board

**removePointerEventHandlers**()

Remove MSPointer* Event handlers.

**removeResizeEventHandlers**()

Remove resize related event handlers

**removeTouchEventHandlers**()

Remove all registered touch event handlers.

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board}
**resizeContainer**(canvasWidth, canvasHeight, dontset, dontSetBoundingBox)

Change the height and width of the board's container.
After doing so, JXG.JSXGraph.setBoundingBox is called using
the actual size of the bounding box and the actual value of keepaspectratio.
If setBoundingbox() should not be called automatically,
call resizeContainer with dontSetBoundingBox == true.

Parameters:

{Number} **canvasWidth**

New width of the container.

{Number} **canvasHeight**

New height of the container.

{Boolean} **dontset**
*Optional, Default: false*

If true do not set the CSS width and height of the DOM element.

{Boolean} **dontSetBoundingBox**
*Optional, Default: false*

If true do not call setBoundingBox(), but keep view centered around original visible center.

Returns:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board} Reference to the board

**resizeListener**()

Fallback solutions if there is no resizeObserver available in the browser.
Reacts to resize events of the window (only). Otherwise similar to
startResizeObserver(). To handle changes of the visibility
of the JSXGraph container element, additionally an intersection observer is used.
which watches changes in the visibility of the JSXGraph container element.
This is necessary e.g. for register tabs or dia shows.

See:

[../symbols/JXG.Board.html#startResizeObserver](../symbols/JXG.Board.html#startResizeObserver)JXG.Board#startResizeObserver

[../symbols/JXG.Board.html#startIntersectionObserver](../symbols/JXG.Board.html#startIntersectionObserver)JXG.Board#startIntersectionObserver

<private>

**saveStartPos**(obj, targets)

Helper function which returns a reasonable starting point for the object being dragged.
Formerly known as initXYstart().

Parameters:

{[../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement} **obj**

The object to be dragged

{Array} **targets**

Array of targets. It is changed by this function.

**scrollListener**(evt)

Listener to watch for scroll events. Sets board._isScrolling = true

Parameters:

{Event} **evt**

The browser's event object

See:

[../symbols/JXG.Board.html#startResizeObserver](../symbols/JXG.Board.html#startResizeObserver)JXG.Board#startResizeObserver

[../symbols/JXG.Board.html#resizeListener](../symbols/JXG.Board.html#resizeListener)JXG.Board#resizeListener

{[../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement|[../symbols/JXG.Composition.html](../symbols/JXG.Composition.html)JXG.Composition}
**select**(str, onlyByIdOrName)

Select a single or multiple elements at once.

Parameters:

{String|Object|function} **str**

The name, id or a reference to a JSXGraph element on this board. An object will
be used as a filter to return multiple elements at once filtered by the properties of the object.

{Boolean} **onlyByIdOrName**

If true (default:false) elements are only filtered by their id, name or groupId.
The advanced filters consisting of objects or functions are ignored.

Returns:

{[../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement|[../symbols/JXG.Composition.html](../symbols/JXG.Composition.html)JXG.Composition}

Examples:

// select the element with name A
board.select('A');

// select all elements with strokecolor set to 'red' (but not '#ff0000')
board.select({
strokeColor: 'red'
});

// select all points on or below the x axis and make them black.
board.select({
elementClass: JXG.OBJECT_CLASS_POINT,
Y: function (v) {
return v

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board}
**setAttribute**(attributes)

Sets an arbitrary number of attributes. This method has one or more
parameters of the following types:

-  object: {key1:value1,key2:value2,...}

-  string: 'key:value'

-  array: ['key', value]

Some board attributes are immutable, like e.g. the renderer type.

Parameters:

{Object} **attributes**

An object with attributes.

Returns:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board} Reference to the board

Examples:

const board = JXG.JSXGraph.initBoard('jxgbox', {
boundingbox: [-5, 5, 5, -5],
keepAspectRatio: false,
axis:true,
showFullscreen: true,
showScreenshot: true,
showCopyright: false
});

board.setAttribute({
animationDelay: 10,
boundingbox: [-10, 5, 10, -5],
defaultAxes: {
x: { strokeColor: 'blue', ticks: { strokeColor: 'blue'}}
},
description: 'test',
fullscreen: {
scale: 0.5
},
intl: {
enabled: true,
locale: 'de-DE'
}
});

board.setAttribute({
selection: {
enabled: true,
fillColor: 'blue'
},
showInfobox: false,
zoomX: 0.5,
zoomY: 2,
fullscreen: { symbol: 'x' },
screenshot: { symbol: 'y' },
showCopyright: true,
showFullscreen: false,
showScreenshot: false,
showZoom: false,
showNavigation: false
});
board.setAttribute('showCopyright:false');

var p = board.create('point', [1, 1], {size: 10,
label: {
fontSize: 24,
highlightStrokeOpacity: 0.1,
offset: [5, 0]
}
});

```

```

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board}
**setBoundingBox**(bbox, keepaspectratio, setZoom)

Set the bounding box of the board.

Parameters:

{Array} **bbox**

New bounding box [x1,y1,x2,y2]

{Boolean} **keepaspectratio**
*Optional, Default: false*

If set to true, the aspect ratio will be 1:1, but
the resulting viewport may be larger.

{String} **setZoom**
*Optional, Default: 'reset'*

Reset, keep or update the zoom level of the board. 'reset'
sets [../symbols/JXG.Board.html#zoomX](../symbols/JXG.Board.html#zoomX)JXG.Board#zoomX and [../symbols/JXG.Board.html#zoomY](../symbols/JXG.Board.html#zoomY)JXG.Board#zoomY to the start values (or 1.0).
'update' adapts these values accoring to the new bounding box and 'keep' does nothing.

Returns:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board} Reference to the board

{String}
**setId**(obj, type)

Composes an id for an element. If the ID is empty ('' or null) a new ID is generated, depending on the
object type. As a side effect [../symbols/JXG.Board.html#numObjects](../symbols/JXG.Board.html#numObjects)JXG.Board#numObjects
is updated.

Parameters:

{Object} **obj**

Reference of an geometry object that needs an id.

{Number} **type**

Type of the object.

Returns:

{String} Unique id for an element.

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board}
**setZoom**(fX, fY)

Sets the zoom level to fX resp fY.

Parameters:

{Number} **fX**

{Number} **fY**

Returns:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board} Reference to the board.

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board}
**showDependencies**()

Lists the dependencies graph in a new HTML-window.

Returns:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board} Reference to the board

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board}
**showXML**()

Lists the XML code of the construction in a new HTML-window.

Returns:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board} Reference to the board

<private>

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board}
**startFullscreenResizeObserver**(node)

Start resize observer to handle
orientation changes in fullscreen mode.

Parameters:

{Object} **node**

DOM object which is in fullscreen mode. It is the wrapper element
around the JSXGraph div.

Returns:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board} Reference to the board

See:

[../symbols/JXG.Board.html#toFullscreen](../symbols/JXG.Board.html#toFullscreen)JXG.Board#toFullscreen

**startIntersectionObserver**()

Watch for changes of the visibility of the JSXGraph container element.

See:

[../symbols/JXG.Board.html#startResizeObserver](../symbols/JXG.Board.html#startResizeObserver)JXG.Board#startResizeObserver

[../symbols/JXG.Board.html#resizeListener](../symbols/JXG.Board.html#resizeListener)JXG.Board#resizeListener

**startResizeObserver**()

Start observer which reacts to size changes of the JSXGraph
container div element. Calls updateContainerDims().
If not available, an event listener for the window-resize event is started.
On mobile devices also scrolling might trigger resizes.
However, resize events triggered by scrolling events should be ignored.
Therefore, also a scrollListener is started.
Resize can be controlled with the board attribute resize.

See:

[../symbols/JXG.Board.html#updateContainerDims](../symbols/JXG.Board.html#updateContainerDims)JXG.Board#updateContainerDims

[../symbols/JXG.Board.html#resizeListener](../symbols/JXG.Board.html#resizeListener)JXG.Board#resizeListener

[../symbols/JXG.Board.html#scrollListener](../symbols/JXG.Board.html#scrollListener)JXG.Board#scrollListener

[../symbols/JXG.Board.html#resize](../symbols/JXG.Board.html#resize)JXG.Board#resize

**startSelectionMode**()

Start selection mode. This function can either be triggered from outside or by
a down event together with correct key pressing. The default keys are
shift+ctrl. But this can be changed in the options.

Starting from out side can be realized for example with a button like this:

<button onclick='board.startSelectionMode()'>Start</button>

```

Examples:

//
// Set a new bounding box from the selection rectangle
//
var board = JXG.JSXGraph.initBoard('jxgbox', {
boundingBox:[-3,2,3,-2],
keepAspectRatio: false,
axis:true,
selection: {
enabled: true,
needShift: false,
needCtrl: true,
withLines: false,
vertices: {
visible: false
},
fillColor: '#ffff00',
}
});

var f = function f(x) { return Math.cos(x); },
curve = board.create('functiongraph', [f]);

board.on('stopselecting', function(){
var box = board.stopSelectionMode(),

// bbox has the coordinates of the selection rectangle.
// Attention: box[i].usrCoords have the form [1, x, y], i.e.
// are homogeneous coordinates.
bbox = box[0].usrCoords.slice(1).concat(box[1].usrCoords.slice(1));

// Set a new bounding box
board.setBoundingBox(bbox, false);
});

```

```

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board}
**stopAllAnimation**()

Cancels all running animations.

Returns:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board} Reference to the board

<private>

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board}
**stopFullscreenResizeObserver**(node)

Remove resize observer to handle orientation changes in fullscreen mode.

Parameters:

{Object} **node**

DOM object which is in fullscreen mode. It is the wrapper element
around the JSXGraph div.

Returns:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board} Reference to the board

See:

[../symbols/JXG.Board.html#toFullscreen](../symbols/JXG.Board.html#toFullscreen)JXG.Board#toFullscreen

**stopIntersectionObserver**()

Stop the intersection observer

See:

[../symbols/JXG.Board.html#startIntersectionObserver](../symbols/JXG.Board.html#startIntersectionObserver)JXG.Board#startIntersectionObserver

**stopResizeObserver**()

Stops the resize observer.

See:

[../symbols/JXG.Board.html#startResizeObserver](../symbols/JXG.Board.html#startResizeObserver)JXG.Board#startResizeObserver

{Array}
**stopSelectionMode**()

Finalize the selection: disable selection mode and return the coordinates
of the selection rectangle.

Returns:

{Array} Coordinates of the selection rectangle. The array
contains two [../symbols/JXG.Coords.html](../symbols/JXG.Coords.html)JXG.Coords objects. One the upper left corner and
the second for the lower right corner.

{Boolean}
**suppressDefault**(e)

Suppresses the default event handling.
Used for context menu.

Parameters:

{Event} **e**

Returns:

{Boolean} false

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board}
**suspendUpdate**()

Stop updates of the board.

Returns:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board} Reference to the board

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board}
**toFullscreen**(id)

Expand the JSXGraph construction to fullscreen.
In order to preserve the proportions of the JSXGraph element,
a wrapper div is created which is set to fullscreen.
This function is called when fullscreen mode is triggered
**and** when it is closed.

The wrapping div has the CSS class 'jxgbox_wrap_private' which is
defined in the file 'jsxgraph.css'

This feature is not available on iPhones (as of December 2021).

Parameters:

{String} **id**

(Optional) id of the div element which is brought to fullscreen.
If not provided, this defaults to the JSXGraph div. However, it may be necessary for the aspect ratio trick
which using padding-bottom/top and an out div element. Then, the id of the outer div has to be supplied.

Returns:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board} Reference to the board

Examples:

<div id='jxgbox' class='jxgbox' style='width:500px; height:200px;'></div>
<button onClick='board.toFullscreen()'>Fullscreen</button>

<script language='Javascript' type='text/javascript'>
var board = JXG.JSXGraph.initBoard('jxgbox', {axis:true, boundingbox:[-5,5,5,-5]});
var p = board.create('point', [0, 1]);
</script>

```

**Fullscreen

```

<div id='outer' style='max-width: 500px; margin: 0 auto;'>
<div id='jxgbox' class='jxgbox' style='height: 0; padding-bottom: 100%'></div>
</div>
<button onClick='board.toFullscreen('outer')'>Fullscreen</button>

<script language='Javascript' type='text/javascript'>
var board = JXG.JSXGraph.initBoard('jxgbox', {
axis:true,
boundingbox:[-5,5,5,-5],
fullscreen: { id: 'outer' },
showFullscreen: true
});
var p = board.create('point', [-2, 3], {});
</script>

```

**Fullscreen

```

{Boolean}
**touchEndListener**(evt)

Triggered as soon as the user stops touching the device with at least one finger.

Parameters:

{Event} **evt**

Returns:

{Boolean}

{Boolean}
**touchMoveListener**(evt)

Called periodically by the browser while the user moves his fingers across the device.

Parameters:

{Event} **evt**

Returns:

{Boolean}

<private>

{Boolean}
**touchOriginMove**(evt)

Move the origin with one finger

Parameters:

{Object} **evt**

Event from touchMoveListener

Returns:

{Boolean} returns if the origin is moved.

{Boolean}
**touchStartListener**(evt)

This method is called by the browser when a finger touches the surface of the touch-device.

Parameters:

{Event} **evt**

The browsers event object.

Returns:

{Boolean} ...

<private>

{Boolean}
**touchStartMoveOriginOneFinger**(evt)

Start moving the origin with one finger.

Parameters:

{Object} **evt**

Event from touchStartListener

Returns:

{Boolean} returns if the origin is moved.

**twoFingerMove**(p1, p2, o, evt)

Moves elements in multitouch mode.

Parameters:

{Array} **p1**

x,y coordinates of first touch

{Array} **p2**

x,y coordinates of second touch

{Object} **o**

The touch object that is dragged: {JXG.Board#touches}.

{Object} **evt**

The event object that lead to this movement.

**twoFingerTouchObject**(tar, drag, id)

Moves, rotates and scales a line or polygon with two fingers.

If one vertex of the polygon snaps to the grid or to points or is not draggable,
two-finger-movement is cancelled.

Parameters:

{Array} **tar**

Array containing touch event objects: {JXG.Board#touches.targets}.

{object} **drag**

The object that is dragged:

{Number} **id**

pointerId of the event. In case of old touch event this is emulated.

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board}
**unsuspendUpdate**()

Enable updates of the board.

Returns:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board} Reference to the board

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board}
**update**(drag)

Runs through most elements and calls their update() method and update the conditions.

Parameters:

{[../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement} **drag**
*Optional*

Element that caused the update.

Returns:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board} Reference to the board

**updateConditions**()

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board}
**updateContainerDims**(width, height)

Update the width and height of the JSXGraph container div element.
If width and height are not supplied, read actual values with offsetWidth/Height,
and call board.resizeContainer() with this values.

If necessary, also call setBoundingBox().

Parameters:

{Number} **width**
*Optional, Default: this.containerObj.offsetWidth*

Width of the container element

{Number} **height**
*Optional, Default: this.containerObj.offsetHeight*

Height of the container element

Returns:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board} Reference to the board

See:

[../symbols/JXG.Board.html#startResizeObserver](../symbols/JXG.Board.html#startResizeObserver)JXG.Board#startResizeObserver

[../symbols/JXG.Board.html#resizeListener](../symbols/JXG.Board.html#resizeListener)JXG.Board#resizeListener

[../symbols/JXG.Board.html#resizeContainer](../symbols/JXG.Board.html#resizeContainer)JXG.Board#resizeContainer

[../symbols/JXG.Board.html#setBoundingBox](../symbols/JXG.Board.html#setBoundingBox)JXG.Board#setBoundingBox

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board}
**updateCoords**()

Update the coords object of all elements which possess this
property. This is necessary after changing the viewport.

Returns:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board} Reference to this board.

**updateCSSTransforms**()

Update CSS transformations of type scaling. It is used to correct the mouse position
in JXG.Board.getMousePosition.
The inverse transformation matrix is updated on each mouseDown and touchStart event.

It is up to the user to call this method after an update of the CSS transformation
in the DOM.

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board}
**updateElements**(drag)

Runs through all elements and calls their update() method.

Parameters:

{[../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement} **drag**

Element that caused the update.

Returns:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board} Reference to the board

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board}
**updateHooks**(m)

Runs through all hooked functions and calls them.

Parameters:

**m**

Returns:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board} Reference to the board

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board}
**updateInfobox**(el)

Updates and displays a little info box to show coordinates of current selected points.

Parameters:

{[../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement} **el**

A GeometryElement

Returns:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board} Reference to the board

See:

[../symbols/JXG.Board.html#displayInfobox](../symbols/JXG.Board.html#displayInfobox)JXG.Board#displayInfobox

[../symbols/JXG.Board.html#showInfobox](../symbols/JXG.Board.html#showInfobox)JXG.Board#showInfobox

[../symbols/Point.html#showInfobox](../symbols/Point.html#showInfobox)Point#showInfobox

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board}
**updateRenderer**()

Runs through all elements and calls their update() method.

Returns:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board} Reference to the board

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board}
**updateRendererCanvas**()

Runs through all elements and calls their update() method.
This is a special version for the CanvasRenderer.
Here, we have to do our own layer handling.

Returns:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board} Reference to the board

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board}
**zoom100**()

Reset the zoom level to the original zoom level from initBoard();
Additionally, if the board as been initialized with a boundingBox (which is the default),
restore the viewport to the original viewport during initialization. Otherwise,
(i.e. if the board as been initialized with unitX/Y and originX/Y),
just set the zoom level to 100%.

Returns:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board} Reference to the board

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board}
**zoomAllPoints**()

Zooms the board so every visible point is shown. Keeps aspect ratio.

Returns:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board} Reference to the board

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board}
**zoomElements**(elements)

Reset the bounding box and the zoom level to 100% such that a given set of elements is
within the board's viewport.

Parameters:

{Array} **elements**

A set of elements given by id, reference, or name.

Returns:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board} Reference to the board.

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board}
**zoomIn**(x, y)

Zooms into the board by the factors board.attr.zoom.factorX and board.attr.zoom.factorY and applies the zoom.
The zoom operation is centered at x, y.

Parameters:

{Number} **x**
*Optional*

{Number} **y**
*Optional*

Returns:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board} Reference to the board

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board}
**zoomOut**(x, y)

Zooms out of the board by the factors board.attr.zoom.factorX and board.attr.zoom.factorY and applies the zoom.
The zoom operation is centered at x, y.

Parameters:

{Number} **x**
*Optional*

{Number} **y**
*Optional*

Returns:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board} Reference to the board

Event Detail

**attribute**(e)

Whenever the [../symbols/JXG.Board.html#setAttribute](../symbols/JXG.Board.html#setAttribute)JXG.Board#setAttribute is called.

Parameters:

{Event} **e**

The browser's event object.

**boundingbox**()

The bounding box of the board has changed.

**click**(e)

Whenever the user clicks on the board.

Parameters:

{Event} **e**

The browser's event object.

See:

[../symbols/JXG.Board.html#clickDelay](../symbols/JXG.Board.html#clickDelay)JXG.Board#clickDelay

**dblclick**(e)

Whenever the user double clicks on the board.
This event works on desktop browser, but is undefined
on mobile browsers.

Parameters:

{Event} **e**

The browser's event object.

See:

[../symbols/JXG.Board.html#clickDelay](../symbols/JXG.Board.html#clickDelay)JXG.Board#clickDelay

[../symbols/JXG.Board.html#dblClickSuppressClick](../symbols/JXG.Board.html#dblClickSuppressClick)JXG.Board#dblClickSuppressClick

**down**(e)

Whenever the user starts to touch or click the board.

Parameters:

{Event} **e**

The browser's event object.

**hit**(e, el, target)

Whenever an element is highlighted this event is fired.

var c = board.create('circle', [[1, 1], 2]);
board.on('hit', function(evt, el) {
console.log('Hit element', el);
});

```

```

Parameters:

{Event} **e**

The browser's event object.

{[../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement} **el**

The hit element.

**target**

**keymove**(e, mode)

This event is fired whenever the user is moving an element over the board by
pressing arrow keys on a keyboard.

Parameters:

{Event} **e**

The browser's event object.

{Number} **mode**

The mode the board currently is in

See:

[../symbols/JXG.Board.html#mode](../symbols/JXG.Board.html#mode)JXG.Board#mode

**mouseclick**(e)

Whenever the user clicks on the board with a mouse device.

Parameters:

{Event} **e**

The browser's event object.

**mousedblclick**(e)

Whenever the user double clicks on the board with a mouse device.

Parameters:

{Event} **e**

The browser's event object.

See:

[../symbols/JXG.Board.html#clickDelay](../symbols/JXG.Board.html#clickDelay)JXG.Board#clickDelay

**mousedown**(e)

Whenever the user starts to click on the board.

Parameters:

{Event} **e**

The browser's event object.

**mousehit**(e, el, target)

Whenever an element is highlighted this event is fired.

Parameters:

{Event} **e**

The browser's event object.

{[../symbols/JXG.GeometryElement.html](../symbols/JXG.GeometryElement.html)JXG.GeometryElement} **el**

The hit element.

**target**

See:

JXG.Board#hit

**mousemove**(e, mode)

This event is fired whenever the user is moving the mouse over the board.

Parameters:

{Event} **e**

The browser's event object.

{Number} **mode**

The mode the board currently is in

See:

[../symbols/JXG.Board.html#mode](../symbols/JXG.Board.html#mode)JXG.Board#mode

**mousemoveselecting**()

A move event while selecting of a region is active
from a device sending mouse events.

**mousestartselecting**()

Select a region is started during a down event
from a device sending mouse events or by calling
JXG.Board.startSelectionMode.

**mousestopselecting**()

Selection of a region is stopped during an up event
from a device sending mouse events.

**mouseup**(e)

Whenever the user releases the mousebutton over the board.

Parameters:

{Event} **e**

The browser's event object.

**move**(e, mode)

This event is fired whenever the user is moving the finger or mouse pointer over the board.

Parameters:

{Event} **e**

The browser's event object.

{Number} **mode**

The mode the board currently is in

See:

[../symbols/JXG.Board.html#mode](../symbols/JXG.Board.html#mode)JXG.Board#mode

**moveselecting**()

A move event while selecting of a region is active.

**pendown**(e)

Whenever the user taps the pen on the board.

Parameters:

{Event} **e**

The browser's event object.

**penmove**(e, mode)

This event is fired whenever the user is moving the pen over the board.

Parameters:

{Event} **e**

The browser's event object.

{Number} **mode**

The mode the board currently is in

See:

[../symbols/JXG.Board.html#mode](../symbols/JXG.Board.html#mode)JXG.Board#mode

**pointerclick**(e)

Whenever the user clicks on the board with a pointer device.

Parameters:

{Event} **e**

The browser's event object.

**pointerdblclick**(e)

Whenever the user double clicks on the board with a pointer device.
This event works on desktop browser, but is undefined
on mobile browsers.

Parameters:

{Event} **e**

The browser's event object.

See:

[../symbols/JXG.Board.html#clickDelay](../symbols/JXG.Board.html#clickDelay)JXG.Board#clickDelay

**pointerdown**(e)

Whenever the user starts to click on the board with a
device sending pointer events.

Parameters:

{Event} **e**

The browser's event object.

**pointermove**(e, mode)

This event is fired whenever the user is moving the mouse over the board with a
device sending pointer events.

Parameters:

{Event} **e**

The browser's event object.

{Number} **mode**

The mode the board currently is in

See:

[../symbols/JXG.Board.html#mode](../symbols/JXG.Board.html#mode)JXG.Board#mode

**pointermoveselecting**()

Select a region is started during a down event
from a device sending mouse events.

**pointerstartselecting**()

Select a region is started during a down event
from a device sending pointer events or by calling
JXG.Board.startSelectionMode.

**pointerstopselecting**()

Selection of a region is stopped during an up event
from a device sending pointer events.

**pointerup**(e)

Whenever the user releases the mousebutton over the board with a
device sending pointer events.

Parameters:

{Event} **e**

The browser's event object.

**startselecting**()

Select a region is started during a down event or by calling
JXG.Board.startSelectionMode

**stopselecting**()

Selection of a region is stopped during an up event.

**touchend**(e)

Whenever the user stops touching the board.

Parameters:

{Event} **e**

The browser's event object.

**touchmove**(e, mode)

This event is fired whenever the user is moving the finger over the board.

Parameters:

{Event} **e**

The browser's event object.

{Number} **mode**

The mode the board currently is in

See:

[../symbols/JXG.Board.html#mode](../symbols/JXG.Board.html#mode)JXG.Board#mode

**touchmoveselecting**()

Select a region is started during a down event
from a device sending touch events.

**touchstart**(e)

Whenever the user starts to touch the board.

Parameters:

{Event} **e**

The browser's event object.

**touchstartselecting**()

Select a region is started during a down event
from a device sending touch events or by calling
JXG.Board.startSelectionMode.

**touchstopselecting**()

Selection of a region is stopped during an up event
from a device sending touch events.

**up**(e)

Whenever the user stops to touch or click the board.

Parameters:

{Event} **e**

The browser's event object.

**update**()

This board is updated.

Documentation generated by [https://www.npmjs.com/package/jsdoc-toolkit](https://www.npmjs.com/package/jsdoc-toolkit)JsDoc Toolkit 2.4.0 on Wed Nov 19 2025 13:52:18 GMT+0100 (Mitteleuropäische Normalzeit)