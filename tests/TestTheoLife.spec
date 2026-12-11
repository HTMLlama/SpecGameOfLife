#! specunit: suite

Class of SpecUnitTest is TestTheoLife{
	replace [String] is namespace: ['theolife', 'tests'];

	merge [[String]] is using: [
		['specunit', [SpecUnitTest, as Assert()]],
		['base', 'theo', '*'],
		['theolife', 'model', [LifeBoard, Pattern, PatternLibrary]],
		['theolife', 'util', LifeStrings],
		['theolife', 'vm', LifeViewModel],
		['theolife', 'view', LifeFrame]
	];

	local Function of Pattern is patternNamed(String is name){
		local [Pattern] is all: PatternLibrary:all();
		local Pattern is found: all:get(index: 0);
		times all:length() { (Int is i)
			if { all:get(index: i):name == name } then { found: all:get(index: i); }
		}
		return found;
	}

	## Live cells as a sorted "x,y;" signature, shifted by ([dx], [dy]) so shapes can be compared after moving.
	local Function of String is signature(LifeBoard is board, Int is dx: 0, Int is dy: 0){
		local Array of String is parts: Array();
		times board:height { (Int is y)
			times board:width { (Int is x)
				if { board:isAlive(x: x + dx, y: y + dy) } then {
					parts:add(item: "{{x}},{{y}}");
				}
			}
		}
		return parts:join(separator: ';');
	}

	Function is testBlockIsStillLife(){
		local LifeBoard is board: LifeBoard(cols: 6, rows: 6);
		board:setAlive(x: 2, y: 2, alive: true);
		board:setAlive(x: 3, y: 2, alive: true);
		board:setAlive(x: 2, y: 3, alive: true);
		board:setAlive(x: 3, y: 3, alive: true);
		local String is before: signature(board: board);
		board:step();
		Assert:areEqualString(before, signature(board: board));
		Assert:areEqualInt(1, board:generation);
	}

	Function is testBlinkerOscillates(){
		local LifeBoard is board: LifeBoard(cols: 7, rows: 7);
		board:setAlive(x: 2, y: 3, alive: true);
		board:setAlive(x: 3, y: 3, alive: true);
		board:setAlive(x: 4, y: 3, alive: true);
		local String is horizontal: signature(board: board);
		board:step();
		Assert:isTrue(board:isAlive(x: 3, y: 2));
		Assert:isTrue(board:isAlive(x: 3, y: 4));
		Assert:isFalse(board:isAlive(x: 2, y: 3));
		Assert:areEqualInt(3, board:population());
		board:step();
		Assert:areEqualString(horizontal, signature(board: board));
	}

	Function is testGliderMovesDiagonally(){
		local LifeBoard is board: LifeBoard(cols: 20, rows: 20);
		board:stamp(pattern: patternNamed(name: 'Glider'), cx: 5, cy: 5);
		local String is start: signature(board: board);
		repeat 4 {
			board:step();
		}
		Assert:areEqualInt(5, board:population());
		Assert:areEqualString(start, signature(board: board, dx: 1, dy: 1));
	}

	Function is testGliderWrapsAroundTorus(){
		local LifeBoard is board: LifeBoard(cols: 8, rows: 8);
		board:stamp(pattern: patternNamed(name: 'Glider'), cx: 1, cy: 1);
		local String is start: signature(board: board);
		repeat 32 {
			board:step();
		}
		Assert:areEqualInt(5, board:population());
		Assert:areEqualString(start, signature(board: board));
	}

	Function is testPulsarHasPeriodThree(){
		local LifeBoard is board: LifeBoard(cols: 21, rows: 21);
		board:stamp(pattern: patternNamed(name: 'Pulsar'), cx: 10, cy: 10);
		Assert:areEqualInt(48, board:population());
		local String is start: signature(board: board);
		board:step();
		Assert:isTrue(signature(board: board) != start);
		board:step();
		board:step();
		Assert:areEqualString(start, signature(board: board));
	}

	Function is testGosperGunEmitsGlider(){
		local LifeBoard is board: LifeBoard(cols: 80, rows: 40);
		board:stamp(pattern: patternNamed(name: 'Gosper Gun'), cx: 20, cy: 6);
		Assert:areEqualInt(36, board:population());
		repeat 30 {
			board:step();
		}
		Assert:areEqualInt(41, board:population());
	}

	Function is testAllPatternsFitAndAreNonEmpty(){
		local [Pattern] is all: PatternLibrary:all();
		Assert:areEqualInt(8, all:length());
		times all:length() { (Int is i)
			local Pattern is p: all:get(index: i);
			local LifeBoard is board: LifeBoard(cols: 40, rows: 20);
			board:stamp(pattern: p, cx: 20, cy: 10);
			Assert:isTrue(board:population() > 0);
			Assert:isTrue(p:patternWidth() <= 40);
		}
	}

	Function is testResizeKeepsCellsCentered(){
		local LifeBoard is board: LifeBoard(cols: 4, rows: 4);
		board:setAlive(x: 1, y: 1, alive: true);
		board:resize(cols: 8, rows: 6);
		Assert:areEqualInt(8, board:width);
		Assert:areEqualInt(6, board:height);
		Assert:areEqualInt(1, board:population());
		Assert:isTrue(board:isAlive(x: 3, y: 2));
	}

	Function is testRandomizeIsSeededAndRoughlyDense(){
		local LifeBoard is a: LifeBoard(cols: 50, rows: 40);
		local LifeBoard is b: LifeBoard(cols: 50, rows: 40);
		a:randomize(seed: 12345, percent: 30);
		b:randomize(seed: 12345, percent: 30);
		Assert:areEqualString(signature(board: a), signature(board: b));
		local Int is pop: a:population();
		Assert:isTrue(pop > 400 && pop < 800);
		a:clear();
		Assert:areEqualInt(0, a:population());
		Assert:areEqualInt(0, a:generation);
	}

	Function is testViewModelControls(){
		local Boolean is quitCalled: false;
		local LifeViewModel is vm: LifeViewModel(onQuit: { quitCalled: true; });
		vm:ensureBoardSize(cols: 30, rows: 20);
		Assert:isTrue(vm:seeded);
		Assert:isTrue(vm:board:population() > 0);
		Assert:isTrue(vm:running);

		Assert:isTrue(vm:handleShortcut(key: ' ', ctrl: false));
		Assert:isFalse(vm:running);
		Assert:isTrue(vm:handleShortcut(key: 'n', ctrl: false));
		Assert:areEqualInt(1, vm:board:generation);

		Assert:isTrue(vm:handleShortcut(key: 'c', ctrl: false));
		Assert:areEqualInt(0, vm:board:population());
		Assert:isTrue(vm:handleShortcut(key: 'x', ctrl: false));
		Assert:isTrue(vm:board:isAlive(x: 15, y: 10));

		vm:loadPattern(name: 'Pulsar');
		Assert:areEqualInt(48, vm:board:population());
		Assert:isTrue(vm:currentPattern():name == 'Pulsar');
		Assert:isTrue(vm:handleShortcut(key: ']', ctrl: false));
		Assert:isTrue(vm:currentPattern():name == 'Pentadecathlon');

		local Int is start: vm:speedIndex;
		repeat 20 {
			vm:faster();
		}
		Assert:areEqualInt(LifeStrings:speedIntervalsMs():length() - 1, vm:speedIndex);
		repeat 20 {
			vm:slower();
		}
		Assert:areEqualInt(0, vm:speedIndex);
		Assert:isTrue(start > 0);

		vm:moveCursor(dx: -16, dy: 0);
		Assert:areEqualInt(29, vm:cursorX);

		Assert:isTrue(vm:handleShortcut(key: 'Q', ctrl: false));
		Assert:isTrue(quitCalled);
		quitCalled: false;
		Assert:isTrue(vm:handleShortcut(key: 'c', ctrl: true));
		Assert:isTrue(quitCalled);
		Assert:isFalse(vm:handleShortcut(key: 'x', ctrl: true));
	}

	Function is testLoadPatternMenuLoadsSelection(){
		local LifeViewModel is vm: LifeViewModel();
		local LifeFrame is frame: LifeFrame(vm: vm);
		frame:layout(x: 0, y: 0, w: 80, h: 24);
		vm:setRunning(enabled: false);

		local Dropdown is picker: frame:patternPickers:get(index: 0);
		picker:openMenu();
		Assert:isTrue(frame:handleKey(event: KeyEvent(kind: KeyKind:DOWN)));
		Assert:isTrue(frame:handleKey(event: KeyEvent(kind: KeyKind:DOWN)));
		Assert:isTrue(frame:handleKey(event: KeyEvent(kind: KeyKind:ENTER)));
		Assert:isFalse(picker:isOpen());
		Assert:isTrue(vm:currentPattern():name == 'Lightweight Ship');
		Assert:areEqualInt(9, vm:board:population());
	}

	Function is testFrameRendersBoardAndStatus(){
		local LifeViewModel is vm: LifeViewModel();
		local LifeFrame is frame: LifeFrame(vm: vm);
		frame:layout(x: 0, y: 0, w: 80, h: 24);
		Assert:areEqualInt(40, vm:board:width);
		Assert:areEqualInt(21, vm:board:height);

		vm:loadPattern(name: 'Glider');
		vm:setRunning(enabled: false);
		local TheoBuffer is buf: TheoBuffer(width: 80, height: 24);
		local TheoRenderer is renderer: TheoRenderer();
		frame:layout(x: 0, y: 0, w: 80, h: 24);
		frame:paint(buf: buf, renderer: renderer);

		local String is statusRow: buf:rowText(y: 21);
		Assert:isTrue(statusRow:contains(needle: 'Pop 5'));
		Assert:isTrue(statusRow:contains(needle: 'Paused'));
		Assert:isTrue(buf:rowText(y: 22):contains(needle: 'Play'));

		local Int is alive: LifeStrings:aliveRgb();
		local TheoCell is liveCell: buf:cellAt(x: 20 * 2 + 1, y: 9);
		Assert:areEqualInt(alive, (liveCell:bg:c1 << 16) | (liveCell:bg:c2 << 8) | liveCell:bg:c3);
		local TheoCell is deadCell: buf:cellAt(x: 0, y: 0);
		Assert:areEqualInt(LifeStrings:deadEvenRgb(), (deadCell:bg:c1 << 16) | (deadCell:bg:c2 << 8) | deadCell:bg:c3);
		Assert:isTrue(buf:cellAt(x: 40, y: 10):ch == '[');

		Assert:isTrue(frame:handleKey(event: KeyEvent(kind: KeyKind:RIGHT)));
		Assert:areEqualInt(21, vm:cursorX);
		Assert:isTrue(frame:handleKey(event: KeyEvent(kind: KeyKind:CHAR, key: 'h')));
		Assert:isTrue(vm:helpOpen);
		Assert:isTrue(frame:hasBlockingOverlay());
		Assert:isTrue(frame:handleKey(event: KeyEvent(kind: KeyKind:ESC)));
		Assert:isFalse(vm:helpOpen);
	}
}
