#! Package theolife:view
#! Board widget drawing each Life cell as a two-column square, with a bracket cursor and mouse toggle/paint/wheel input.

Class of Widget is BoardCanvas{
	replace [String] is namespace: ['theolife', 'view'];

	merge [[String]] is using: [
		['base', 'theo', '*'],
		['theolife', 'util', LifeStrings],
		['theolife', 'vm', LifeViewModel]
	];

	LifeViewModel is vm: LifeViewModel();
	Boolean is dragPaintAlive: true;

	replace Function is init(LifeViewModel is vm){
		:vm: vm;
	}

	replace Function of Float is flexWeight(){ 1.0 }

	replace Function of Int is measureWidth(Int is maxW){ maxW }

	replace Function of Int is measureHeight(Int is maxW, Int is maxH){ maxH }

	replace Function is layout(Int is x, Int is y, Int is w, Int is h){
		boxX: x;
		boxY: y;
		boxW: w;
		boxH: h;
		vm:ensureBoardSize(cols: w / 2, rows: h);
	}

	replace Function is paint(TheoBuffer is buf, TheoRenderer is renderer){
		if { boxW <= 0 || boxH <= 0 } then { return; }
		local Int is alive: LifeStrings:aliveRgb();
		local Int is deadEven: LifeStrings:deadEvenRgb();
		local Int is deadOdd: LifeStrings:deadOddRgb();
		local Int is cols: vm:board:width;
		local Int is rows: vm:board:height;
		times rows { (Int is cy)
			times cols { (Int is cx)
				local Int is bg: deadEven;
				if { vm:board:isAlive(x: cx, y: cy) } then {
					bg: alive;
				} else {
					if { (cx + cy) % 2 == 1 } then { bg: deadOdd; }
				}
				local Int is sx: boxX + cx * 2;
				local Int is sy: boxY + cy;
				if { cx == vm:cursorX && cy == vm:cursorY } then {
					buf:setCellRgb(x: sx, y: sy, ch: '[', fgRgb: LifeStrings:cursorRgb(), bgRgb: bg, bold: true);
					buf:setCellRgb(x: sx + 1, y: sy, ch: ']', fgRgb: LifeStrings:cursorRgb(), bgRgb: bg, bold: true);
				} else {
					buf:setCellRgb(x: sx, y: sy, ch: ' ', fgRgb: bg, bgRgb: bg);
					buf:setCellRgb(x: sx + 1, y: sy, ch: ' ', fgRgb: bg, bgRgb: bg);
				}
			}
		}
		# Odd widths leave one spare column; paint it per cell (a shared fillRect color would be mutated by setCellRgb).
		if { boxW % 2 == 1 } then {
			times boxH { (Int is ry)
				buf:setCellRgb(x: boxX + boxW - 1, y: boxY + ry, ch: ' ', fgRgb: deadEven, bgRgb: deadEven);
			}
		}
	}

	replace Function of Boolean is handleMouse(MouseEvent is event){
		if { !containsPoint(x: event:x, y: event:y) } then { return false; }
		local Int is cx: (event:x - boxX) / 2;
		local Int is cy: event:y - boxY;
		if { event:isWheelUp() } then {
			vm:faster();
			return true;
		}
		if { event:isWheelDown() } then {
			vm:slower();
			return true;
		}
		if { event:isLeftPress() } then {
			dragPaintAlive: vm:toggleCell(x: cx, y: cy);
			return true;
		}
		if { event:isMove() && event:button == 0 } then {
			vm:paintCell(x: cx, y: cy, alive: dragPaintAlive);
			return true;
		}
		return false;
	}
}
