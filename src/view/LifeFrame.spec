#! Package theolife:view
#! Main frame bound to [LifeViewModel]: board canvas, bottom control bar with live status title, and Help overlay.

Class of Frame is LifeFrame{
	replace [String] is namespace: ['theolife', 'view'];

	merge [[String]] is using: [
		['base', 'theo', '*'],
		['theolife', 'util', LifeStrings],
		['theolife', 'vm', LifeViewModel],
		['theolife', 'view', [BoardCanvas, HelpDialog]]
	];

	LifeViewModel is vm: LifeViewModel();
	FocusTarget is quitFocus: FocusTarget();
	FocusTarget is playFocus: FocusTarget(initial: true);
	FocusTarget is stepFocus: FocusTarget();
	FocusTarget is clearFocus: FocusTarget();
	FocusTarget is randomFocus: FocusTarget();
	FocusTarget is patternFocus: FocusTarget();
	FocusTarget is slowerFocus: FocusTarget();
	FocusTarget is fasterFocus: FocusTarget();
	FocusTarget is helpFocus: FocusTarget();
	FocusTarget is helpCloseFocus: FocusTarget(initial: true);

	Array of Button is playButtons: Array();
	Array of Dropdown is patternPickers: Array();
	Array of Button is helpButtons: Array();
	Array of Panel is bottomPanels: Array();
	Array of Overlay is helpOverlays: Array();

	replace Function is init(LifeViewModel is vm: LifeViewModel()){
		:vm: vm;
		vm:onBoardChanged: {
			invalidate();
		};
		vm:onStatusChanged: {
			syncStatus();
		};
		vm:onHelpChanged: {
			syncHelpOverlay();
		};
		playButtons: Array([
			Button(
				label: playLabel(),
				focusTarget: playFocus,
				onClick: { :vm:togglePlay(); }
			)
		]);
		patternPickers: Array([
			Dropdown(
				options: vm:patternOptions(),
				selected: LifeStrings:OPT_LOAD_PATTERN,
				focusTarget: patternFocus,
				onSelect: local Function(String is chosen){
					:vm:loadPattern(name: chosen);
				}
			)
		]);
		helpButtons: Array([
			Button(
				label: LifeStrings:ACTION_HELP,
				focusTarget: helpFocus,
				onClick: { :vm:openHelp(); }
			)
		]);
		local Overlay is hOv: Overlay(
			closeOnEsc: true,
			closeOnBackdrop: true,
			onClose: { :vm:closeHelp(); },
			content: HelpDialog:build(closeFocus: helpCloseFocus, onClose: { :vm:closeHelp(); })
		);
		helpOverlays: Array([hOv]);
		addOverlay(overlay: hOv);
	}

	local Function of String is playLabel(){
		if { vm:running } then { return LifeStrings:ACTION_PAUSE; }
		return LifeStrings:ACTION_PLAY;
	}

	local Function is syncStatus(){
		if { playButtons:length() > 0 } then {
			playButtons:get(index: 0):label: playLabel();
		}
		if { bottomPanels:length() > 0 } then {
			bottomPanels:get(index: 0):topTitle: vm:statusTitle();
		}
		invalidate();
	}

	local Function is syncHelpOverlay(){
		if { helpOverlays:length() == 0 || helpButtons:length() == 0 } then { return; }
		local Overlay is hOv: helpOverlays:get(index: 0);
		if { vm:helpOpen } then {
			if { !hOv:open } then {
				showOverlay(overlay: hOv, anchor: helpButtons:get(index: 0));
			}
		} else {
			if { hOv:open } then {
				closeOverlay(overlay: hOv);
			}
		}
	}

	replace Function of Boolean is onTick(){
		return vm:tick();
	}

	replace Function of Widget is ui(){
		local Panel is bottomPanel: Panel(
			border: true,
			padX: 1,
			padY: 0,
			topTitle: vm:statusTitle(),
			topTitleAlign: TitleAlign:RIGHT,
			child: Row(
				gap: 1,
				arrowFocus: true,
				children: Array([
					Button(
						label: LifeStrings:ACTION_QUIT,
						focusTarget: quitFocus,
						onClick: { vm:quit(); }
					),
					Spacer(weight: 1.0),
					playButtons:get(index: 0),
					Button(
						label: LifeStrings:ACTION_STEP,
						focusTarget: stepFocus,
						onClick: { vm:stepOnce(); }
					),
					Button(
						label: LifeStrings:ACTION_CLEAR,
						focusTarget: clearFocus,
						onClick: { vm:clearBoard(); }
					),
					Button(
						label: LifeStrings:ACTION_RANDOM,
						focusTarget: randomFocus,
						onClick: { vm:randomFill(); }
					),
					patternPickers:get(index: 0),
					Button(
						label: LifeStrings:ACTION_SLOWER,
						focusTarget: slowerFocus,
						onClick: { vm:slower(); }
					),
					Button(
						label: LifeStrings:ACTION_FASTER,
						focusTarget: fasterFocus,
						onClick: { vm:faster(); }
					),
					Spacer(weight: 1.0),
					helpButtons:get(index: 0)
				])
			)
		);
		bottomPanels: Array([bottomPanel]);
		return Col(
			gap: 0,
			children: Array([
				BoardCanvas(vm: vm),
				bottomPanel
			])
		);
	}

	replace Function of Boolean is onKey(KeyEvent is event){
		if { event:isUp() } then { vm:moveCursor(dx: 0, dy: -1); return true; }
		if { event:isDown() } then { vm:moveCursor(dx: 0, dy: 1); return true; }
		if { event:isLeft() } then { vm:moveCursor(dx: -1, dy: 0); return true; }
		if { event:isRight() } then { vm:moveCursor(dx: 1, dy: 0); return true; }
		if { !event:isChar() } then { return false; }
		return vm:handleShortcut(key: event:key, ctrl: event:ctrl);
	}
}
