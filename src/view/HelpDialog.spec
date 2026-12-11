#! Package theolife:view
#! Centered Help dialog widget showing the rules of Life and every control.

Class is HelpDialog{
	replace [String] is namespace: ['theolife', 'view'];

	merge [[String]] is using: [
		['base', 'theo', '*'],
		['theolife', 'util', LifeStrings]
	];

	held Function of Widget is build(FocusTarget is closeFocus, Function is onClose){
		return Center(
			child: Surface(
				child: Panel(
					border: true,
					padX: 2,
					padY: 1,
					topTitle: LifeStrings:HELP_TITLE,
					topTitleAlign: TitleAlign:CENTER,
					child: Col(
						gap: 0,
						children: Array([
							TextLine(value: LifeStrings:HELP_ABOUT_HDR, bold: true),
							TextLine(value: LifeStrings:HELP_ABOUT_1),
							TextLine(value: LifeStrings:HELP_ABOUT_2),
							TextLine(value: LifeStrings:HELP_ABOUT_3),
							TextLine(value: ''),
							TextLine(value: LifeStrings:HELP_KEYS_HDR, bold: true),
							TextLine(value: LifeStrings:HELP_KEY_PLAY),
							TextLine(value: LifeStrings:HELP_KEY_STEP),
							TextLine(value: LifeStrings:HELP_KEY_CURSOR),
							TextLine(value: LifeStrings:HELP_KEY_TOGGLE),
							TextLine(value: LifeStrings:HELP_KEY_STAMP),
							TextLine(value: LifeStrings:HELP_KEY_CYCLE),
							TextLine(value: LifeStrings:HELP_KEY_CLEAR),
							TextLine(value: LifeStrings:HELP_KEY_SPEED),
							TextLine(value: LifeStrings:HELP_KEY_MOUSE),
							TextLine(value: LifeStrings:HELP_KEY_HELP),
							TextLine(value: LifeStrings:HELP_KEY_QUIT),
							TextLine(value: LifeStrings:HELP_KEY_NAV),
							TextLine(value: ''),
							Row(
								children: Array([
									Spacer(weight: 1.0),
									Button(
										label: LifeStrings:ACTION_CLOSE,
										focusTarget: closeFocus,
										onClick: onClose
									),
									Spacer(weight: 1.0)
								])
							)
						])
					)
				)
			)
		);
	}
}
