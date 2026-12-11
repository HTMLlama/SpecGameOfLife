#! Package theolife:vm
#! ViewModel owning the [LifeBoard], play/pause timing, speed, cursor, selected [Pattern], and Help dialog state.

Class is LifeViewModel{
	replace [String] is namespace: ['theolife', 'vm'];

	merge [[String]] is using: [
		['theolife', 'model', [LifeBoard, Pattern, PatternLibrary]],
		['theolife', 'util', LifeStrings],
		['base', 'sys', as Time()]
	];

	LifeBoard is board: LifeBoard();
	[Pattern] is patterns: PatternLibrary:all();
	Boolean is running: true;
	Boolean is seeded: false;
	Boolean is helpOpen: false;
	Int is speedIndex: LifeStrings:defaultSpeedIndex();
	Int is lastStepMs: 0;
	Int is cursorX: 0;
	Int is cursorY: 0;
	Int is patternIndex: 0;

	Function is onBoardChanged: {};
	Function is onStatusChanged: {};
	Function is onHelpChanged: {};
	Function is onQuit: {};

	## Names for the pattern picker, led by a placeholder entry.
	Function of [String] is patternOptions(){
		local [String] is out: [LifeStrings:OPT_LOAD_PATTERN];
		times patterns:length() { (Int is i)
			out:push(item: patterns:get(index: i):name);
		}
		return out;
	}

	## The pattern stamped by [stampAtCursor].
	Function of Pattern is currentPattern(){ patterns:get(index: patternIndex) }

	## Milliseconds between generations at the current speed.
	Function of Int is intervalMs(){ LifeStrings:speedIntervalsMs():get(index: speedIndex) }

	## Status line: generation, population, speed, and run state.
	Function of String is statusTitle(){
		local Int is perSec: 1000 / intervalMs();
		local String is state: if({ running }, { LifeStrings:STATE_RUNNING }, { LifeStrings:STATE_PAUSED });
		return " Gen {{board:generation}} | Pop {{board:population()}} | {{perSec}} gen/s | {{currentPattern():name}} | {{state}} ";
	}

	local Function is boardChanged(){
		onBoardChanged();
		onStatusChanged();
	}

	## Matches the board to a [cols] x [rows] canvas; the first sizing seeds a random soup.
	Function is ensureBoardSize(Int is cols, Int is rows){
		if { cols == board:width && rows == board:height } then { return; }
		board:resize(cols: cols, rows: rows);
		if { !seeded && !board:isEmpty() } then {
			board:randomize(seed: monotonicNs(), percent: LifeStrings:randomFillPercent());
			cursorX: cols / 2;
			cursorY: rows / 2;
			seeded: true;
		}
		clampCursor();
		onStatusChanged();
	}

	local Function is clampCursor(){
		if { board:isEmpty() } then {
			cursorX: 0;
			cursorY: 0;
			return;
		}
		if { cursorX < 0 } then { cursorX: 0; }
		if { cursorY < 0 } then { cursorY: 0; }
		if { cursorX >= board:width } then { cursorX: board:width - 1; }
		if { cursorY >= board:height } then { cursorY: board:height - 1; }
	}

	## Called every UI tick; advances a generation when running and due. Returns `true` to redraw.
	Function of Boolean is tick(){
		if { !running || board:isEmpty() } then { return false; }
		local Int is nowMs: monotonicMs();
		if { lastStepMs > 0 && (nowMs - lastStepMs) < intervalMs() } then { return false; }
		lastStepMs: nowMs;
		board:step();
		boardChanged();
		return true;
	}

	Function is setRunning(Boolean is enabled){
		if { running == enabled } then { return; }
		running: enabled;
		lastStepMs: 0;
		boardChanged();
	}

	Function is togglePlay(){
		setRunning(enabled: !running);
	}

	## Pauses and advances exactly one generation.
	Function is stepOnce(){
		running: false;
		board:step();
		boardChanged();
	}

	Function is clearBoard(){
		board:clear();
		boardChanged();
	}

	Function is randomFill(){
		board:randomize(seed: monotonicNs(), percent: LifeStrings:randomFillPercent());
		boardChanged();
	}

	Function is slower(){
		if { speedIndex > 0 } then { speedIndex: speedIndex - 1; }
		onStatusChanged();
	}

	Function is faster(){
		if { speedIndex < LifeStrings:speedIntervalsMs():length() - 1 } then { speedIndex: speedIndex + 1; }
		onStatusChanged();
	}

	Function is moveCursor(Int is dx, Int is dy){
		if { board:isEmpty() } then { return; }
		cursorX: (cursorX + dx + board:width) % board:width;
		cursorY: (cursorY + dy + board:height) % board:height;
		onBoardChanged();
	}

	## Moves the cursor to ([x], [y]) and flips that cell, returning its new state.
	Function of Boolean is toggleCell(Int is x, Int is y){
		cursorX: x;
		cursorY: y;
		clampCursor();
		local Boolean is alive: board:toggle(x: cursorX, y: cursorY);
		boardChanged();
		return alive;
	}

	## Sets the cell at ([x], [y]) to [alive] and moves the cursor there (mouse drag painting).
	Function is paintCell(Int is x, Int is y, Boolean is alive){
		if { x < 0 || y < 0 || x >= board:width || y >= board:height } then { return; }
		cursorX: x;
		cursorY: y;
		if { board:isAlive(x: x, y: y) == alive } then { return; }
		board:setAlive(x: x, y: y, alive: alive);
		boardChanged();
	}

	Function is toggleAtCursor(){
		toggleCell(x: cursorX, y: cursorY);
	}

	Function is stampAtCursor(){
		board:stamp(pattern: currentPattern(), cx: cursorX, cy: cursorY);
		boardChanged();
	}

	Function is cyclePattern(Int is delta){
		local Int is n: patterns:length();
		patternIndex: (patternIndex + delta + n) % n;
		onStatusChanged();
	}

	## Selects the pattern called [name], clears the board, and centers the pattern on it.
	Function is loadPattern(String is name){
		local Int is found: -1;
		times patterns:length() { (Int is i)
			if { patterns:get(index: i):name == name } then { found: i; }
		}
		if { found < 0 } then { return; }
		patternIndex: found;
		board:clear();
		cursorX: board:width / 2;
		cursorY: board:height / 2;
		board:stamp(pattern: currentPattern(), cx: cursorX, cy: cursorY);
		boardChanged();
	}

	Function is openHelp(){
		if { helpOpen } then { return; }
		helpOpen: true;
		onHelpChanged();
	}

	Function is closeHelp(){
		if { !helpOpen } then { return; }
		helpOpen: false;
		onHelpChanged();
	}

	Function is quit(){
		onQuit();
	}

	## Maps a printable [key] (with [ctrl]) to an action. Returns `true` when handled.
	Function of Boolean is handleShortcut(String is key, Boolean is ctrl){
		local String is k: key:toLower();
		if { k == 'q' || (ctrl && k == 'c') } then { quit(); return true; }
		if { ctrl } then { return false; }
		if { k == ' ' } then { togglePlay(); return true; }
		if { k == 'n' || k == '.' } then { stepOnce(); return true; }
		if { k == 'x' } then { toggleAtCursor(); return true; }
		if { k == 'p' } then { stampAtCursor(); return true; }
		if { k == '[' } then { cyclePattern(delta: -1); return true; }
		if { k == ']' } then { cyclePattern(delta: 1); return true; }
		if { k == 'c' } then { clearBoard(); return true; }
		if { k == 'r' } then { randomFill(); return true; }
		if { k == '-' || k == '_' } then { slower(); return true; }
		if { k == '+' || k == '=' } then { faster(); return true; }
		if { k == 'h' || k == '?' } then { openHelp(); return true; }
		return false;
	}
}
