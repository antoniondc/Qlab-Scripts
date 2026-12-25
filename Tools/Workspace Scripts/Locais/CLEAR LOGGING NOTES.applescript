-- QLab Scripts 1.9.3 | one dispatch per hotkey and action
set qsLib to load script file ((path to library folder from user domain as text) & "Script Libraries:Qlab:Applescript Utilities.scpt")
set qsEvent to qsLib's beginAction(5, true, false, "Inline: CLEAR LOGGING NOTES")
if qsEvent is missing value then return
set qsDestination to item 3 of qsEvent
(*
Tested with QLab v3.2.14 Oct 2018
Please report any issues to robotlightsyou@gmail.com with subject "QLAB 3 template issues"
*)

--Will not work if a cue list is highlighted


if not (qsLib's isWorkspaceFrontmost(qsEvent)) then return
tell application "System Events"
	
	keystroke "a" using command down
	delay 0.2
	
end tell

tell application id "com.figure53.QLab.5" to tell qsDestination
	repeat with eachQ in (selected as list)
		if q number of eachQ starts with "LOG" then
			
			try
				set notes of eachQ to ""
			end try
		end if
	end repeat
	
	set selected to cue "LOG.T"
	
	if not (qsLib's isWorkspaceFrontmost(qsEvent)) then return
tell application "System Events"
		keystroke "a" using command down
		delay 0.2
	end tell
	
	repeat with eachQ in (selected as list)
		if q number of eachQ starts with "LOG" then
			
			try
				set notes of eachQ to ""
			end try
		end if
	end repeat
	
end tell
