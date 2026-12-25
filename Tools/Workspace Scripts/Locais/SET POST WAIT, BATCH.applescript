-- QLab Scripts 1.9.3 | one dispatch per hotkey and action
set qsLib to load script file ((path to library folder from user domain as text) & "Script Libraries:Qlab:Applescript Utilities.scpt")
set qsEvent to qsLib's beginAction(5, true, false, "Inline: SET POST WAIT, BATCH")
if qsEvent is missing value then return
set qsDestination to item 3 of qsEvent
(*
Tested with QLab v3.2.14 Oct 2018
Please report any issues to robotlightsyou@gmail.com with subject "QLAB 3 template issues"

Original from Rich Walsh template.*)

tell application id "com.figure53.QLab.5" to tell qsDestination
	
	-- Declarations
	global dialogTitle
	set dialogTitle to "Batch adjust Post Wait"
	
	-- Get the continue mode required
	set theText to {text returned} of (display dialog ¬
		"Set Post Wait of selected cues to (return an empty string to cancel):" with title dialogTitle with icon 1 ¬
		default answer "")
	
	-- Check for cancel
	if theText is "" then
		error number -128
	end if
	
	-- Adjust the cues
	repeat with eachCue in (selected as list)
		set post wait of eachCue to theText
	end repeat
	
end tell
