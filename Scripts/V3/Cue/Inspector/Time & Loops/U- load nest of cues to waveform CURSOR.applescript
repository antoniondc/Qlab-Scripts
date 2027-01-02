--------------------------------------------------------------------------------
-- 📄 Script metadata
--------------------------------------------------------------------------------
property SCRIPT_VERSION : "1.0.1"
property SCRIPT_DESCRIPTION : "Loads nested cues at the waveform cursor position."
property SEPARATE_PROCESS : false
property SCRIPT_AUTHOR : "Unknown"
property URL : "https://github.com/antoniondc/Qlab-Scripts"
property QLAB_COMPATIBILITY : "3"
property REQUIRES_PERMISSIONS : "Automation (QLab)"
property DEPENDENCIES : "Applescript Utilities.scpt 1.24.0+"

--###EXPERIMENTAL###: this script was developed for a specific show, so may not be generally useful. If you click in the waveform of an Audio Cue and run the script it will attempt to load the entire sequence of nested cues you are in to that point in time: useful for choosing a cue point visually. It assumes the sequence hierarchy is entirely "Timeline" Group Cues, although it can cope with the parent of the selected cue being a "Start first child and go to next cue" Group Cue. The load time calculated is copied to the Clipboard for you to paste in next time.

global EDIT_ONLY, QS_CONTEXT, QS_WORKSPACE, QS_LIBRARY
set modeUtils to my loadQLabUtilities()
set QS_LIBRARY to modeUtils
set QS_CONTEXT to modeUtils's beginExecution(3, true, false)
if QS_CONTEXT is missing value then return
set QS_WORKSPACE to item 3 of QS_CONTEXT

(*

tell QS_WORKSPACE
	
	if q type of current cue list is "Cart" then return -- This will stop the script if we're in a cart, as it doesn't make sense to continue!
	
	try -- This protects against no selection (can't get last item of (selected as list))
		
		set selectedCue to last item of (selected as list)
		
		-- Get cursor position
		
		set loadTime to (pre wait of selectedCue) + (percent action elapsed of selectedCue) * (duration of selectedCue)
		-- ###FIXME### As of 4.4.1, "action elapsed" reports differently between clicking in waveform and loading to time when rate ≠ 1
		
		set parentCue to parent of selectedCue
		
		-- If the cue is in a "Start first child and go to next cue" Group Cue, all the cues before it will need to be loaded too;
		(* this won't detect if the cues before selectedCue won't in fact follow on into it! *)
		
		if mode of parentCue is fire_first_go_to_next_cue then
			repeat with eachChild in cues of parentCue
				if contents of eachChild is selectedCue then exit repeat
				set loadTime to loadTime + (pre wait of eachChild)
				set eachContinueMode to continue mode of eachChild
				if eachContinueMode is auto_continue then
					set loadTime to loadTime + (post wait of eachChild)
				else if eachContinueMode is auto_follow then
					set loadTime to loadTime + (duration of eachChild)
				end if
			end repeat
		end if
		
		-- Go up the hierarchy until you find a Group Cue directly in a cue list
		
		repeat until q type of parent of parentCue is "Cue List" -- This will throw an error if the selected cue is directly in a cue list
			set loadTime to loadTime + (pre wait of parentCue)
			set parentCue to parent of parentCue
		end repeat
		
		set loadTime to loadTime + (pre wait of parentCue) -- Also include the top level cue's Pre Wait
		
		-- Load the cue
		
		stop selectedCue
		set selected to parentCue
		load parentCue time loadTime
		
		-- Copy the load time to the Clipboard
		
		set the clipboard to loadTime as text
		
	end try
	
end tell
*)

on loadQLabUtilities()
	global QS_LINK_LIBRARY
	set linkedLib to missing value
	try
		set linkedLib to QS_LINK_LIBRARY
	end try
	if linkedLib is not missing value then
		linkedLib's requireLibraryVersion("1.24.0")
		return linkedLib
	end if
	set rel to "Script Libraries:Qlab:Applescript Utilities.scpt"
	try
		set p to ((path to library folder from user domain as text) & rel) as alias
	on error
		set p to ((path to library folder from local domain as text) & rel) as alias
	end try
	set lib to load script p
	if not (lib's requireLibraryVersion("1.24.0")) then error "Utilities 1.24.0 required"
	return lib
end loadQLabUtilities
