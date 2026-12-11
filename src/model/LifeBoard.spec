#! Package theolife:model
#! Toroidal Conway's Game of Life board: cell storage, B3/S23 stepping, pattern stamping, and seeded random fill.

Class is LifeBoard{
	replace [String] is namespace: ['theolife', 'model'];

	merge [[String]] is using: [
		['theolife', 'model', Pattern]
	];

	Int is width: 0;
	Int is height: 0;
	[Int] is cells: [];
	Int is generation: 0;

	## Creates a board of [cols] x [rows] dead cells.
	replace Function is init(Int is cols: 0, Int is rows: 0){
		resize(cols: cols, rows: rows);
	}

	## Wraps [v] into `[0, n)` so the board behaves as a torus.
	local Function of Int is wrap(Int is v, Int is n){
		local Int is r: v % n;
		if { r < 0 } then { r: r + n; }
		return r;
	}

	## Returns `true` when the board has no cells at all.
	Function of Boolean is isEmpty(){ width == 0 || height == 0 }

	## Resizes to [cols] x [rows], keeping existing cells centered in the new area.
	Function is resize(Int is cols, Int is rows){
		local Int is w: if({ cols < 0 }, { 0 }, { cols });
		local Int is h: if({ rows < 0 }, { 0 }, { rows });
		local [Int] is next: [];
		repeat w * h {
			next:push(item: 0);
		}
		local Int is dx: (w - width) / 2;
		local Int is dy: (h - height) / 2;
		times height { (Int is y)
			times width { (Int is x)
				local Int is nx: x + dx;
				local Int is ny: y + dy;
				if { nx >= 0 && nx < w && ny >= 0 && ny < h } then {
					next:set(index: ny * w + nx, item: cells:get(index: y * width + x));
				}
			}
		}
		width: w;
		height: h;
		cells: next;
	}

	## Returns `true` when the cell at ([x], [y]) is alive (coordinates wrap).
	Function of Boolean is isAlive(Int is x, Int is y){
		if { isEmpty() } then { return false; }
		return cells:get(index: wrap(v: y, n: height) * width + wrap(v: x, n: width)) == 1;
	}

	## Sets the cell at ([x], [y]) to [alive] (coordinates wrap).
	Function is setAlive(Int is x, Int is y, Boolean is alive){
		if { isEmpty() } then { return; }
		local Int is v: if({ alive }, { 1 }, { 0 });
		cells:set(index: wrap(v: y, n: height) * width + wrap(v: x, n: width), item: v);
	}

	## Flips the cell at ([x], [y]) and returns its new state.
	Function of Boolean is toggle(Int is x, Int is y){
		local Boolean is next: !isAlive(x: x, y: y);
		setAlive(x: x, y: y, alive: next);
		return next;
	}

	## Counts the live cells.
	Function of Int is population(){
		local Int is total: 0;
		times cells:length() { (Int is i)
			total: total + cells:get(index: i);
		}
		return total;
	}

	## Kills every cell and resets the generation counter.
	Function is clear(){
		times cells:length() { (Int is i)
			cells:set(index: i, item: 0);
		}
		generation: 0;
	}

	## Fills the board so roughly [percent]% of cells are alive, reproducibly from [seed].
	Function is randomize(Int is seed, Int is percent: 25){
		local Int is state: seed % 2147483648;
		if { state < 0 } then { state: state + 2147483648; }
		times cells:length() { (Int is i)
			state: (state * 1103515245 + 12345) % 2147483648;
			local Int is roll: (state / 65536) % 100;
			cells:set(index: i, item: if({ roll < percent }, { 1 }, { 0 }));
		}
		generation: 0;
	}

	## Adds the live cells of [pattern] with its center at ([cx], [cy]); existing cells stay.
	Function is stamp(Pattern is pattern, Int is cx, Int is cy){
		local Int is left: cx - pattern:patternWidth() / 2;
		local Int is top: cy - pattern:patternHeight() / 2;
		times pattern:patternHeight() { (Int is py)
			local String is row: pattern:rows:get(index: py);
			times row:length() { (Int is px)
				if { row:byteAt(index: px, default: 46) == 79 } then {
					setAlive(x: left + px, y: top + py, alive: true);
				}
			}
		}
	}

	## Advances one generation using the B3/S23 rules on a wrapping (toroidal) board.
	Function is step(){
		if { isEmpty() } then { return; }
		local [Int] is next: [];
		times height { (Int is y)
			local Int is up: ((y + height - 1) % height) * width;
			local Int is mid: y * width;
			local Int is down: ((y + 1) % height) * width;
			times width { (Int is x)
				local Int is left: (x + width - 1) % width;
				local Int is right: (x + 1) % width;
				local Int is n: cells:get(index: up + left) + cells:get(index: up + x) + cells:get(index: up + right);
				n: n + cells:get(index: mid + left) + cells:get(index: mid + right);
				n: n + cells:get(index: down + left) + cells:get(index: down + x) + cells:get(index: down + right);
				local Int is here: cells:get(index: mid + x);
				next:push(item: if({ n == 3 || (n == 2 && here == 1) }, { 1 }, { 0 }));
			}
		}
		cells: next;
		generation: generation + 1;
	}
}
