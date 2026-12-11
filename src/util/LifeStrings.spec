#! Package theolife:util
#! Shared UI labels, colors, speeds, and Help dialog copy for TheoLife.

Class is LifeStrings{
	replace [String] is namespace: ['theolife', 'util'];

	held String is ACTION_QUIT: ' Quit ';
	held String is ACTION_PLAY: ' Play  ';
	held String is ACTION_PAUSE: ' Pause ';
	held String is ACTION_STEP: ' Step ';
	held String is ACTION_CLEAR: ' Clear ';
	held String is ACTION_RANDOM: ' Random ';
	held String is ACTION_SLOWER: ' - ';
	held String is ACTION_FASTER: ' + ';
	held String is ACTION_HELP: ' Help ';
	held String is ACTION_CLOSE: ' Close ';
	held String is OPT_LOAD_PATTERN: 'Load Pattern';
	held String is STATE_RUNNING: 'Running';
	held String is STATE_PAUSED: 'Paused';

	held String is HELP_TITLE: ' TheoLife Help ';
	held String is HELP_ABOUT_HDR: "About TheoLife";
	held String is HELP_ABOUT_1: "Conway's Game of Life in the terminal, built with Spec & Theo.";
	held String is HELP_ABOUT_2: 'A live cell with 2 or 3 live neighbours survives; a dead cell';
	held String is HELP_ABOUT_3: 'with exactly 3 comes alive. The board wraps at every edge.';
	held String is HELP_KEYS_HDR: 'Controls';
	held String is HELP_KEY_PLAY: 'Space           Play / Pause';
	held String is HELP_KEY_STEP: 'N               Step One Generation';
	held String is HELP_KEY_CURSOR: 'Arrow Keys      Move Cursor';
	held String is HELP_KEY_TOGGLE: 'X               Toggle Cell Under Cursor';
	held String is HELP_KEY_STAMP: 'P               Stamp Current Pattern At Cursor';
	held String is HELP_KEY_CYCLE: '[ / ]           Previous / Next Pattern';
	held String is HELP_KEY_CLEAR: 'C / R           Clear / Random Fill';
	held String is HELP_KEY_SPEED: '- / +           Slower / Faster';
	held String is HELP_KEY_MOUSE: 'Mouse           Click Toggles, Drag Paints, Wheel Speed';
	held String is HELP_KEY_HELP: 'H or ?          Open This Help Dialog';
	held String is HELP_KEY_QUIT: 'Q or Ctrl+C     Quit';
	held String is HELP_KEY_NAV: 'Tab / Esc       Cycle Focus / Close Dialog or Menu';

	## Packs [r], [g], [b] channels into a 24-bit RGB integer.
	held Function of Int is rgb(Int is r, Int is g, Int is b){ (r << 16) | (g << 8) | b }

	## Milliseconds between generations for each speed level, slowest first.
	held Function of [Int] is speedIntervalsMs(){ [1000, 500, 250, 125, 60, 30, 15] }

	## Speed level used at startup (index into [speedIntervalsMs]).
	held Function of Int is defaultSpeedIndex(){ 3 }

	## Percentage of cells alive after a random fill.
	held Function of Int is randomFillPercent(){ 28 }

	## Packed RGB color of a live cell.
	held Function of Int is aliveRgb(){ LifeStrings:rgb(r: 80, g: 220, b: 120) }

	## Packed RGB color of a dead cell on even squares.
	held Function of Int is deadEvenRgb(){ LifeStrings:rgb(r: 18, g: 20, b: 26) }

	## Packed RGB color of a dead cell on odd squares (subtle checkerboard).
	held Function of Int is deadOddRgb(){ LifeStrings:rgb(r: 24, g: 27, b: 35) }

	## Packed RGB color of the cursor brackets.
	held Function of Int is cursorRgb(){ LifeStrings:rgb(r: 255, g: 210, b: 0) }
}
