#! Package theolife:model
#! Catalog of classic Game of Life patterns: spaceships, oscillators, methuselahs, and the Gosper glider gun.

Class is PatternLibrary{
	replace [String] is namespace: ['theolife', 'model'];

	merge [[String]] is using: [
		['theolife', 'model', Pattern]
	];

	## All built-in patterns, in menu order.
	held Function of [Pattern] is all(){
		[
			Pattern(name: 'Glider', rows: [
				'.O.',
				'..O',
				'OOO'
			]),
			Pattern(name: 'Lightweight Ship', rows: [
				'.O..O',
				'O....',
				'O...O',
				'OOOO.'
			]),
			Pattern(name: 'Pulsar', rows: [
				'..OOO...OOO..',
				'.............',
				'O....O.O....O',
				'O....O.O....O',
				'O....O.O....O',
				'..OOO...OOO..',
				'.............',
				'..OOO...OOO..',
				'O....O.O....O',
				'O....O.O....O',
				'O....O.O....O',
				'.............',
				'..OOO...OOO..'
			]),
			Pattern(name: 'Pentadecathlon', rows: [
				'..O....O..',
				'OO.OOOO.OO',
				'..O....O..'
			]),
			Pattern(name: 'R-pentomino', rows: [
				'.OO',
				'OO.',
				'.O.'
			]),
			Pattern(name: 'Acorn', rows: [
				'.O.....',
				'...O...',
				'OO..OOO'
			]),
			Pattern(name: 'Diehard', rows: [
				'......O.',
				'OO......',
				'.O...OOO'
			]),
			Pattern(name: 'Gosper Gun', rows: [
				'........................O...........',
				'......................O.O...........',
				'............OO......OO............OO',
				'...........O...O....OO............OO',
				'OO........O.....O...OO..............',
				'OO........O...O.OO....O.O...........',
				'..........O.....O.......O...........',
				'...........O...O....................',
				'............OO......................'
			])
		]
	}
}
