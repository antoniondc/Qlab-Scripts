--------------------------------------------------------------------------------
-- Inicializa as Utilities
--------------------------------------------------------------------------------
global EDIT_ONLY
global CUE_PROPERTY, RELATIVE_MODE

--set CUE_PROPERTY to "loop"
--set RELATIVE_MODE to true
--set EDIT_ONLY to true -- Run only in Edit mode

set utils to my loadQLabUtilities()

utils's runRecall("Cue:Inspector:Time & Loops:QLab Time & Loops Multi Toggle.scpt")

on loadQLabUtilities()
	set rel to "Script Libraries:Qlab:Applescript Utilities.scpt"
	try
		set p to ((path to library folder from user domain as text) & rel) as alias
	on error
		set p to ((path to library folder from local domain as text) & rel) as alias
	end try
	set lib to load script p
	if not (lib's requireLibraryVersion("1.9.0")) then error "Utilities 1.9.0 required"
	return lib
end loadQLabUtilities

--------------------------------------------------------------------------------
-- Script metadata
--------------------------------------------------------------------------------
property SCRIPT_ID : "qlab.recall.qlab-time-loops-multi-toggle"
property SCRIPT_VERSION : "1.4"
property SCRIPT_DESCRIPTION : "Adjusts timing, loops, playback rate and pitch for selected cues."
property SEPARATE_PROCESS : false
property SCRIPT_AUTHOR : "Antonio Nunes"
property URL : "https://github.com/antoniondc/Qlab-Scripts"
property QLAB_COMPATIBILITY : "4, 5"
property REQUIRES_PERMISSIONS : "Automation (QLab)"
property DEPENDENCIES : "Applescript Utilities.scpt 1.9.0+, QLab Time & Loops Multi Toggle.scpt"
