property SCRIPT_ID : "qlab.recall.cue-expiration-status"
property SCRIPT_VERSION : "1.4.0"
property SEPARATE_PROCESS : true
property QLAB_COMPATIBILITY : "5"
property SCRIPT_DESCRIPTION : "Cue Expiration status"
set rootDir to POSIX path of (path to library folder from user domain)
set enginePath to rootDir & "Script Libraries/Qlab/V5/Tools/exp-engine.pl"
tell application id "com.figure53.QLab.5"
	if (count workspaces) is not 1 then error "Open exactly one workspace."
	set wsKey to unique id of first workspace
end tell
set msg to do shell script ("/usr/bin/perl " & quoted form of enginePath & " status " & quoted form of wsKey)
display notification msg with title "Cue Expiration"
return msg
