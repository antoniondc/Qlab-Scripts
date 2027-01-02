use framework "Foundation"
use scripting additions
on run argv
	set mgr to (load script ((POSIX file (item 1 of argv)) as alias))
	if (mgr's processFlag("SCRIPT_VERSION: 1" & linefeed & "SEPARATE_PROCESS: false")) is not 0 then error "false"
	if (mgr's processFlag("SEPARATE_PROCESS: true")) is not 1 then error "true"
	if (mgr's processFlag("No metadata")) is not missing value then error "missing"
	repeat with bad in {"SEPARATE_PROCESS: yes", "SEPARATE_PROCESS: true" & return & "SEPARATE_PROCESS: false"}
		try
			mgr's processFlag(contents of bad)
			error "accepted invalid metadata" number 999
		on error msg number n
			if n is 999 then error msg
		end try
	end repeat
	if (mgr's embeddedFlag("return 42" & return & "property SEPARATE_PROCESS : false")) is not 0 then error "embedded" 
	if (mgr's accessIssue(-1719, "Invalid index")) is not "" then error "index"
	if (mgr's accessIssue(-1743, "")) is not "Privacy_Automation" then error "automation"
	if (mgr's accessIssue(-25211, "")) is not "Privacy_Accessibility" then error "AX"
	set sampleSource to "property SEPARATE_PROCESS : false"
	if mgr's syncProcess then error "Expected opt-in"
	if (mgr's desiredProcess("SEPARATE_PROCESS: true", sampleSource, true)) is not missing value then error "Disabled mode"
	set mgr's syncProcess to true
	if (mgr's desiredProcess("", sampleSource, true)) is not 0 then error "Embedded"
	if (mgr's desiredProcess("SEPARATE_PROCESS: true", sampleSource, false)) is not 1 then error "Linked"
	if (mgr's desiredProcess("", "", true)) is not missing value then error "Absent"
	if (mgr's tabAction(false, false, 0, 1)) is not "press" then error "Initial press"
	if (mgr's tabAction(false, true, 0, 1)) is not "wait" then error "Await redraw"
	repeat with i from 0 to 1
		if (mgr's tabAction(false, true, i, 2)) is not "advance" then error "Menu fallback"
	end repeat
	if (mgr's tabAction(true, true, 1, 3)) is not "wait" then error "Stay on Script"
	if (mgr's tabAction(false, true, 2, 3)) is not "wait" then error "Bounded fallback"
	return "PASS"
end run
