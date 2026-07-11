#

Element Group

**[../symbols/JXG.Group.html](../symbols/JXG.Group.html)JXG.Group**
↳ **Group**

A container element to control the movement of given set of point, image or text elements simultaneously.
The elements of the group and dependent elements can be translated, rotated and scaled by
dragging one of the group elements.

*Defined in: * [../symbols/src/src_base_group.js.html](../symbols/src/src_base_group.js.html)group.js.

Extends
[../symbols/JXG.Group.html](../symbols/JXG.Group.html)JXG.Group.

Element Summary

Constructor Attributes
Constructor Name and Description

**[../symbols/Group.html#constructor](../symbols/Group.html#constructor)Group**

Methods borrowed from class [../symbols/JXG.Group.html](../symbols/JXG.Group.html)JXG.Group: [../symbols/JXG.Group.html#_addActionPoint](../symbols/JXG.Group.html#_addActionPoint)_addActionPoint, [../symbols/JXG.Group.html#_removeActionPoint](../symbols/JXG.Group.html#_removeActionPoint)_removeActionPoint, [../symbols/JXG.Group.html#_setActionPoints](../symbols/JXG.Group.html#_setActionPoints)_setActionPoints, [../symbols/JXG.Group.html#_update_apply_transformation](../symbols/JXG.Group.html#_update_apply_transformation)_update_apply_transformation, [../symbols/JXG.Group.html#_update_centroid_center](../symbols/JXG.Group.html#_update_centroid_center)_update_centroid_center, [../symbols/JXG.Group.html#_update_find_drag_type](../symbols/JXG.Group.html#_update_find_drag_type)_update_find_drag_type, [../symbols/JXG.Group.html#_updateCoordsCache](../symbols/JXG.Group.html#_updateCoordsCache)_updateCoordsCache, [../symbols/JXG.Group.html#addGroup](../symbols/JXG.Group.html#addGroup)addGroup, [../symbols/JXG.Group.html#addParents](../symbols/JXG.Group.html#addParents)addParents, [../symbols/JXG.Group.html#addPoint](../symbols/JXG.Group.html#addPoint)addPoint, [../symbols/JXG.Group.html#addPoints](../symbols/JXG.Group.html#addPoints)addPoints, [../symbols/JXG.Group.html#addRotationPoint](../symbols/JXG.Group.html#addRotationPoint)addRotationPoint, [../symbols/JXG.Group.html#addScalePoint](../symbols/JXG.Group.html#addScalePoint)addScalePoint, [../symbols/JXG.Group.html#addTranslationPoint](../symbols/JXG.Group.html#addTranslationPoint)addTranslationPoint, [../symbols/JXG.Group.html#getParents](../symbols/JXG.Group.html#getParents)getParents, [../symbols/JXG.Group.html#removePoint](../symbols/JXG.Group.html#removePoint)removePoint, [../symbols/JXG.Group.html#removeRotationPoint](../symbols/JXG.Group.html#removeRotationPoint)removeRotationPoint, [../symbols/JXG.Group.html#removeScalePoint](../symbols/JXG.Group.html#removeScalePoint)removeScalePoint, [../symbols/JXG.Group.html#removeTranslationPoint](../symbols/JXG.Group.html#removeTranslationPoint)removeTranslationPoint, [../symbols/JXG.Group.html#setParents](../symbols/JXG.Group.html#setParents)setParents, [../symbols/JXG.Group.html#setProperty](../symbols/JXG.Group.html#setProperty)setProperty, [../symbols/JXG.Group.html#setRotationCenter](../symbols/JXG.Group.html#setRotationCenter)setRotationCenter, [../symbols/JXG.Group.html#setRotationPoints](../symbols/JXG.Group.html#setRotationPoints)setRotationPoints, [../symbols/JXG.Group.html#setScaleCenter](../symbols/JXG.Group.html#setScaleCenter)setScaleCenter, [../symbols/JXG.Group.html#setScalePoints](../symbols/JXG.Group.html#setScalePoints)setScalePoints, [../symbols/JXG.Group.html#setTranslationPoints](../symbols/JXG.Group.html#setTranslationPoints)setTranslationPoints, [../symbols/JXG.Group.html#ungroup](../symbols/JXG.Group.html#ungroup)ungroup, [../symbols/JXG.Group.html#update](../symbols/JXG.Group.html#update)update

Element Detail

**Group**

This element has no direct constructor. To create an instance of this element you have to call [../symbols/JXG.Board.html#create](../symbols/JXG.Board.html#create)JXG.Board#create
with type "group".

Possible parent array combinations are:

{[../symbols/JXG.Board.html](../symbols/JXG.Board.html)JXG.Board} **board**

The board the points are on.

{Array} **parents**

Array of points to group.

{Object} **attributes**

Visual properties (unused).

Returns:

{[../symbols/JXG.Group.html](../symbols/JXG.Group.html)JXG.Group}

Examples:

// Create some free points. e.g. A, B, C, D
// Create a group

var p, col, g;
col = 'blue';
p = [];
p.push(board.create('point',[-2, -1 ], {size: 5, strokeColor:col, fillColor:col}));
p.push(board.create('point',[2, -1 ], {size: 5, strokeColor:col, fillColor:col}));
p.push(board.create('point',[2, 1 ], {size: 5, strokeColor:col, fillColor:col}));
p.push(board.create('point',[-2, 1], {size: 5, strokeColor:col, fillColor:col}));
g = board.create('group', p);

```

```

// Create some free points. e.g. A, B, C, D
// Create a group
// If the points define a polygon and the polygon has the attribute hasInnerPoints:true,
// the polygon can be dragged around.

var p, col, pol, g;
col = 'blue';
p = [];
p.push(board.create('point',[-2, -1 ], {size: 5, strokeColor:col, fillColor:col}));
p.push(board.create('point',[2, -1 ], {size: 5, strokeColor:col, fillColor:col}));
p.push(board.create('point',[2, 1 ], {size: 5, strokeColor:col, fillColor:col}));
p.push(board.create('point',[-2, 1], {size: 5, strokeColor:col, fillColor:col}));

pol = board.create('polygon', p, {hasInnerPoints: true});
g = board.create('group', p);

```

```

// Allow rotations:
// Define a center of rotation and declare points of the group as "rotation points".

var p, col, pol, g;
col = 'blue';
p = [];
p.push(board.create('point',[-2, -1 ], {size: 5, strokeColor:col, fillColor:col}));
p.push(board.create('point',[2, -1 ], {size: 5, strokeColor:'red', fillColor:'red'}));
p.push(board.create('point',[2, 1 ], {size: 5, strokeColor:'red', fillColor:'red'}));
p.push(board.create('point',[-2, 1], {size: 5, strokeColor:col, fillColor:col}));

pol = board.create('polygon', p, {hasInnerPoints: true});
g = board.create('group', p);
g.setRotationCenter(p[0]);
g.setRotationPoints([p[1], p[2]]);

```

```

// Allow rotations:
// As rotation center, arbitrary points, coordinate arrays,
// or functions returning coordinate arrays can be given.
// Another possibility is to use the predefined string 'centroid'.

// The methods to define the rotation points can be chained.

var p, col, pol, g;
col = 'blue';
p = [];
p.push(board.create('point',[-2, -1 ], {size: 5, strokeColor:col, fillColor:col}));
p.push(board.create('point',[2, -1 ], {size: 5, strokeColor:'red', fillColor:'red'}));
p.push(board.create('point',[2, 1 ], {size: 5, strokeColor:'red', fillColor:'red'}));
p.push(board.create('point',[-2, 1], {size: 5, strokeColor:col, fillColor:col}));

pol = board.create('polygon', p, {hasInnerPoints: true});
g = board.create('group', p).setRotationCenter('centroid').setRotationPoints([p[1], p[2]]);

```

```

// Allow scaling:
// As for rotation one can declare points of the group to trigger a scaling operation.
// For this, one has to define a scaleCenter, in analogy to rotations.

// Here, the yellow  point enables scaling, the red point a rotation.

var p, col, pol, g;
col = 'blue';
p = [];
p.push(board.create('point',[-2, -1 ], {size: 5, strokeColor:col, fillColor:col}));
p.push(board.create('point',[2, -1 ], {size: 5, strokeColor:'yellow', fillColor:'yellow'}));
p.push(board.create('point',[2, 1 ], {size: 5, strokeColor:'red', fillColor:'red'}));
p.push(board.create('point',[-2, 1], {size: 5, strokeColor:col, fillColor:col}));

pol = board.create('polygon', p, {hasInnerPoints: true});
g = board.create('group', p).setRotationCenter('centroid').setRotationPoints([p[2]]);
g.setScaleCenter(p[0]).setScalePoints(p[1]);

```

```

// Allow Translations:
// By default, every point of a group triggers a translation.
// There may be situations, when this is not wanted.

// In this example, E triggers nothing, but itself is rotation center
// and is translated, if other points are moved around.

var p, q, col, pol, g;
col = 'blue';
p = [];
p.push(board.create('point',[-2, -1 ], {size: 5, strokeColor:col, fillColor:col}));
p.push(board.create('point',[2, -1 ], {size: 5, strokeColor:'yellow', fillColor:'yellow'}));
p.push(board.create('point',[2, 1 ], {size: 5, strokeColor:'red', fillColor:'red'}));
p.push(board.create('point',[-2, 1], {size: 5, strokeColor:col, fillColor:col}));
q = board.create('point',[0, 0], {size: 5, strokeColor:col, fillColor:col});

pol = board.create('polygon', p, {hasInnerPoints: true});
g = board.create('group', p.concat(q)).setRotationCenter('centroid').setRotationPoints([p[2]]);
g.setScaleCenter(p[0]).setScalePoints(p[1]);
g.removeTranslationPoint(q);

```

```

// Add an image and use the group tools to manipulate it
let urlImg = "https://jsxgraph.org/distrib/images/uccellino.jpg";
let lowleft = [-2, -1]

let col = 'blue';
let p = [];
p.push(board.create('point', lowleft, { size: 5, strokeColor: col, fillColor: col }));
p.push(board.create('point', [2, -1], { size: 5, strokeColor: 'yellow', fillColor: 'yellow', name: 'scale' }));
p.push(board.create('point', [2, 1], { size: 5, strokeColor: 'red', fillColor: 'red', name: 'rotate' }));
p.push(board.create('point', [-2, 1], { size: 5, strokeColor: col, fillColor: col, name: 'translate' }));

let im = board.create('image', [urlImg, lowleft, [2, 2]]);
let pol = board.create('polygon', p, { hasInnerPoints: true });

let g = board.create('group', p.concat(im))
// g.addPoint(im)   // image, but adds as a point

g.setRotationCenter(lowleft)
g.setRotationPoints([p[2]]);

g.setScaleCenter(p[0]).setScalePoints(p[1]);

```

```

Attributes borrowed from other Elements

Fields borrowed from other Elements

Fields borrowed from class [../symbols/JXG.Group.html](../symbols/JXG.Group.html)JXG.Group: [../symbols/JXG.Group.html#coords](../symbols/JXG.Group.html#coords)coords

Methods borrowed from other Elements

Methods borrowed from class [../symbols/JXG.Group.html](../symbols/JXG.Group.html)JXG.Group: [../symbols/JXG.Group.html#_addActionPoint](../symbols/JXG.Group.html#_addActionPoint)_addActionPoint, [../symbols/JXG.Group.html#_removeActionPoint](../symbols/JXG.Group.html#_removeActionPoint)_removeActionPoint, [../symbols/JXG.Group.html#_setActionPoints](../symbols/JXG.Group.html#_setActionPoints)_setActionPoints, [../symbols/JXG.Group.html#_update_apply_transformation](../symbols/JXG.Group.html#_update_apply_transformation)_update_apply_transformation, [../symbols/JXG.Group.html#_update_centroid_center](../symbols/JXG.Group.html#_update_centroid_center)_update_centroid_center, [../symbols/JXG.Group.html#_update_find_drag_type](../symbols/JXG.Group.html#_update_find_drag_type)_update_find_drag_type, [../symbols/JXG.Group.html#_updateCoordsCache](../symbols/JXG.Group.html#_updateCoordsCache)_updateCoordsCache, [../symbols/JXG.Group.html#addGroup](../symbols/JXG.Group.html#addGroup)addGroup, [../symbols/JXG.Group.html#addParents](../symbols/JXG.Group.html#addParents)addParents, [../symbols/JXG.Group.html#addPoint](../symbols/JXG.Group.html#addPoint)addPoint, [../symbols/JXG.Group.html#addPoints](../symbols/JXG.Group.html#addPoints)addPoints, [../symbols/JXG.Group.html#addRotationPoint](../symbols/JXG.Group.html#addRotationPoint)addRotationPoint, [../symbols/JXG.Group.html#addScalePoint](../symbols/JXG.Group.html#addScalePoint)addScalePoint, [../symbols/JXG.Group.html#addTranslationPoint](../symbols/JXG.Group.html#addTranslationPoint)addTranslationPoint, [../symbols/JXG.Group.html#getParents](../symbols/JXG.Group.html#getParents)getParents, [../symbols/JXG.Group.html#removePoint](../symbols/JXG.Group.html#removePoint)removePoint, [../symbols/JXG.Group.html#removeRotationPoint](../symbols/JXG.Group.html#removeRotationPoint)removeRotationPoint, [../symbols/JXG.Group.html#removeScalePoint](../symbols/JXG.Group.html#removeScalePoint)removeScalePoint, [../symbols/JXG.Group.html#removeTranslationPoint](../symbols/JXG.Group.html#removeTranslationPoint)removeTranslationPoint, [../symbols/JXG.Group.html#setParents](../symbols/JXG.Group.html#setParents)setParents, [../symbols/JXG.Group.html#setProperty](../symbols/JXG.Group.html#setProperty)setProperty, [../symbols/JXG.Group.html#setRotationCenter](../symbols/JXG.Group.html#setRotationCenter)setRotationCenter, [../symbols/JXG.Group.html#setRotationPoints](../symbols/JXG.Group.html#setRotationPoints)setRotationPoints, [../symbols/JXG.Group.html#setScaleCenter](../symbols/JXG.Group.html#setScaleCenter)setScaleCenter, [../symbols/JXG.Group.html#setScalePoints](../symbols/JXG.Group.html#setScalePoints)setScalePoints, [../symbols/JXG.Group.html#setTranslationPoints](../symbols/JXG.Group.html#setTranslationPoints)setTranslationPoints, [../symbols/JXG.Group.html#ungroup](../symbols/JXG.Group.html#ungroup)ungroup, [../symbols/JXG.Group.html#update](../symbols/JXG.Group.html#update)update

Events borrowed from other Elements

Documentation generated by [https://www.npmjs.com/package/jsdoc-toolkit](https://www.npmjs.com/package/jsdoc-toolkit)JsDoc Toolkit 2.4.0 on Wed Nov 19 2025 13:52:17 GMT+0100 (Mitteleuropäische Normalzeit)