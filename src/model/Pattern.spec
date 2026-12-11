#! Package theolife:model
#! Named Game of Life starting pattern stored as plaintext rows (`O` = alive, `.` = dead).

Class is Pattern{
	replace [String] is namespace: ['theolife', 'model'];

	String is name: '';
	[String] is rows: [];

	## Width of the widest row, in cells.
	Function of Int is patternWidth(){
		local Int is widest: 0;
		times rows:length() { (Int is i)
			local Int is len: rows:get(index: i):length();
			if { len > widest } then { widest: len; }
		}
		return widest;
	}

	## Number of rows, in cells.
	Function of Int is patternHeight(){ rows:length() }
}
