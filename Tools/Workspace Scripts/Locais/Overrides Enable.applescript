-- QLab Scripts 1.9.3 | one dispatch per hotkey and action
set qsLib to load script file ((path to library folder from user domain as text) & "Script Libraries:Qlab:Applescript Utilities.scpt")
set qsEvent to qsLib's beginAction(5, true, false, "Inline: Overrides Enable")
if qsEvent is missing value then return
set qsDestination to item 3 of qsEvent
-- @hotkey ⇧⌃⌥O
tell application id "com.figure53.QLab.5"
	#musical midi output
	set midi output enabled of overrides to true
	
	#msc output
	set msc output enabled of overrides to true
	
	#sysex output
	set sysex output enabled of overrides to true
	
	#osc output
	set osc output enabled of overrides to true
	
	(*
	#local network output
	set network local output enabled of overrides to true
	*)
	
	#timecode output
	set timecode output enabled of overrides to true
	
	#musical midi input
	set midi input enabled of overrides to true
	
	#msc input
	set msc input enabled of overrides to true
	
	#sysex input
	set sysex input enabled of overrides to true
	
	#osc input
	set osc input enabled of overrides to true
	
	(*
	#local network input
	set network local input enabled of overrides to true
	*)
	
	#timecode input
	set timecode input enabled of overrides to true
	
end tell