#! Package theolife
#! CLI entry point for TheoLife: Conway's Game of Life in the terminal, built with Theo.

Class is TheoLife{
	replace [String] is namespace: ['theolife'];

	merge [[String]] is using: [
		['base', 'cli', Cli],
		['base', 'theo', [TheoApp, TheoScreen, TheoTheme]],
		['base', 'struct', Map],
		['theolife', 'vm', LifeViewModel],
		['theolife', 'view', LifeFrame]
	];

	replace Function is init(Map of String is args){
		Cli():parseOrExit();
		local TheoApp is app: TheoApp(theme: TheoTheme());
		local LifeViewModel is vm: LifeViewModel(onQuit: { app:quit(); });
		local LifeFrame is mainFrame: LifeFrame(vm: vm);
		local TheoScreen is screen: TheoScreen(root: mainFrame);
		app:run(screen: screen);
	}
}
